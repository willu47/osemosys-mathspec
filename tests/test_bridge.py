"""The otoole bridge: defaults, set aliases and data prep."""

from __future__ import annotations

from pathlib import Path

import pandas as pd
import pytest
import specsolve
import yaml
from specsolve.errors import DataError

from osemosys_mathspec import load_spec
from osemosys_mathspec.bridge import prep
from osemosys_mathspec.bridge.inputs import from_otoole, spec_dims

SIMPLICITY_CONFIG = Path(__file__).parent / 'fixtures' / 'simplicity' / 'config.yaml'


@pytest.fixture(scope='module')
def spec():
    return load_spec()


@pytest.fixture(scope='module')
def program(spec):
    return spec.program


@pytest.fixture(scope='module')
def defaults():
    """Every parameter's default, as otoole's config gives them."""
    config = yaml.safe_load(SIMPLICITY_CONFIG.read_text())
    return {name: entry['default'] for name, entry in config.items() if entry['type'] == 'param'}


def minimal_inputs() -> dict[str, pd.DataFrame]:
    """Every set, one label or a few each, and no parameter rows at all."""
    sets = {
        'REGION': ['R1', 'R2'],
        'TECHNOLOGY': ['T'],
        'TIMESLICE': ['L'],
        'FUEL': ['F'],
        'EMISSION': ['E'],
        'MODE_OF_OPERATION': [1],
        'YEAR': [2021, 2020, 2022],
        'SEASON': [1],
        'DAYTYPE': [1],
        'DAILYTIMEBRACKET': [1, 2],
        'STORAGE': ['S'],
    }
    return {name: pd.DataFrame({'VALUE': labels}) for name, labels in sets.items()}


def with_parameter(inputs, name, index_names, rows):
    """A parameter frame as otoole returns one, index names repeated where a set is (REGION, REGION)."""
    index = pd.MultiIndex.from_tuples([row[:-1] for row in rows], names=index_names)
    frame = pd.DataFrame({'VALUE': [row[-1] for row in rows]}, index=index, dtype=float)
    return {**inputs, name: frame}


def test_every_parameter_is_dense_with_its_default(program, defaults):
    inputs = with_parameter(minimal_inputs(), 'AvailabilityFactor', ['REGION', 'TECHNOLOGY', 'YEAR'], [])
    factor = from_otoole(inputs, defaults, program)['AvailabilityFactor']
    assert list(factor.columns) == ['REGION', 'TECHNOLOGY', 'YEAR', 'value']
    assert len(factor) == 2 * 1 * 3
    assert (factor['value'] == 1).all()


def test_integer_sets_are_ordered_and_years_counted(program, defaults):
    sources = from_otoole(minimal_inputs(), defaults, program)
    assert sources['YEAR'] == [2020, 2021, 2022]
    assert sources['YearsSinceStart']['value'].tolist() == [0, 1, 2]
    assert sources['YearsUntilEnd']['value'].tolist() == [3, 2, 1]
    assert sources['DailyTimeBracketCount'] == 2


def test_a_row_lands_on_its_named_sets_whatever_their_order(program, defaults):
    inputs = with_parameter(
        minimal_inputs(),
        'InputActivityRatio',
        ['REGION', 'TECHNOLOGY', 'FUEL', 'MODE_OF_OPERATION', 'YEAR'],
        [('R2', 'T', 'F', 1, 2021, 0.5)],
    )
    ratio = from_otoole(inputs, defaults, program)['InputActivityRatio']
    ratio = ratio.set_index(['REGION', 'TECHNOLOGY', 'FUEL', 'MODE_OF_OPERATION', 'YEAR'])['value']
    assert ratio.loc[('R2', 'T', 'F', '1', 2021)] == 0.5
    assert ratio.sum() == 0.5


