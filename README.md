# osemosys-mathspec

OSeMOSYS with its formulation kept as [mathspec](https://mathspec.readthedocs.io)
fragments, one per OSeMOSYS block, merged into one spec, the model built
and solved with [specsolve](https://github.com/fluxopt/specsolve),
and the data read and written in every OSeMOSYS format by
[otoole](https://github.com/OSeMOSYS/otoole).

Three formulations ship, each translated from its upstream MathProg file:
`long` (`osemosys.txt`, the default), `short` (`osemosys_short.txt`) and `fast`
(`osemosys_fast.txt`). Short and fast substitute long's accounting variables
into the constraints; fast also prunes the domains. `FORMULATIONS.md` compares
them: spec and model size, objectives, the constraints each keeps, and where
they differ.

```bash
uv sync
uv run osemosys run csv tests/fixtures/simplicity/data tests/fixtures/simplicity/config.yaml \
    --to-path results/ --solver highs --formulation long
# optimal: objective 4497.31967   (GLPK on osemosys.txt: 4.497319670e+03)
```

From Python:

```python
from osemosys_mathspec import run

solved = run('config.yaml', 'csv', 'data/', to_format='excel', to_path='results.xlsx', formulation='fast')
solved.objective, solved.result  # specsolve's Result: status, primal values
```

## How it fits together

```
otoole.read ──▶ bridge/inputs.py ──▶ specsolve.solve(spec, sources)
  (csv, excel,    dense defaults,       assumptions held, model built,
   datafile)      data prep → sources   HiGHS / Gurobi / Xpress          │
otoole.write ◀── otoole ResultsPackage ◀── bridge/results.py ◀── Result ◀┘
```

| Path | What it holds |
|---|---|
| `src/osemosys_mathspec/spec/<formulation>/` | One folder per formulation (`long`, `short`, `fast`), one fragment per block, translated from `osemosys.txt`, `osemosys_short.txt` or `osemosys_fast.txt`. `api.load_spec(formulation)` merges them; `osemosys.md`, `osemosys_short.md` and `osemosys_fast.md` render the merges |
| `compare.py` | Generates `FORMULATIONS.md` |
| `bridge/inputs.py` | otoole's frames to specsolve sources: tidy frames, **every** parameter filled with its otoole default |
| `bridge/prep.py` | The parameters the spec marks as data prep: `YearsSinceStart`, `YearsUntilEnd`, `DailyTimeBracketCount`, `DiscountRateIdv` where otoole has none, and the `TradeReverse` relation |
| `bridge/results.py` | Solved variables as otoole results. otoole's ResultsPackage calculates any other result the config lists |

## The spec in fragments

Each file in `spec/<formulation>/` is one OSeMOSYS block and loads on its own; the three formulations use the same file names. The two-digit
prefixes follow `osemosys.txt`, and `load_spec()` merges the files in that order:

`00_core` (the model description and the parameters several blocks read),
`01_demand`, `02_capacity`, `03_balance`, `04_trade`, `05_accounting`,
`06_storage`, `07_cost` (with the objective), `08_limits`, `09_reserve_margin`,
`10_re_target`, `11_emissions`.

- A name one fragment reads from another is a `given:` entry with its `dims`.
- A block that adds to another block's sum does so with `adds_to:`. Four sums are
  built this way: emissions adds its penalty to `DiscountedCostByTechnology`
  (TDC1), storage adds its cost to `DiscountedCostByRegion` (TDC2), and trade adds
  its flows to `OutflowEachTS` (EBa11) and `OutflowAnnual` (EBb4).
- Trade, storage, the limits, the reserve margin, the renewable target and
  emissions are optional: the merge without any one of them still resolves, and
  the bridge still reads its data.
- A fragment cannot divide by an expression it reads under `given:`
  ([mathspec#862](https://github.com/energy-models/mathspec/issues/862)), so E5
  writes `DiscountFactorMid` out in full.

```bash
uv run python -m mathspec check src/osemosys_mathspec/spec/long/06_storage.yaml   # only `given` notes
uv run python -c "from osemosys_mathspec.compare import render_markdown; render_markdown()"   # osemosys.md, osemosys_short.md, osemosys_fast.md
uv run python -m osemosys_mathspec.compare > FORMULATIONS.md
```

## Decisions worth knowing

- **Every otoole default is filled in.** mathspec refuses a missing parameter row
  by default. OSeMOSYS reads the default instead, and in SIMPLICITY `OperationalLifeStorage` (default 0, no rows) decides
  which salvage-value rows exist.
- **specsolve builds the model.** It tracks absence (a masked variable, a vacated
  `shift` edge, an unmapped relation row removes the row, or one summand of a sum),
  holds the data to the spec's `assumptions:` (the MathProg `check` statements),
  and refuses NaN data and a non-finite coefficient in a kept row with a `DataError`.
  A zero discount rate is refused, since `CapitalRecoveryFactor` divides by it, as
  `osemosys.txt` does.
- **A window of 0 is empty.** `sum_back(..., window=OperationalLife)` with a life of
  0 accumulates nothing, as MathProg's `sum{yy: 0 <= y-yy < 0}` does.
- **Years, seasons and day types must be consecutive integers**, because the spec
  reads the previous one by position. The bridge refuses a gap.

## Operators

Which mathspec operators are supported is specsolve's concern; the OSeMOSYS spec
uses `shift`, `sum_back`, `position()`, `at(...)` over a relation, `cases:` and
`where:` masks.

## Tests

`uv run pytest` runs the bridge, the fragments of each formulation (each loads alone,
the merge has no advice and renders as its `osemosys*.md`, the merge without each
optional block resolves and reads SIMPLICITY's data), and every formulation on
SIMPLICITY and UTOPIA end to end against GLPK's objective (relative tolerance 1e-6).
Short's and fast's written results must agree with long's, except short's
`CapitalInvestment`, which short never constrains, and SIMPLICITY's per-technology
results, where several technologies tie at the optimum. `FORMULATIONS.md` must equal
the generator's output outside its timings. The SIMPLICITY data is CC-BY-4.0. See `tests/fixtures/simplicity/ATTRIBUTION.md`.
The UTOPIA reference is in `tests/fixtures/utopia/REFERENCE.md`.

`tests/features/` states OSeMOSYS behaviour in Gherkin, one feature per block: demand
is met at least cost, capacity covers the peak, salvage value is credited, a limit
binds, storage shifts energy into the night. Each scenario is a model small enough to
work out by hand, and its expected values were worked out from `osemosys.txt` and
matched by GLPK on it. `tests/test_behaviour.py` holds the steps:

```gherkin
Scenario: Residual capacity is used before new capacity is built
  Given ResidualCapacity is
    | REGION | TECHNOLOGY | YEAR | VALUE |
    | R1     | PLANT      | *    | 60    |
  When the model is solved
  Then NewCapacity is
    | REGION | TECHNOLOGY | YEAR | VALUE |
    | R1     | PLANT      | 2020 | 100   |
```

A table's columns are the parameter's or variable's dims, `*` is every label of that
set, and a row the scenario leaves out takes its otoole default. The suite runs on
every core (`-n auto`, pytest-xdist); pass `-n0` to run in one process.
