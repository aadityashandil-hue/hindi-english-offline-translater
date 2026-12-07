"""
test_model_manager.py - Unit tests for model loading, caching, and device management.
"""

import sys
import pytest
from pathlib import Path
from src.model_manager import (
    ModelManager,
    ModelNotFoundError,
    get_default_models_dir,
    DIRECTION_HI_TO_EN,
    DIRECTION_EN_TO_HI,
)


def test_model_manager_initialization():
    """Verify ModelManager initializes and detects compute device."""
    manager = ModelManager()
    device = manager.get_device()
    assert device.type in ("cpu", "cuda")
    assert isinstance(manager.is_cuda_available(), bool)


def test_models_availability():
    """Verify that both local model directories are recognized as available."""
    manager = ModelManager()
    assert manager.is_model_available(DIRECTION_HI_TO_EN) is True
    assert manager.is_model_available(DIRECTION_EN_TO_HI) is True
    assert manager.is_model_available("invalid-direction") is False


def test_invalid_direction_raises_error():
    """Verify that passing an unsupported direction raises ValueError."""
    manager = ModelManager()
    with pytest.raises(ValueError, match="Invalid direction"):
        manager.get_model_path("french-to-spanish")


def test_missing_model_raises_model_not_found(tmp_path):
    """Verify that a nonexistent model directory raises ModelNotFoundError."""
    manager = ModelManager(models_dir=tmp_path)
    with pytest.raises(ModelNotFoundError):
        manager.get_model_and_tokenizer(DIRECTION_HI_TO_EN)


def test_model_caching():
    """Verify that requesting the same model twice returns the cached instance."""
    manager = ModelManager()
    m1, t1 = manager.get_model_and_tokenizer(DIRECTION_HI_TO_EN)
    m2, t2 = manager.get_model_and_tokenizer(DIRECTION_HI_TO_EN)

    # Must be the exact same objects in memory (caching check)
    assert m1 is m2
    assert t1 is t2


def test_default_models_dir_unfrozen():
    """Verify default models directory resolves to project_root/models when unfrozen."""
    models_dir = get_default_models_dir()
    expected = Path(__file__).resolve().parent.parent / "models"
    assert models_dir == expected
    assert models_dir.exists()


def test_default_models_dir_frozen(monkeypatch, tmp_path):
    """Verify default models directory resolves next to sys.executable in PyInstaller frozen mode."""
    fake_exe = tmp_path / "dist" / "main.exe"
    monkeypatch.setattr(sys, "frozen", True, raising=False)
    monkeypatch.setattr(sys, "executable", str(fake_exe))

    models_dir = get_default_models_dir()
    assert models_dir == tmp_path / "dist" / "models"

    manager = ModelManager()
    assert manager.models_dir == tmp_path / "dist" / "models"

