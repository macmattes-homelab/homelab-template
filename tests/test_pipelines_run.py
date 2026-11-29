import os
import runpy
import subprocess
import sys
from pathlib import Path
from unittest.mock import patch

TEMPLATE_ROOT = Path(__file__).resolve().parents[1]
TEST_PIPELINE = Path(__file__).resolve().parent / "pipelines" / "test_pipeline.py"


def _run_test_pipeline():
    env = os.environ.copy()
    env.update({
        "HOMELAB_STORAGE_BACKEND": "local",
        "HOMELAB_STORAGE_MODE": "local-only",
        "HOMELAB_DATASET_BACKEND": "delta",
        "HOMELAB_STORAGE_DISABLE_S3": "true",
    })
    subprocess.run(
        [sys.executable, str(TEST_PIPELINE)],
        cwd=TEMPLATE_ROOT,
        check=True,
        env=env,
    )


def test_pipeline_example_runs_and_writes_datasets():
    from homelab.dataset import Dataset

    _run_test_pipeline()
    df_a = Dataset("datasets/step_a").read().to_pandas()
    df_b = Dataset("datasets/step_b").read().to_pandas()
    assert len(df_a) == len(df_b) == 3
    assert (df_b["value_scaled"] == df_a["value"] * 2).all()
    report = Dataset("datasets/step_report").read().to_pandas()
    assert report["step_c_consistent"].iloc[0]


def test_run_pipelines_selected_steps_only():
    """HOMELAB_RUN_STEPS führt nur die gelisteten Steps aus (kein voller Lauf)."""
    from homelab.dataset import Dataset

    env = os.environ.copy()
    env.update({
        "HOMELAB_STORAGE_BACKEND": "local",
        "HOMELAB_STORAGE_MODE": "local-only",
        "HOMELAB_DATASET_BACKEND": "delta",
        "HOMELAB_STORAGE_DISABLE_S3": "true",
        "HOMELAB_RUN_STEPS": "step_a",
    })
    result = subprocess.run(
        [sys.executable, "run_pipelines.py"],
        cwd=TEMPLATE_ROOT,
        check=True,
        env=env,
        capture_output=True,
        text=True,
    )
    assert "Running step: step_a" in result.stdout
    assert "Running step: step_b" not in result.stdout
    df_a = Dataset("datasets/step_a").read().to_pandas()
    assert len(df_a) == 3


def test_dag_scan_does_not_run_pipeline(capsys):
    """Der DAG-Scanner darf die Pipeline beim Import nicht ausfuehren.

    Regression: ``pipeline_example.py`` rief frueher ``pipeline.run()`` auf
    Modulebene auf. Da ``search_steps`` die Pipeline-Module importiert, wurde
    die Pipeline so beim DAG-Erstellen als Nebeneffekt gestartet und der
    DAG-Upload schlug fehl.
    """
    from homelab.pipelines.search import search_steps

    env = {
        "HOMELAB_STORAGE_BACKEND": "local",
        "HOMELAB_STORAGE_MODE": "local-only",
        "HOMELAB_DATASET_BACKEND": "delta",
        "HOMELAB_STORAGE_DISABLE_S3": "true",
    }
    with patch.dict(os.environ, env):
        steps = search_steps(TEMPLATE_ROOT / "pipelines")

    captured = capsys.readouterr()
    assert "Pipeline completed" not in captured.out
    assert steps == []


def test_run_pipelines_steps_with_upstream_deps():
    """HOMELAB_RUN_DEPS=upstream zieht die Vorgänger-Kette mit."""
    env = os.environ.copy()
    env.update({
        "HOMELAB_STORAGE_BACKEND": "local",
        "HOMELAB_STORAGE_MODE": "local-only",
        "HOMELAB_DATASET_BACKEND": "delta",
        "HOMELAB_STORAGE_DISABLE_S3": "true",
        "HOMELAB_RUN_STEPS": "step_c",
        "HOMELAB_RUN_DEPS": "upstream",
    })
    result = subprocess.run(
        [sys.executable, "run_pipelines.py"],
        cwd=TEMPLATE_ROOT,
        check=True,
        env=env,
        capture_output=True,
        text=True,
    )
    # Reihenfolge: Vorgänger zuerst (Toposort)
    out = result.stdout
    assert "Running step: step_a" in out
    assert "Running step: step_b" in out
    assert "Running step: step_c" in out
    assert out.index("step_a") < out.index("step_b") < out.index("step_c")
