"""Read OSeMOSYS data with otoole, solve the spec's model with specsolve, and write the results with otoole."""

from __future__ import annotations

import logging
from dataclasses import dataclass
from importlib import resources
from pathlib import Path
from typing import Any

import mathspec
import otoole
import pandas as pd
import specsolve
from specsolve.types import Result

# otoole reads and validates a user config only inside convert; its reader is the one to agree with.
from otoole.convert import _get_user_config

from osemosys_mathspec.bridge.inputs import from_otoole
from osemosys_mathspec.bridge.results import to_otoole

LOGGER = logging.getLogger(__name__)

#: The formulation, shipped with the package as one fragment per block.
SPEC_PATH = Path(str(resources.files('osemosys_mathspec') / 'spec'))


def load_spec(path: str | Path = SPEC_PATH) -> mathspec.Spec:
    """A mathspec file, or a folder of fragments merged in file order under the first fragment's description."""
    if not Path(path).is_dir():
        return mathspec.to_spec(path)
    fragments = sorted(Path(path).glob('*.yaml'))
    if not fragments:
        raise ValueError(f'no *.yaml fragments in {path}')
    return mathspec.merge(fragments, description=mathspec.to_spec(fragments[0]).description)


@dataclass
class Run:
    """What one run produced."""

    result: Result
    objective: float | None
    results: dict[str, pd.DataFrame]
    result_defaults: dict[str, Any]


def run(
    config: str | Path,
    from_format: str,
    from_path: str | Path,
    *,
    to_format: str | None = None,
    to_path: str | Path | None = None,
    solver: str = 'highs',
    spec: mathspec.Spec | None = None,
    **solver_options: Any,
) -> Run:
    """Solve the OSeMOSYS model for one dataset.

    Args:
        config: The otoole user configuration for the dataset.
        from_format: Any format ``otoole.read`` takes: ``csv``, ``excel`` or ``datafile``.
        from_path: The dataset, as ``otoole.read`` takes it.
        to_format: Any format ``otoole.write`` takes; results are written only with ``to_path``.
        to_path: Where the results go.
        solver: ``highs``, ``gurobi`` or ``xpress``, as specsolve drives them.
        spec: The formulation; the packaged fragments in ``spec/``, merged, when omitted.
        solver_options: Passed to the solver verbatim, in its own vocabulary.
    """
    spec = spec or load_spec()
    program = spec.program
    inputs, defaults = otoole.read(str(config), from_format, str(from_path))
    sources = from_otoole(inputs, defaults, program)
    result = specsolve.solve(spec, sources, solver, solver_options=solver_options)

    results: dict[str, pd.DataFrame] = {}
    result_defaults: dict[str, Any] = {}
    objective = None
    if result.has_primal:
        objective = result.objective
        user_config = _get_user_config(str(config))
        results, result_defaults = to_otoole(result, program, user_config, inputs)
        if to_path is not None:
            otoole.write(str(config), to_format or from_format, str(to_path), results, result_defaults)
    else:
        LOGGER.warning('solve ended %s (%s); no results written', result.status, result.termination_condition)
    return Run(result, objective, results, result_defaults)
