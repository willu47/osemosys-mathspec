"""Read OSeMOSYS data with otoole, solve the spec's model with specsolve, and write the results with otoole."""

from __future__ import annotations

import logging
from dataclasses import dataclass
from importlib import resources
from pathlib import Path
from typing import Any, Literal, get_args

import mathspec
import otoole
import pandas as pd
import specsolve

# otoole reads and validates a user config only inside convert; its reader is the one to agree with.
from otoole.convert import _get_user_config
from specsolve.types import Result

from osemosys_mathspec.bridge.inputs import from_otoole
from osemosys_mathspec.bridge.results import to_otoole

LOGGER = logging.getLogger(__name__)

Formulation = Literal['long', 'short', 'fast']
FORMULATIONS: tuple[Formulation, ...] = get_args(Formulation)

#: The formulations, shipped with the package as one folder each, one fragment per block.
SPEC_ROOT = Path(str(resources.files('osemosys_mathspec') / 'spec'))


def spec_path(formulation: Formulation) -> Path:
    """The folder of one formulation's fragments."""
    if formulation not in FORMULATIONS:
        raise ValueError(f'unknown formulation {formulation!r}; one of {FORMULATIONS}')
    return SPEC_ROOT / formulation


def load_spec(source: Formulation | str | Path = 'long') -> mathspec.Spec:
    """A packaged formulation by name, a mathspec file, or a folder of fragments merged in file order.

    A folder merges under its first fragment's description.
    """
    path = spec_path(source) if source in FORMULATIONS else Path(source)
    if not path.is_dir():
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
    formulation: Formulation = 'long',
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
        formulation: The packaged formulation to solve: ``long``, ``short`` or ``fast``.
        spec: A spec to solve instead of the packaged formulation.
        solver_options: Passed to the solver verbatim, in its own vocabulary.
    """
    spec = spec or load_spec(formulation)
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
