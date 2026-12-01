"""A specsolve result out, otoole's results in.

Every result the otoole config lists is read from the solution: a spec
variable of that name, or else a spec expression of that name, which is how a
formulation that substitutes a variable away still reports it. otoole's
ResultsPackage calculates any other listed result from those and the inputs,
as it does for a solver's result file.
"""

from __future__ import annotations

from typing import Any

import pandas as pd
from mathspec import program as ms
from otoole.results.results import ReadResults
from specsolve.types import Result

from osemosys_mathspec.bridge.inputs import spec_dims


class ReadSolved(ReadResults):
    """otoole's results reader, fed from memory instead of from a solver's file."""

    def __init__(self, user_config: dict[str, Any], available: dict[str, pd.DataFrame]):
        super().__init__(user_config=user_config)
        self._available = available

    def get_results_from_file(self, filepath, input_data) -> dict[str, pd.DataFrame]:
        return self._available


def solved_variables(result: Result, program: ms.Program, user_config: dict[str, Any]) -> dict[str, pd.DataFrame]:
    """Each solved variable or expression the otoole config lists as a result, in otoole's shape.

    That shape is one ``VALUE`` column indexed by the config's ``indices``, holding
    only the rows that exist and are non-zero, as otoole reads them from a
    solver's file.
    """
    frames = {}
    for name, details in user_config.items():
        if details['type'] != 'result':
            continue
        if name in program.variables:
            declared, kind = program.variables[name], 'primal'
        elif name in program.expressions:
            declared, kind = program.expressions[name], 'expression'
        else:
            raise ValueError(
                f'the config lists result {name}, which the spec declares as neither variable nor expression'
            )
        indices = details['indices']
        dims = spec_dims(indices, declared.dims, name)
        solution = result.to_pandas(name, kind)
        solution = solution[solution['value'] != 0].set_index(dims)['value']
        frames[name] = solution.rename_axis(indices).to_frame('VALUE')
    return frames


def to_otoole(
    result: Result,
    program: ms.Program,
    user_config: dict[str, Any],
    inputs: dict[str, pd.DataFrame],
) -> tuple[dict[str, pd.DataFrame], dict[str, Any]]:
    """otoole's results and their defaults: the solved variables plus what otoole calculates from them."""
    available = solved_variables(result, program, user_config)
    return ReadSolved(user_config, available).read(None, input_data=inputs)
