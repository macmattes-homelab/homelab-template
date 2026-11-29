"""Beispiel-Pipeline – führt alle Steps im steps/ Verzeichnis aus.

Die Pipeline erkennt automatisch die Abhängigkeiten zwischen den Steps
anhand der Input/Output-Deklarationen und führt sie in der richtigen
Reihenfolge aus (DAG-basiert).

Steps:
  step_a  →  step_b  →  step_c
  (Rohdaten)  (Transform)  (Report)
"""

from homelab.pipelines import Pipeline

# Step-Quellen dieser Pipeline. Der DAG-Creator liest diese Liste, um die
# Pipeline im Frontend zur Auswahl anzubieten (ohne sie auszuführen).
PATHS = ["steps"]


def main() -> None:
    pipeline = Pipeline()
    for path in PATHS:
        pipeline.add(path)
    result = pipeline.run(run_all=True)
    print(f"Pipeline completed. Steps executed: {result}")


if __name__ == "__main__":
    # Guard: verhindert, dass der DAG-Scanner (search_steps importiert die
    # Module) die Pipeline als Nebeneffekt ausfuehrt. Gestartet wird sie ueber
    # run_pipelines.py (runpy mit run_name="__main__").
    main()
