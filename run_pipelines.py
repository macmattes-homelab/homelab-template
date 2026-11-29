import os
import runpy
from pathlib import Path

pipelines_dir = Path("pipelines")
target = os.getenv("HOMELAB_RUN_PIPELINE")
steps_env = os.getenv("HOMELAB_RUN_STEPS")
deps_env = os.getenv("HOMELAB_RUN_DEPS", "exact")

if steps_env:
    # Ausgewählte Steps ausführen (komma-separiert, z. B. aus dem Frontend).
    # HOMELAB_RUN_DEPS steuert, ob Abhängigkeiten mitlaufen:
    # exact (nur Auswahl), upstream (+Vorgänger), downstream (+Nachfolger), both.
    from homelab.pipelines import Pipeline

    steps = [s.strip() for s in steps_env.split(",") if s.strip()]
    pipeline = Pipeline()
    pipeline.add("steps")
    result = pipeline.run(steps=steps, deps=deps_env)
    print(f"Pipeline completed. Steps executed: {result}")
elif target:
    # run_name="__main__": Pipeline-Dateien starten nur beim echten Lauf,
    # nicht beim Import durch den DAG-Scanner.
    runpy.run_path(str(pipelines_dir / f"{target}.py"), run_name="__main__")
else:
    for f in sorted(pipelines_dir.glob("*.py")):
        runpy.run_path(str(f), run_name="__main__")
