"""Compare the long, short and fast formulations; ``python -m osemosys_mathspec.compare > FORMULATIONS.md``.

GLPK_OBJECTIVE holds GLPK 5.0's objective on each formulation's MathProg file with each dataset, as the fixture's
ATTRIBUTION.md or REFERENCE.md records it. OUTPUT_TABLES names the expressions that stand for a variable the
MathProg file declares but never constrains, written with the formula of that file's output table.
"""

from __future__ import annotations

from collections.abc import Iterable
from pathlib import Path
from typing import NamedTuple

import mathspec
import otoole
import specsolve
from mathspec.program import Program, variables_of

from osemosys_mathspec.api import FORMULATIONS, Formulation, load_spec
from osemosys_mathspec.bridge.inputs import from_otoole

ROOT = Path(__file__).parents[2]
FIXTURES = ROOT / 'tests' / 'fixtures'
RENDERED: dict[Formulation, str] = {'long': 'osemosys.md', 'short': 'osemosys_short.md', 'fast': 'osemosys_fast.md'}

GLPK_OBJECTIVE = {'simplicity': 4.497319670e3, 'utopia': 2.974758860e4}
OUTPUT_TABLES: dict[Formulation, dict[str, str]] = {
    'short': {'CapitalInvestment': 'osemosys_short.txt:898-903'},
    'fast': {'CapitalInvestment': 'osemosys_fast.txt:906-911'},
}

TIMINGS_START = '<!-- timings: not compared by the tests -->'
TIMINGS_END = '<!-- end of timings -->'

KNOWN_DIFFERENCES = (
    (
        'fast',
        'Fast leaves out the storage salvage credit',
        '`osemosys_fast.txt` writes `- -` before the storage salvage in its cost and leaves out SI7/SI8, '
        'so the salvage solves to 0 and no credit is taken (OSeMOSYS_GNU_MathProg#106).',
    ),
    (
        'fast',
        "Fast's renewable target leaves out YearSplit on the fuel side",
        'RE4 sums the target fuels by rate of activity, without `YearSplit`; the renewable side keeps it '
        '(OSeMOSYS_GNU_MathProg#113).',
    ),
    (
        'fast',
        "Fast's salvage ignores the depreciation method",
        'SV1/SV2 split on the discount rate alone, so `DepreciationMethod` 2 with a positive rate gets '
        'the sinking fund instead of straight line (OSeMOSYS_GNU_MathProg#104).',
    ),
    (
        'fast',
        'Fast reads the current day type in SC2',
        'SC2 sums the time slices of day type `ld` where long reads `ld-1` (OSeMOSYS_GNU_MathProg#114).',
    ),
    (
        'fast',
        'Fast drops a mode with no link',
        'A mode with no input, output, storage or emission link has no activity, so GLPK finds AAC3/TAC3 lower '
        "limits on it infeasible. This repo's fast solves it: specsolve builds no row without variable terms "
        '(specsolve#2274), so the scenario is a strict xfail on fast.',
    ),
    (
        'short, fast',
        'Short and fast allow a negative emission ratio',
        "Long's accounting variables are non-negative, which bounds the substituted expressions.",
    ),
    (
        'short, fast',
        'Short and fast refuse demand for a fuel nothing produces',
        'Long leaves `Production` free for a fuel no technology produces (EBa7), so the demand is met from nothing.',
    ),
    (
        'short, fast',
        'Short and fast weigh storage per time slice',
        'S5 to S9 sum differently where several time slices map to one season, day type and bracket.',
    ),
)


class Measured(NamedTuple):
    rows: int
    columns: int
    nonzeros: int
    build_seconds: float
    solve_seconds: float
    objective: float


def measure(formulation: Formulation, dataset: str) -> Measured:
    """Build and solve one formulation on one dataset with HiGHS."""
    spec = load_spec(formulation)
    config, data = FIXTURES / dataset / 'config.yaml', FIXTURES / dataset / 'data'
    inputs, defaults = otoole.read(str(config), 'csv', str(data))
    result = specsolve.solve(spec, from_otoole(inputs, defaults, spec.program))
    if result.termination_condition != 'optimal':
        raise RuntimeError(f'{formulation} on {dataset} ended {result.termination_condition}')
    m = result.metrics
    return Measured(m.rows, m.columns, m.nonzeros, m.build_seconds, m.solve_seconds, result.objective)


def unread(program: Program) -> list[str]:
    """Variables no constraint and not the objective reads."""
    sides = (side for c in program.constraints.values() for side in (c.lhs, c.rhs))
    return sorted(set(program.variables) - variables_of(program.objective.expression, *sides))


