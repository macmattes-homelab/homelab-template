# Homelab Analyse-Template

> **⚠️ Kopiervorlage — nicht direkt editieren**
>
> Dieses Repository ist eine Vorlage für neue Analyse-Projekte.
> **Forke oder kopiere es** – ändere die Vorlage selbst nur via Pull-Request
> mit Review durch ein Core-Team-Mitglied.
> Siehe [CODEOWNERS](.gitea/CODEOWNERS).

Template für neue Analyse-Projekte auf Basis der Homelab-Infrastruktur.

Siehe auch das Haupt-Repo [`homelab`](https://github.com/macmattes-homelab/homelab) für die zugrundeliegende Library (Dataset-Abstraktion, Storage-Backends, Vault, InfluxDB, Pipeline-Orchestrierung).

## Schnellstart

**Linux/macOS:**
```bash
./bootstrap.sh
. .venv/bin/activate
pytest
```

**Windows (PowerShell):**
```powershell
.\bootstrap.ps1
.\.venv\Scripts\Activate.ps1
pytest
```

`bootstrap.sh` / `bootstrap.ps1` legen ein `.venv` an, installieren das `homelab`-Paket aus der internen Gitea-PyPI sowie `pytest`, `pytest-cov` und `ruff`, installieren ggf. `requirements.txt` und kopieren `.env.template` → `.env`.

Die PyPI-URL kann mit `HOMELAB_PYPI_URL` überschrieben werden.

## Umgebungsvariablen

`.env.template` enthält alle verfügbaren Variablen. Die wichtigsten:

| Variable | Beschreibung |
|---|---|
| `HOMELAB_STORAGE_MODE` | `local-only`, `local-hybrid`, `external-only` |
| `HOMELAB_MINIO_ENDPOINT` | MinIO-Endpunkt |
| `HOMELAB_MINIO_ACCESS_KEY` | MinIO Access Key |
| `HOMELAB_MINIO_SECRET_KEY` | MinIO Secret Key |

## Steps anlegen

Eigene Transform-Schritte in `steps/step_<name>.py`:

```python
import polars as pl
from homelab.transform import transform, Input, Output

@transform(
    rohdaten=Input("raw/meine_daten", fmt="delta"),
    ergebnis=Output("processed/meine_daten", fmt="delta"),
)
def mein_step(rohdaten, ergebnis):
    df = rohdaten.dataframe()
    # ... Transformation
    ergebnis.write_dataframe(df)
```

### Dataset-Namen (Kollisionsschutz)

Dataset-Pfade sind im Bucket **global** (Schlüssel = virtueller Pfad). Nutze für
alle Inputs/Outputs einen **repo-spezifischen Präfix**, damit deine Datasets nicht
mit denen anderer Projekte kollidieren:

```python
@transform(
    rohdaten=Input("<repo-name>/raw/meine_daten", fmt="delta"),
    ergebnis=Output("<repo-name>/processed/meine_daten", fmt="delta"),
)
```

Beispiel: Im Repo `delta-test` heißen die Datasets `delta-test/step_a`,
`delta-test/step_report`, …

## Pipelines ausführen

```bash
# Alle Steps
python run_pipelines.py

# Nur einen bestimmten Step
HOMELAB_RUN_PIPELINE=mein_step python run_pipelines.py

# Nur bestimmte Steps (komma-separiert)
HOMELAB_RUN_STEPS=step_a,step_b python run_pipelines.py

# Step-Kette mit Abhängigkeiten: upstream (+Vorgänger), downstream (+Nachfolger), both, exact (Default)
HOMELAB_RUN_STEPS=step_c HOMELAB_RUN_DEPS=upstream python run_pipelines.py
```

## CI/CD (Woodpecker)

| Pipeline | Trigger | Beschreibung |
|---|---|---|
| `tests.yml` | Jeder Push / PR | Tests mit homelab-base-image; im Template-Repo zusätzlich Bootstrap-Test |
| `pipeline.yml` | Push auf `main` + manuell | Führt alle Steps mit homelab-base-image aus |

Für selektive Ausführung (Cron oder manueller Trigger): lokal `HOMELAB_RUN_PIPELINE=<step_name>` bzw. `HOMELAB_RUN_STEPS=<step_a,step_b>` setzen, optional mit `HOMELAB_RUN_DEPS=upstream|downstream|both|exact` für die Abhängigkeitsauflösung. Beim manuellen Auslösen des `pipeline.yml`-Workflows (Gitea Actions, z. B. aus dem HomeLab-Frontend) können Step-Liste und Deps-Modus über die Workflow-Inputs `steps` und `deps` übergeben werden.

Extra-Abhängigkeiten für die Analyse in `requirements.txt` eintragen — werden vor jedem Pipeline-Run installiert.

## DevContainer (VSCode / VSCodium)

1. Repo klonen und in VSCode/VSCodium öffnen
2. „Reopen in Container" wählen (F1 → *Dev Containers: Reopen in Container*)
3. `./bootstrap.sh` läuft automatisch

**VSCodium Flatpak — einmalige Vorbereitung:**
```bash
cat > ~/.local/bin/docker << 'EOF'
#!/bin/bash
exec /usr/bin/flatpak-spawn --host /usr/bin/docker "$@"
EOF
chmod +x ~/.local/bin/docker

flatpak override --user \
  --env=PATH="$HOME/.local/bin:/app/bin:/usr/local/bin:/usr/bin:/bin" \
  com.vscodium.codium
```
