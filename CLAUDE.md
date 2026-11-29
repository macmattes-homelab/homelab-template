# Homelab Analyse-Projekt

## Setup

```bash
./bootstrap.sh
```

## Befehle

```bash
make test    # pytest
make lint    # ruff
```

## Projektstruktur

- `steps/` — Transform-Steps mit `@transform`
- `pipelines/` — Pipeline-Einstiegspunkte
- `run_pipelines.py` — führt alle Steps aus (oder selektiv via `HOMELAB_RUN_PIPELINE` / `HOMELAB_RUN_STEPS` + `HOMELAB_RUN_DEPS`)
- `tests/` — pytest

## Steps anlegen

```python
import polars as pl
from homelab.transform import transform, Input, Output

@transform(
    raw_daten=Input("raw/daten", fmt="delta"),
    processed_daten=Output("processed/daten", fmt="delta"),
)
def mein_step(raw_daten, processed_daten):
    df = raw_daten.dataframe()
    # ... Transformation
    processed_daten.write_dataframe(df)
```

## Pipelines ausführen

```bash
# Alle Pipelines
python run_pipelines.py

# Nur einen bestimmten Step
HOMELAB_RUN_PIPELINE=mein_step python run_pipelines.py

# Nur bestimmte Steps (komma-separiert)
HOMELAB_RUN_STEPS=step_a,step_b python run_pipelines.py

# Step-Kette mit Abhängigkeiten (upstream/downstream/both/exact)
HOMELAB_RUN_STEPS=step_c HOMELAB_RUN_DEPS=upstream python run_pipelines.py
```

## Umgebung

`.env` aus `.env.template` kopieren und anpassen.
