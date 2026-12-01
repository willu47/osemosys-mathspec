"""otoole's input data in, specsolve's sources out.

otoole returns sets as one-column frames and parameters as frames indexed by
their index names, with the defaults held apart. mathspec refuses a missing
parameter row, where OSeMOSYS reads the default. So every parameter is filled
densely with its otoole default, none is missing, and the spec then sees what
GLPK sees.
"""

from __future__ import annotations

from collections import Counter
from collections.abc import Callable

import pandas as pd
from mathspec import program as ms

from osemosys_mathspec.bridge import prep

#: A spec dimension read from another otoole set: `_REGION` is REGION seen
#: from the other end of a trade route.
SET_ALIASES = {'_REGION': 'REGION'}

#: What specsolve attaches: each dimension's labels in order, each parameter as a
#: tidy ``(dims..., value)`` frame or a number when it has no dims, each relation as its rows.
Sources = dict[str, list[str] | list[int] | pd.DataFrame | float]

Derived = Callable[[dict[str, pd.Index], Sources], pd.DataFrame | float]

#: The data-prep parameters, in the order they are derived; each reads what
#: otoole supplied and what is derived before it.
DERIVED: dict[str, Derived] = {
    'YearsSinceStart': lambda c, s: prep.years_since_start(c),
    'YearsUntilEnd': lambda c, s: prep.years_until_end(c),
    'DailyTimeBracketCount': lambda c, s: prep.daily_time_bracket_count(c),
    'DiscountRateIdv': lambda c, s: prep.discount_rate_idv(c, s['DiscountRate']),
}


def from_otoole(inputs: dict[str, pd.DataFrame], defaults: dict[str, float], program: ms.Program) -> Sources:
    """specsolve's sources for *program*, from what ``otoole.read`` returned.

    ``DiscountRateIdv`` is read where otoole supplies it, and is DiscountRate
    otherwise, as OSeMOSYS defaults it.

    Raises:
        ValueError: A dimension or parameter the program reads is neither in the
            otoole data nor derivable, a parameter arrives over different
            dimensions with rows in it, holds NaN, or the data breaks a data-prep rule.
    """
    coords = {dim: _coords(inputs, dim, declaration.dtype) for dim, declaration in program.dimensions.items()}
    prep.check_consecutive(coords)

    sources: Sources = {dim: labels.tolist() for dim, labels in coords.items()}
    for name, declaration in program.parameters.items():
        if name in inputs or name in defaults:
            frame = inputs.get(name, pd.DataFrame(columns=['VALUE']))
            sources[name] = _dense(name, frame, defaults.get(name, 0), declaration, coords)
    for name, derive in DERIVED.items():
        if name in program.parameters and name not in sources:
            sources[name] = _typed(derive(coords, sources), program.parameters[name])

    missing = sorted(set(program.parameters) - set(sources))
    if missing:
        raise ValueError(f'no data for parameters {missing}: otoole supplies none of them and none is derived')

    if 'TradeReverse' in program.relations:
        sources['TradeReverse'] = prep.trade_reverse(coords)
    return sources


def _coords(inputs: dict[str, pd.DataFrame], dim: str, dtype: str) -> pd.Index:
    source = SET_ALIASES.get(dim, dim)
    if source not in inputs:
        raise ValueError(f"no otoole set '{source}' for dimension '{dim}'")
    labels = inputs[source]['VALUE']
    if dtype == 'int':
        labels = labels.astype(int).sort_values()
    else:
        labels = labels.astype(str)
    return pd.Index(labels.to_numpy(), name=dim)


def _typed(value: pd.DataFrame | float, declaration: ms.Parameter) -> pd.DataFrame | float:
    dtype = int if declaration.dtype == 'int' else float
    if not isinstance(value, pd.DataFrame):
        return dtype(value)
    return value.astype({'value': dtype})


def _dense(
    name: str,
    frame: pd.DataFrame,
    default: float,
    declaration: ms.Parameter,
    coords: dict[str, pd.Index],
) -> pd.DataFrame | float:
    """One parameter over exactly its declared dims, every missing row its default.

    otoole names a parameter's index columns after sets, so a repeated set (the
    two ends of a route) arrives twice under one name. The columns are matched to
    the spec's dims by name, a repeated one by `spec_dims`.
    """
    dims = list(declaration.dims)
    if not dims:
        return _typed(default, declaration)
    full = pd.MultiIndex.from_product([coords[d] for d in dims], names=dims)
    if frame.empty:
        series = pd.Series(default, index=full, dtype=float)
    else:
        names = spec_dims(list(frame.index.names), declaration.dims, name)
        levels = [frame.index.get_level_values(i).astype(coords[d].dtype) for i, d in enumerate(names)]
        rows = pd.Series(frame['VALUE'].to_numpy(dtype=float), index=pd.MultiIndex.from_arrays(levels, names=names))
        rows = rows.reorder_levels(dims)
        unknown = rows.index.difference(full)
        if len(unknown):
            raise ValueError(f"parameter '{name}' has rows at labels no set declares, e.g. {unknown[:3].tolist()}")
        series = rows.reindex(full, fill_value=default)
    if series.isna().any():
        raise ValueError(f"parameter '{name}' holds NaN, e.g. at {series[series.isna()].index[:3].tolist()}")
    return _typed(series.reset_index(name='value'), declaration)


def spec_dims(indices: list[str], dims: tuple[str, ...], name: str) -> list[str]:
    """otoole's index names as the spec's dims: a set named twice is the set, then its alias."""
    seen: Counter[str] = Counter()
    aliases = {source: alias for alias, source in SET_ALIASES.items()}
    spec = []
    for index in indices:
        seen[index] += 1
        spec.append(index if seen[index] == 1 else aliases.get(index, index))
    if sorted(spec) != sorted(dims):
        raise ValueError(f"'{name}' arrives over {indices} in otoole, and the spec declares it over {list(dims)}")
    return spec
