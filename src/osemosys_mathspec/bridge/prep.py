"""The parameters and relations the spec marks as *data prep*.

They are what the spec cannot state, derived from what otoole reads.

Each function reads the ordered coordinates, and any tidy source the bridge
has already built, in the spec's dimension names.
"""

from __future__ import annotations

import numpy as np
import pandas as pd

#: Dimensions the spec steps along by position (`y-1`, `ls-1`, `ld-1`), so a
#: gap in their integer labels would change the model.
CONSECUTIVE = ('YEAR', 'SEASON', 'DAYTYPE')


def check_consecutive(coords: dict[str, pd.Index]) -> None:
    """Refuse integer labels with a gap along a dimension the spec shifts along.

    MathProg's ``y-1`` reads the year before by value, and the spec's ``shift``
    reads it by position. The two agree only when the labels are consecutive.
    """
    for dim in (dim for dim in CONSECUTIVE if dim in coords):
        labels = coords[dim].to_numpy()
        if len(labels) > 1 and not np.all(np.diff(labels) == 1):
            raise ValueError(
                f'{dim} must be consecutive integers, since the spec reads the previous {dim.lower()} '
                f'by position; got {labels.tolist()}'
            )


def years_since_start(coords: dict[str, pd.Index]) -> pd.DataFrame:
    """``y - min(YEAR)``."""
    years = coords['YEAR']
    return pd.DataFrame({'YEAR': years, 'value': years - years.min()})


def years_until_end(coords: dict[str, pd.Index]) -> pd.DataFrame:
    """``max(YEAR) - y + 1``."""
    years = coords['YEAR']
    return pd.DataFrame({'YEAR': years, 'value': years.max() - years + 1})


def daily_time_bracket_count(coords: dict[str, pd.Index]) -> int:
    return len(coords['DAILYTIMEBRACKET'])


def discount_rate_idv(coords: dict[str, pd.Index], rate: pd.DataFrame) -> pd.DataFrame:
    """``DiscountRate`` for every technology: OSeMOSYS's default where otoole supplies no ``DiscountRateIdv``."""
    technologies = pd.DataFrame({'TECHNOLOGY': coords['TECHNOLOGY']})
    return rate.merge(technologies, how='cross')[['REGION', 'TECHNOLOGY', 'value']]


def trade_reverse(coords: dict[str, pd.Index]) -> pd.DataFrame:
    """One row ``(r, rr, rr, r)`` per pair of regions: each route read from its far end."""
    pairs = pd.MultiIndex.from_product([coords['REGION'], coords['_REGION']], names=['REGION', '_REGION'])
    table = pairs.to_frame(index=False)
    table['reverse_region'] = table['_REGION']
    table['reverse_partner'] = table['REGION']
    return table
