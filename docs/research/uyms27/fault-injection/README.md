# Fault injection through DSM's Model Data Generator

Experiment behind `../paper.tex`. Known misconfigurations are injected into the
**source repositories** of synthetic systems as candidate versions; unmodified MDG
code produces the Model Setup Data; an open reference gate checks it.

Unmodified MDG code: the production service, git adapter, manifest/import parser,
mandatory file and field checks, graph builder, file store. Supplied through MDG's
ports, because MDG's own versions are stand-ins or need a server: the configuration
database (in memory) and four file parsers (`dsm/production.py`). The gate
(`gate/gate.py`) is a reference implementation of the rule catalog; DSM has no
verification component yet.

```bash
pip install -e "../../../../mdg[dev]"
python run.py                 # tens of minutes on 16 cores; needs git and ~1 GB in $TMPDIR
python timing.py              # sequential, on an idle machine
sh oracle/run.sh <dds_oracle binary>   # after building oracle/dds_oracle.cpp with Fast DDS 3.0
python analyze.py             # out/tab_*.tex and out/macros.tex, read by the paper
python -m pytest tests
python example/run.py         # the paper's worked example
```

| Path | Role |
|---|---|
| `model.py`, `rubric.py` | DDS matching rules, dependency projection, S1–S4 rubric |
| `gate/` | configuration generator and reference gate (`--view msd`, `topic-max`, `topic-min`, `full`) |
| `operators/` | 14 fault and 6 benign operators |
| `dsm/` | descriptor → git repositories → MDG → descriptor |
| `oracle/` | independent check with Fast DDS |
| `schema.md` | the descriptor |

The generator uses only scale figures of the platform profiles; it holds no
operational configuration data. The gate and the operators share `model.py`, so full
detection shows that data and rules survive the pipeline, not that the rules are
right; the Fast DDS oracle checks the latter.
