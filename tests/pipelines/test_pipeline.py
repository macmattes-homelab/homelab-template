from pathlib import Path

from homelab.pipelines import Pipeline

pipeline = Pipeline()
pipeline.add(str(Path(__file__).resolve().parents[1] / "steps"))
pipeline.run(run_all=True)