def _table(header: list[str], rows: list[list[object]]) -> list[str]:
    return [
        '| ' + ' | '.join(header) + ' |',
        '|' + '---|' * len(header),
        *('| ' + ' | '.join(str(cell) for cell in row) + ' |' for row in rows),
    ]


def _kind(formulation: Formulation, program: Program, name: str, left: list[str]) -> str:
    if name in program.variables:
        return 'variable, unread' if name in left else 'variable'
    if name in OUTPUT_TABLES.get(formulation, {}):
        return f'expression (output table, {OUTPUT_TABLES[formulation][name]})'
    return 'expression' if name in program.expressions else ''


def _listed(names: list[str]) -> str:
    return ', '.join(f'`{name}`' for name in names) or 'none'


def document(measured: dict[tuple[Formulation, str], Measured]) -> str:
    programs = {f: load_spec(f).program for f in FORMULATIONS}
    datasets = sorted(GLPK_OBJECTIVE)
    left = {f: unread(p) for f, p in programs.items()}
    lines = [
        '# The long, short and fast formulations',
        '',
        'Generated by `uv run python -m osemosys_mathspec.compare > FORMULATIONS.md`. '
        '`tests/test_end_to_end.py` checks it, except the timings.',
        '',
        '## Spec size',
        '',
        *_table(
            ['formulation', 'variables', 'expressions', 'constraints', 'parameters'],
            [
                [f, len(p.variables), len(p.expressions), len(p.constraints), len(p.parameters)]
                for f, p in programs.items()
            ],
        ),
        '',
        '## Built model size',
        '',
        *_table(
            ['dataset', 'formulation', 'rows', 'columns', 'non-zeros'],
            [
                [d, f, measured[f, d].rows, measured[f, d].columns, measured[f, d].nonzeros]
                for d in datasets
                for f in FORMULATIONS
            ],
        ),
        '',
        '## Objectives',
        '',
        'HiGHS through specsolve against GLPK 5.0 on each MathProg file.',
        '',
        *_table(
            ['dataset', 'GLPK', *FORMULATIONS],
            [
                [d, f'{GLPK_OBJECTIVE[d]:.9e}', *(f'{measured[f, d].objective:.5f}' for f in FORMULATIONS)]
                for d in datasets
            ],
        ),
        '',
        '## Constraints',
        '',
        'Each long constraint by its MathProg name, and whether short and fast keep it. '
        'Short and fast substitute the variable a dropped constraint defines.',
        '',
        *_table(
            ['constraint', 'short', 'fast'],
            [
                [f'`{name}`', *('kept' if name in programs[f].constraints else '' for f in FORMULATIONS[1:])]
                for name in _union(p.constraints for p in programs.values())
            ],
        ),
        '',
        '## Variables',
        '',
        'A variable short or fast substitutes is an expression of the same name, so results read alike. '
        'Where the MathProg file declares a variable it never constrains but writes it in its output section '
        'from a formula, the spec declares that formula as an expression of the same name. '
        'An unread variable is declared but neither the objective nor any constraint reads it, '
        'so its value is arbitrary. ' + ' '.join(f'Unread in {f}: {_listed(left[f])}.' for f in FORMULATIONS),
        '',
        *_table(
            ['name', *FORMULATIONS],
            [
                [f'`{name}`', *(_kind(f, programs[f], name, left[f]) for f in FORMULATIONS)]
                for name in _union(p.variables for p in programs.values())
            ],
        ),
        '',
        '## Known differences',
        '',
        'Each is a scenario in `tests/features/formulations.feature`.',
        '',
        *_table(['formulation', 'scenario', 'what differs'], [[f, f'"{s}"', why] for f, s, why in KNOWN_DIFFERENCES]),
        '',
        TIMINGS_START,
        '',
        '## Build and solve seconds',
        '',
        *_table(
            ['dataset', 'formulation', 'build', 'solve'],
            [
                [d, f, f'{measured[f, d].build_seconds:.2f}', f'{measured[f, d].solve_seconds:.2f}']
                for d in datasets
                for f in FORMULATIONS
            ],
        ),
        '',
        TIMINGS_END,
    ]
    return '\n'.join(lines) + '\n'


def _union(sections: Iterable[Iterable[str]]) -> list[str]:
    return list(dict.fromkeys(name for section in sections for name in section))


def without_timings(text: str) -> str:
    head, rest = text.split(TIMINGS_START)
    return head + rest.split(TIMINGS_END)[1]


def render_markdown() -> None:
    """Write each formulation's merged spec as Markdown to the repository root."""
    for formulation, name in RENDERED.items():
        (ROOT / name).write_text(mathspec.to_markdown(load_spec(formulation)))


def generate() -> str:
    return document({(f, d): measure(f, d) for f in FORMULATIONS for d in GLPK_OBJECTIVE})


if __name__ == '__main__':
    print(generate(), end='')