def test_the_second_region_of_a_route_is_the_alias(program, defaults):
    inputs = with_parameter(
        minimal_inputs(), 'TradeRoute', ['REGION', 'REGION', 'FUEL', 'YEAR'], [('R1', 'R2', 'F', 2020, 1.0)]
    )
    route = from_otoole(inputs, defaults, program)['TradeRoute'].set_index(['REGION', '_REGION', 'FUEL', 'YEAR'])
    assert route.loc[('R1', 'R2', 'F', 2020), 'value'] == 1
    assert route['value'].sum() == 1


def test_a_route_over_the_wrong_sets_is_refused_unless_empty(program, defaults):
    wrong = with_parameter(minimal_inputs(), 'TradeRoute', ['REGION', 'FUEL', 'YEAR'], [('R1', 'F', 2020, 1.0)])
    with pytest.raises(ValueError, match="'TradeRoute' arrives over"):
        from_otoole(wrong, defaults, program)
    empty = with_parameter(minimal_inputs(), 'TradeRoute', ['REGION', 'FUEL', 'YEAR'], [])
    assert from_otoole(empty, defaults, program)['TradeRoute']['value'].sum() == 0


@pytest.mark.parametrize(
    ('row', 'error'),
    [
        (('R1', 'T', 2020, float('nan')), "'AvailabilityFactor' holds NaN"),
        (('R1', 'X', 2020, 0.5), 'labels no set declares'),
    ],
)
def test_a_parameter_row_with_nan_or_an_unknown_label_is_refused(program, defaults, row, error):
    inputs = with_parameter(minimal_inputs(), 'AvailabilityFactor', ['REGION', 'TECHNOLOGY', 'YEAR'], [row])
    with pytest.raises(ValueError, match=error):
        from_otoole(inputs, defaults, program)


def test_a_gap_in_the_years_is_refused(program, defaults):
    inputs = minimal_inputs()
    inputs['YEAR'] = pd.DataFrame({'VALUE': [2020, 2022]})
    with pytest.raises(ValueError, match='YEAR must be consecutive'):
        from_otoole(inputs, defaults, program)


def test_trade_reverse_maps_each_route_to_its_far_end():
    coords = {'REGION': pd.Index(['A', 'B'], name='REGION'), '_REGION': pd.Index(['A', 'B'], name='_REGION')}
    table = prep.trade_reverse(coords).set_index(['REGION', '_REGION'])
    assert tuple(table.loc[('A', 'B')]) == ('B', 'A')


@pytest.mark.parametrize(('rows', 'expected'), [(None, [0.08, 0.08]), ([('R2', 'T', 0.2)], [0.07, 0.2])])
def test_discount_rate_idv_is_the_regions_rate_unless_otoole_supplies_it(program, defaults, rows, expected):
    inputs = minimal_inputs()
    defaults = {**defaults, 'DiscountRate': 0.08}
    if rows is not None:
        inputs = with_parameter(inputs, 'DiscountRateIdv', ['REGION', 'TECHNOLOGY'], rows)
        defaults['DiscountRateIdv'] = 0.07
    rate = from_otoole(inputs, defaults, program)['DiscountRateIdv']
    assert list(rate.columns) == ['REGION', 'TECHNOLOGY', 'value']
    assert rate['value'].tolist() == pytest.approx(expected)


@pytest.mark.parametrize('rate', ['DiscountRate', 'DiscountRateIdv'])
def test_a_zero_discount_rate_is_refused_where_capital_is_recovered(spec, defaults, rate):
    sources = from_otoole(minimal_inputs(), {**defaults, rate: 0.0, 'YearSplit': 1}, spec.program)
    with pytest.raises(DataError, match="'CC1_UndiscountedCapitalInvestment'.*not finite"):
        specsolve.build(spec, sources)


def test_otoole_indices_name_the_alias_second():
    assert spec_dims(['REGION', 'REGION', 'FUEL'], ('REGION', '_REGION', 'FUEL'), 'Trade') == [
        'REGION',
        '_REGION',
        'FUEL',
    ]
