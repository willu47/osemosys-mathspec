# UTOPIA

`config.yaml` is a copy of SIMPLICITY's otoole config. It declares exactly the
sets and parameters in `data/`.

## GLPK reference

`tests/test_end_to_end.py` compares against the objective GLPK 5.0 reports for
this data with `osemosys.txt` (OSeMOSYS_2017_11_08):

```bash
# from the repository root; glpsol writes results/SelectedResults.csv into its working directory
uv run otoole convert csv datafile tests/fixtures/utopia/data utopia.txt tests/fixtures/utopia/config.yaml
pixi exec -s glpk glpsol -m osemosys.txt -d utopia.txt
# OPTIMAL LP SOLUTION FOUND, obj = 2.974758860e+04
```

The short and fast formulations give the same objective. `osemosys_short.txt` (upstream
`9520268`) has a syntax error at line 372, a continuation of the commented-out Acc4, so
comment that line out first ([OSeMOSYS_GNU_MathProg#115](https://github.com/OSeMOSYS/OSeMOSYS_GNU_MathProg/issues/115)):

```bash
sed '372s/^/#/' osemosys_short.txt > osemosys_short_glpk.txt
pixi exec -s glpk glpsol -m osemosys_short_glpk.txt -d utopia.txt
# OPTIMAL LP SOLUTION FOUND, obj = 2.974758860e+04
pixi exec -s glpk glpsol -m osemosys_fast.txt -d utopia.txt
# OPTIMAL LP SOLUTION FOUND, obj = 2.974758860e+04
```

GLPK passes every `check` statement and solves the problem as an LP (no integer columns).
HiGHS through this package gives 29747.59421, a relative difference of 1.9e-7.
