# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

OSeMOSYS (an energy system optimisation model) whose formulation lives in [mathspec](https://mathspec.readthedocs.io) YAML fragments, one per OSeMOSYS block, merged into one spec. [specsolve](https://github.com/fluxopt/specsolve) (pinned to a `main` commit after 0.13.0, the first to support mathspec 0.5) builds and solves that spec. [otoole](https://github.com/OSeMOSYS/otoole) reads the input data and writes the results. `README.md` holds the modelling decisions.

## Commands

```bash
uv sync                                    # install, incl. the pytest dev group
uv run pytest                              # whole suite on every core (-n auto; ~10 s on 16 cores, HiGHS ships with specsolve)
uv run pytest -n0 tests/test_behaviour.py -k salvage   # Gherkin scenarios by name, in one process
uv run pytest tests/test_bridge.py::test_a_gap_in_the_years_is_refused
uv run pytest tests/test_end_to_end.py -k utopia   # one dataset end to end
uv run osemosys run csv tests/fixtures/simplicity/data tests/fixtures/simplicity/config.yaml \
    --to-path results/ --solver highs      # expect objective 4497.31967

uv run python -m mathspec check src/osemosys_mathspec/spec/06_storage.yaml   # one fragment; only `given` notes
uv run python -c "import mathspec, osemosys_mathspec as o; print(mathspec.advice(o.load_spec()))"   # the merge; must be ()
uv run python -c "import mathspec, osemosys_mathspec as o; print(mathspec.to_markdown(o.load_spec()), end='')" > osemosys.md
```

CI (`.github/workflows/ci.yml`) runs `uv sync --locked` and `uv run pytest` on pushes to `main` and on pull requests. No linter or formatter is configured in `pyproject.toml`. The code uses single quotes, `from __future__ import annotations`, and lines up to about 120 characters.

## Architecture

```
otoole.read ─▶ bridge/inputs.py (sources) ─▶ specsolve.solve(spec, sources)
otoole.write ◀─ otoole ResultsPackage ◀─ bridge/results.py ◀─ specsolve Result
```

`api.run()` wires these steps together. `cli.py` is a thin wrapper over it.

### The spec is the source of truth

- `src/osemosys_mathspec/spec/` is the formulation, one fragment per OSeMOSYS block. It is translated from `osemosys.txt`, the original GNU MathProg file (OSeMOSYS_2017_11_08). Each constraint keeps its MathProg name, so compare against `osemosys.txt` when you change one.
- `api.load_spec()` merges the fragments with `mathspec.merge`, in sorted file order, under the description of `00_core.yaml`. The two-digit prefixes follow `osemosys.txt`, and the file order is the order of a merged sum's terms. The CLI (`python -m mathspec check|markdown`) reads one file, so the merge goes through Python.
- Each fragment must load alone. A name it reads from a sibling is a `given:` entry with the sibling's `dims` (an int parameter also needs `dtype: int`). A dimension it uses is declared again, identically, and its description is written once. Put a declaration in the block that defines it; a parameter several blocks read goes in `00_core.yaml`.
- A block adds to another block's sum with `adds_to:` on a given expression: TDC1 (`DiscountedCostByTechnology`, emissions), TDC2 (`DiscountedCostByRegion`, storage), EBa11 (`OutflowEachTS`, trade) and EBb4 (`OutflowAnnual`, trade).
- A fragment cannot divide by, or raise to the power of, an expression it reads under `given:` ([mathspec#862](https://github.com/energy-models/mathspec/issues/862)). So E5 writes `DiscountFactorMid` out in full, and `DiscountFactorMid` lives in `07_cost.yaml` with the one block that divides by it.
- `osemosys.md` is a rendering of the merged spec. Regenerate it after a spec change.
- The spec's `assumptions:` are the MathProg `check` statements. specsolve holds the data to them before the build and raises `DataError` naming the broken one.
- `mathspec` is pinned to `0.5.0a1`, which sorts every `dims` by name. `shift`, `sum_back` and `position()` need an ordered dimension, so `YEAR`, `SEASON`, `DAYTYPE` and `DAILYTIMEBRACKET` are declared `ordered: true`. An expression cannot read a dimension's coordinates, so `YearsSinceStart` and `YearsUntilEnd` are data prep. The discounting (`DiscountFactor`, `CapitalRecoveryFactor`, `PvAnnuity`, the salvage-value factors) is spec arithmetic on `(1 + rate)`, as `osemosys.txt` writes it, since mathspec accepts a sum as a power base or divisor.
- The spec is not in `python -m mathspec canonical` form. `python -m mathspec diff a.yaml b.yaml` compares two specs in that form. Do not overwrite a fragment with `canonical -o`: it reorders the file and drops all its comments.

### specsolve: knows mathspec, not OSeMOSYS

- `specsolve.solve(spec, sources, solver)` attaches the data, checks the assumptions, builds and solves (HiGHS, Gurobi or Xpress). It returns a `Result` (`status`, `termination_condition`, `has_primal`, `objective`, `to_pandas(name)`) whatever the solver concluded; an infeasible model is `termination_condition == 'infeasible'`.
- It refuses bad data with `specsolve.errors.DataError` (a `ValueError`): a broken assumption, NaN, a wrong label type, or a non-finite coefficient in a kept row (such as a zero discount rate in `CapitalRecoveryFactor`).
- A mathspec operator it does not support is its concern, not this repo's. Do not special-case OSeMOSYS around it; raise an issue upstream.

### Bridge (`bridge/`): knows otoole and OSeMOSYS

- `inputs.from_otoole` returns specsolve's `sources`: each dim's labels as a list (int dims sorted; that order is what `shift`, `sum_back` and `position()` count in), each parameter as a tidy `(dims..., value)` frame dense over its declared dims with every missing row its otoole default (a number when it has no dims, cast to `int` where declared), and `TradeReverse`. Dense matters because mathspec refuses a missing row by default, but OSeMOSYS reads the default. It refuses NaN in a parameter.
- Data-prep parameters (`YearsSinceStart`, `YearsUntilEnd`, `DailyTimeBracketCount`, `DiscountRateIdv`) are derived in `prep.py` and registered, in dependency order, in the `DERIVED` dict in `inputs.py`. A `DERIVED` entry applies only where otoole supplies the parameter neither rows nor a default, which is how `DiscountRateIdv` falls back to `DiscountRate`. A new data-prep parameter needs three things: a spec declaration, a function in `prep.py`, and a `DERIVED` entry.
- `_REGION` is the far end of a trade route. `SET_ALIASES` maps it to otoole's `REGION`. otoole names both columns `REGION`, so `inputs.spec_dims` maps a repeated index name back to its alias by position. Parameter columns and result indices are matched to the spec's dims by name, never by position.
- `TradeReverse` is the only relation. `prep.trade_reverse` builds it.
- `prep.check_consecutive` refuses gaps in `YEAR`, `SEASON` and `DAYTYPE`. The spec reads the previous label by position, and MathProg reads it by value.
- `results.py` reads only the spec variables that the otoole config lists as `type: result`. A `ReadResults` subclass hands them to otoole, and otoole calculates every other listed result.

## Tests and fixtures

- `test_bridge.py` checks defaults, aliases and data prep against minimal otoole-shaped inputs, asserting on the returned sources.
- `test_end_to_end.py` solves SIMPLICITY and UTOPIA end to end. It asserts each dataset's GLPK objective from `GLPK_OBJECTIVE` (relative tolerance 1e-6) and that `advice(load_spec())` is empty. Per fragment, it asserts that advice holds only `given` notes. It also asserts that the merge without each optional block (trade, storage, limits, reserve margin, RE target, emissions) leaves nothing under `given` and that the bridge reads SIMPLICITY's data for it, and that `osemosys.md` equals `mathspec.to_markdown(load_spec())`. Any spec, bridge or specsolve version change must keep these objectives. Run one dataset with `-k utopia` or `-k simplicity`.
- `test_behaviour.py` runs the Gherkin features in `tests/features/` (pytest-bdd), one per OSeMOSYS block. A scenario names its sets and parameter rows over the spec's dims; `*` is every label of the set, a later row overrides an earlier one, and a row left out takes its default from the SIMPLICITY config. Only MODE_OF_OPERATION, SEASON, DAYTYPE, DAILYTIMEBRACKET, EMISSION and STORAGE default, to one label each (`UNNAMED_SETS`), since a model cannot be built over an empty set; a scenario names REGION, YEAR, TIMESLICE, FUEL and TECHNOLOGY itself. Expected values are worked out by hand from `osemosys.txt`, and each objective was matched by GLPK on `osemosys.txt` when the scenario was written. Add a step only where the existing ones cannot state a behaviour, and keep scenario names unique across files, since they become test names. Each scenario builds and solves a full model with specsolve; `Then the model is infeasible` reads `termination_condition`, and `Then the data is refused for` matches the `ValueError` (bridge) or `DataError` (specsolve) message.
- Each dataset fixture has `config.yaml` (otoole config), `data/` (otoole CSVs) and a note with the `glpsol` command that produced its reference (`ATTRIBUTION.md` or `REFERENCE.md`). A new dataset needs that layout and an entry in `GLPK_OBJECTIVE`.

## Outside the package

`results/` and `test.lp` (a 24 MB LP dump) are run outputs. The root `config.yaml` is an otoole user config that differs from the SIMPLICITY fixture's config. The VS Code workspace also opens the sibling repo `../OSeMOSYS/OSeMOSYS_GNU_MathProg`.
