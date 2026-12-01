"""Each formulation and dataset end to end: otoole CSVs in, HiGHS, otoole CSVs out, GLPK's objective matched.

Short's and fast's written results must equal long's, except the rows of TIED_TECHNOLOGIES: on SIMPLICITY,
LNDFORCOV, LNDRES, LNDSUGPL and RIVER tie, so the optimum does not fix how activity splits among them.
"""

from __future__ import annotations

from collections.abc import Callable
from functools import cache
from itertools import product
from pathlib import Path

import mathspec
import otoole
import pandas as pd
import pytest
from mathspec import advice

from osemosys_mathspec import FORMULATIONS, Formulation, load_spec, run, spec_path
from osemosys_mathspec.api import Run
from osemosys_mathspec.bridge.inputs import from_otoole
from osemosys_mathspec.compare import FIXTURES, GLPK_OBJECTIVE, RENDERED, generate, without_timings

ROOT = Path(__file__).parents[1]
DATASETS = sorted(GLPK_OBJECTIVE)
OPTIONAL = ('04_trade', '06_storage', '08_limits', '09_reserve_margin', '10_re_target', '11_emissions')

TIED_TECHNOLOGIES = {'simplicity': {'LNDFORCOV', 'LNDRES', 'LNDSUGPL', 'RIVER'}}

Solve = Callable[[Formulation, str], tuple[Run, Path]]


def fragments(formulation: Formulation) -> list[Path]:
    return sorted(spec_path(formulation).glob('*.yaml'))


@pytest.fixture(scope='module')
def solve(tmp_path_factory) -> Solve:
    @cache
    def solved(formulation: Formulation, dataset: str) -> tuple[Run, Path]:
        out = tmp_path_factory.mktemp(f'{formulation}-{dataset}')
        data = FIXTURES / dataset
        outcome = run(data / 'config.yaml', 'csv', data / 'data', to_format='csv', to_path=out, formulation=formulation)
        return outcome, out

    return solved


@pytest.fixture(scope='module', params=list(product(FORMULATIONS, DATASETS)), ids='-'.join)
def solved(request, solve: Solve) -> tuple[str, Run, Path]:
    formulation, dataset = request.param
    return dataset, *solve(formulation, dataset)


@pytest.fixture(scope='module')
def simplicity_inputs():
    dataset = FIXTURES / 'simplicity'
    return otoole.read(str(dataset / 'config.yaml'), 'csv', str(dataset / 'data'))


@pytest.mark.parametrize('formulation', FORMULATIONS)
def test_the_merged_spec_loads_with_no_advice(formulation):
    assert advice(load_spec(formulation)) == ()


@pytest.mark.parametrize('formulation', FORMULATIONS)
def test_the_rendered_markdown_is_the_merged_spec(formulation):
    assert (ROOT / RENDERED[formulation]).read_text() == mathspec.to_markdown(load_spec(formulation))


def test_formulations_md_is_what_the_comparison_generates():
    assert without_timings((ROOT / 'FORMULATIONS.md').read_text()) == without_timings(generate())


def test_a_fragment_loads_alone_as_a_file_and_describes_the_merge():
    assert load_spec(fragments('long')[0]).description == load_spec().description


def test_a_folder_without_fragments_is_refused(tmp_path):
    with pytest.raises(ValueError, match=r'no \*\.yaml fragments'):
        load_spec(tmp_path)


@pytest.mark.parametrize(
    'path', [path for f in FORMULATIONS for path in fragments(f)], ids=lambda path: f'{path.parent.name}-{path.stem}'
)
def test_a_fragment_is_advised_only_of_what_it_reads_from_its_siblings(path):
    assert {note.kind for note in advice(path)} <= {'given'}


@pytest.mark.parametrize('left_out', OPTIONAL)
@pytest.mark.parametrize('formulation', FORMULATIONS)
def test_the_spec_merges_whole_and_reads_its_data_without_an_optional_fragment(
    formulation, left_out, simplicity_inputs
):
    kept = [path for path in fragments(formulation) if path.stem != left_out]
    assert len(kept) == len(fragments(formulation)) - 1
    program = mathspec.merge(kept).program
    assert not program.given
    declared = set(program.dimensions) | set(program.parameters) | set(program.relations)
    assert set(from_otoole(*simplicity_inputs, program)) == declared


def test_objective_matches_glpk(solved):
    name, outcome, _ = solved
    assert (outcome.result.status, outcome.result.termination_condition) == ('ok', 'optimal')
    assert outcome.objective == pytest.approx(GLPK_OBJECTIVE[name], rel=1e-6)


def test_results_are_written_in_otoole_csv(solved):
    _, result, out = solved
    written = pd.read_csv(out / 'TotalDiscountedCost.csv')
    assert list(written.columns) == ['REGION', 'YEAR', 'VALUE']
    assert written['VALUE'].sum() == pytest.approx(result.objective, rel=1e-9)
    # otoole names a result's columns after its config indices, so both ends of a route are REGION.
    header = (out / 'Trade.csv').read_text().splitlines()[0]
    assert header == 'REGION,REGION,TIMESLICE,FUEL,YEAR,VALUE'


@pytest.mark.parametrize('dataset', DATASETS)
@pytest.mark.parametrize('formulation', FORMULATIONS[1:])
def test_the_written_results_agree_with_long(formulation, dataset, solve):
    (_, long), (_, other) = solve('long', dataset), solve(formulation, dataset)
    assert sorted(path.name for path in other.glob('*.csv')) == sorted(path.name for path in long.glob('*.csv'))
    for path in sorted(long.glob('*.csv')):
        expected, written = pd.read_csv(path), pd.read_csv(other / path.name)
        if 'TECHNOLOGY' in expected.columns:
            tied = TIED_TECHNOLOGIES.get(dataset, set())
            expected, written = (frame[~frame['TECHNOLOGY'].isin(tied)] for frame in (expected, written))
        index = list(expected.columns[:-1])
        both = expected.merge(written, on=index, how='outer', suffixes=('', '_other')).fillna(0)
        assert both['VALUE_other'].tolist() == pytest.approx(both['VALUE'].tolist(), rel=1e-6, abs=1e-6), path.stem
