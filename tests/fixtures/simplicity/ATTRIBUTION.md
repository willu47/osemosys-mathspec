# SIMPLICITY

The `data/` directory and `config.yaml` are copied unchanged from the OSeMOSYS
example model SIMPLICITY, <https://github.com/OSeMOSYS/simplicity>, at commit
`2e6a80ce99851aa53239f185d0ca87961fc95f73`. They are licensed under the
Creative Commons Attribution 4.0 International licence (see `LICENSE`).

## GLPK reference

`tests/test_end_to_end.py` compares against the objective GLPK 5.0 reports for
this data with `osemosys.txt` (OSeMOSYS_2017_11_08, identical to SIMPLICITY's
`OSeMOSYS.txt`):

```bash
otoole convert csv datafile data simplicity.txt config.yaml
pixi exec -s glpk glpsol -m ../../../osemosys.txt -d simplicity.txt
# OPTIMAL LP SOLUTION FOUND, obj = 4.497319670e+03
```

The short and fast formulations give the same objective. `osemosys_short.txt` (upstream
`9520268`) has a syntax error at line 372, a continuation of the commented-out Acc4, so
comment that line out first ([OSeMOSYS_GNU_MathProg#115](https://github.com/OSeMOSYS/OSeMOSYS_GNU_MathProg/issues/115)):

```bash
sed '372s/^/#/' ../../../osemosys_short.txt > osemosys_short_glpk.txt
pixi exec -s glpk glpsol -m osemosys_short_glpk.txt -d simplicity.txt
# OPTIMAL LP SOLUTION FOUND, obj = 4.497319670e+03
pixi exec -s glpk glpsol -m ../../../osemosys_fast.txt -d simplicity.txt
# OPTIMAL LP SOLUTION FOUND, obj = 4.497319670e+03
```
