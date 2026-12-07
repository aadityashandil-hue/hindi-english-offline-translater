"""
model_manager.py - Manages loading, caching, and hardware assignment for local MarianMT models.

Academic Level: Final-Year Project
Author: AI-Based Hindi-English Offline Translator Team

Key Responsibilities:
1. Locate pretrained models in the local `models/` directory.
2. Load models strictly with `local_files_only=True` (zero network dependency).
3. Cache loaded models in memory to avoid redundant, expensive reload operations.
4. Auto-detect CUDA GPU acceleration if available, with robust CPU fallback.
5. Provide clear, descriptive error messages for missing or corrupted files.
"""

import os
import sys
from pathlib import Path
from typing import Tuple, Optional, Dict
import torch
from transformers import MarianTokenizer, MarianMTModel

# Canonical direction identifiers
DIRECTION_HI_TO_EN = "hi-en"
DIRECTION_EN_TO_HI = "en-hi"

# Model folder names mapped to directions
MODEL_FOLDERS: Dict[str, str] = {
    DIRECTION_HI_TO_EN: "opus-mt-hi-en",
    DIRECTION_EN_TO_HI: "opus-mt-en-hi",
}


class ModelNotFoundError(FileNotFoundError):
    """Raised when a requested offline model folder does not exist or is incomplete."""
    pass


def get_default_models_dir() -> Path:
    """
    Resolve the default directory for offline MarianMT models.

    When running in PyInstaller frozen mode (executable mode):
        Resolves to '<executable_dir>/models', ensuring models stored externally
        adjacent to the executable are found without bundling them into the binary.

    When running in standard Python development mode:
        Resolves to '<project_root>/models'.

    Returns:
        Path to the offline models directory.
    """
    if getattr(sys, "frozen", False):
        base_dir = Path(sys.executable).resolve().parent
    else:
        base_dir = Path(__file__).resolve().parent.parent
    return base_dir / "models"


class ModelManager:
    """
    Singleton-capable manager for local MarianMT translation models.
    Ensures models are loaded from disk only once and cached in memory.
    """

    def __init__(self, models_dir: Optional[Path] = None):
        """
        Initialize the ModelManager.
        
        Args:
            models_dir: Optional custom path to the models directory.
                        Defaults to '<project_root>/models' or '<exe_dir>/models' when frozen.
        """
        if models_dir is None:
            self.models_dir = get_default_models_dir()
        else:
            self.models_dir = Path(models_dir)

        # Detect compute device: CUDA GPU if available, else standard CPU
        if torch.cuda.is_available():
            self.device = torch.device("cuda")
        else:
            self.device = torch.device("cpu")

        # In-memory cache to store loaded (model, tokenizer) tuples
        self._cache: Dict[str, Dict[str, object]] = {}

    def get_device(self) -> torch.device:
        """Return the current torch device being used (CPU or CUDA)."""
        return self.device

    def is_cuda_available(self) -> bool:
        """Check if CUDA GPU acceleration is available."""
        return self.device.type == "cuda"

    def get_model_path(self, direction: str) -> Path:
        """
        Get the local directory path for a given translation direction.
        
        Args:
            direction: 'hi-en' or 'en-hi'
        """
        if direction not in MODEL_FOLDERS:
            valid_dirs = list(MODEL_FOLDERS.keys())
            raise ValueError(f"Invalid direction '{direction}'. Supported directions: {valid_dirs}")
        return self.models_dir / MODEL_FOLDERS[direction]

    def is_model_available(self, direction: str) -> bool:
        """
        Check if the local model files exist and appear valid on disk.
        
        Args:
            direction: 'hi-en' or 'en-hi'
        """
        try:
            path = self.get_model_path(direction)
        except ValueError:
            return False

        if not path.is_dir():
            return False

        # Verify critical files
        has_weights = (path / "model.safetensors").is_file() or (path / "pytorch_model.bin").is_file()
        has_config = (path / "config.json").is_file()
        has_vocab = (path / "vocab.json").is_file() or (path / "source.spm").is_file()
        return has_weights and has_config and has_vocab

    def get_model_and_tokenizer(
        self, direction: str
    ) -> Tuple[MarianMTModel, MarianTokenizer]:
        """
        Load and return the model and tokenizer for the requested direction.
        Returns the cached instance if already loaded into memory.
        
        Args:
            direction: 'hi-en' (Hindi to English) or 'en-hi' (English to Hindi)
            
        Returns:
            Tuple of (MarianMTModel, MarianTokenizer)
            
        Raises:
            ModelNotFoundError: If local model files are missing.
            RuntimeError: If loading from disk fails.
        """
        # Return cached instance if already loaded
        if direction in self._cache:
            return (
                self._cache[direction]["model"],
                self._cache[direction]["tokenizer"],
            )

        model_path = self.get_model_path(direction)

        if not self.is_model_available(direction):
            raise ModelNotFoundError(
                f"Model files for '{direction}' not found at: {model_path}\n"
                f"Please run 'python setup_models.py' to download offline weights."
            )

        try:
            # Load tokenizer strictly from local files (offline)
            tokenizer = MarianTokenizer.from_pretrained(
                str(model_path),
                local_files_only=True
            )

            # Load model weights strictly from local files (offline)
            model = MarianMTModel.from_pretrained(
                str(model_path),
                local_files_only=True
            )

            # Move model to selected device (CPU or CUDA) and set evaluation mode
            model.to(self.device)
            model.eval()

            # Cache the loaded instances
            self._cache[direction] = {
                "model": model,
                "tokenizer": tokenizer,
            }

            return model, tokenizer

        except Exception as e:
            raise RuntimeError(
                f"Failed to load offline model for '{direction}' from {model_path}: {e}"
            ) from e

    def clear_cache(self) -> None:
        """Clear cached models from memory to free up RAM."""
        self._cache.clear()
        if torch.cuda.is_available():
            torch.cuda.empty_cache()


# Global singleton instance for application-wide sharing
_GLOBAL_MANAGER: Optional[ModelManager] = None


def get_default_model_manager() -> ModelManager:
    """Return the shared global ModelManager instance."""
    global _GLOBAL_MANAGER
    if _GLOBAL_MANAGER is None:
        _GLOBAL_MANAGER = ModelManager()
    return _GLOBAL_MANAGER

