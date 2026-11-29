import importlib


def test_homelab_imports_and_env_defaults():
    """Prüft ob homelab importierbar ist und get_env funktioniert."""
    # homelab.env existiert ab v1.x, davor: homelab.connect.config
    try:
        mod = importlib.import_module("homelab.env")
        get_env = mod.get_env
    except (ImportError, ModuleNotFoundError):
        mod = importlib.import_module("homelab.connect.config")
        get_env = mod.get_env

    assert get_env("HOMELAB_STORAGE_MODE", "unset") in {
        "unset",
        "local-only",
        "local-hybrid",
        "external-only",
    }


def test_dataset_class_is_available():
    """Prüft ob Dataset importierbar ist."""
    try:
        from homelab.dataset import Dataset
    except (ImportError, ModuleNotFoundError):
        from homelab import Dataset  # type: ignore[attr-defined]

    assert Dataset is not None
