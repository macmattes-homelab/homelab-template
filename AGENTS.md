# Agent Instructions

## Scope
Template für Homelab-Analyse-Projekte. Änderungen hier dienen als Basis für neue Projekte – einfach und verständlich halten.

## Setup
```bash
./bootstrap.sh       # Linux/macOS (installiert alles in .venv + homelab from Gitea)
./bootstrap.ps1      # Windows PowerShell (gleiches Verhalten)
```

## Wichtige Befehle
- Tests: `pytest`
- Demo: `make run`
- Lint: `make lint`
- Pipeline ausführen: `poetry run pipelines run -r`

## Konventionen
- Einfaches, lesbares Python; keine unnötigen Abstraktionen
- Neue Pipeline-Steps in `pipelines/<name>/step_<name>.py`
- Integrationstests mit `@pytest.mark.integration` markieren
- README und CLAUDE.md bei Verhaltensänderungen aktualisieren

## CI-Serialisierung (HOM-2648)
- **Nie pushen** solange fürs gleiche Repository noch eine Pipeline läuft.
- Ausnahme: Cron-basierte oder manuelle Monitor-Pipelines (monitor-flow, daily-monitor-flow, deploy-portainer).
- **Pre-Push-Hook:** Ein Git Pre-Push-Hook in `.githooks/pre-push` blockt den Push bei laufenden Pipelines.
- **Installation:** `bash scripts/install-pre-push-hook.sh` (einmalig pro Workspace)
- **Credentials:** `WOODPECKER_URL` und `WOODPECKER_TOKEN` via env oder `~/.woodpecker-credentials`

# LLM Wiki

Dieses Repository verwendet ein LLM-Wiki im Ordner `wiki/`.

Regeln:
- Erstelle, ändere und lösche Wiki-Inhalte nur innerhalb von `./wiki/`.
- Lege keine Wiki-Dateien außerhalb von `./wiki/` an.
- Verwende `./wiki/raw/` für Quellmaterial.
- Verwende `./wiki/wiki/` für die eigentlichen Wiki-Seiten.
- Verwende `./wiki/index.md` für Navigation.
- Verwende `./wiki/log.md` für chronologische Einträge.
- Wiki-Seiten sind normale Markdown-Dateien mit YAML-Frontmatter.
- Schema-Quelle ist `./wiki/SCHEMA.md`.
