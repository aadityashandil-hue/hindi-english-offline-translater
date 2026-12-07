"""
main.py - Entry point for the AI-Based Hindi-English Offline Translator Desktop Application.

Academic Level: Final-Year Project
Author: AI-Based Hindi-English Offline Translator Team

How to Run:
    python main.py
"""

import sys
import os
from pathlib import Path
import tkinter as tk

# Ensure project root is in sys.path (supports both standard execution and PyInstaller frozen mode)
if getattr(sys, "frozen", False):
    PROJECT_ROOT = Path(sys.executable).resolve().parent
else:
    PROJECT_ROOT = Path(__file__).resolve().parent

if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

# Prevent unused torchvision from triggering C++ operator registration errors in PyInstaller frozen mode.
# This application is strictly text-based NLP (MarianMT) and does not use any computer vision features.
sys.modules["torchvision"] = None

from src.model_manager import get_default_model_manager
from src.translator import OfflineTranslator
from src.history_manager import get_default_history_manager
from src.gui import TranslatorGUI


def enable_windows_dpi_awareness():
    """
    Enable high-DPI scaling on Windows 10/11 so fonts and widgets
    appear crisp instead of blurry or pixelated.
    """
    if sys.platform.startswith("win"):
        try:
            import ctypes
            # Shcore SetProcessDpiAwareness: 1 = System DPI aware, 2 = Per-monitor DPI aware
            ctypes.windll.shcore.SetProcessDpiAwareness(1)
        except Exception:
            try:
                import ctypes
                ctypes.windll.user32.SetProcessDPIAware()
            except Exception:
                pass


def main():
    """Initialize managers, GUI root window, and start desktop application."""
    print("=" * 60)
    print("Starting AI-Based Hindi-English Offline Language Translator...")
    print("=" * 60)

    # Enable crisp Windows 11 typography
    enable_windows_dpi_awareness()

    # Initialize backend managers
    model_mgr = get_default_model_manager()
    translator = OfflineTranslator(model_manager=model_mgr)
    history_mgr = get_default_history_manager()

    device = model_mgr.get_device()
    print(f"Active Compute Device: {device}")
    print("Initializing Tkinter Desktop Interface...")

    # Create root Tkinter window
    root = tk.Tk()

    # Instantiate GUI application
    app = TranslatorGUI(
        root=root,
        translator=translator,
        history_manager=history_mgr,
    )

    print("Desktop GUI loaded successfully. Running application main loop...")
    root.mainloop()
    print("Application closed gracefully.")
    return 0


if __name__ == "__main__":
    sys.exit(main())

