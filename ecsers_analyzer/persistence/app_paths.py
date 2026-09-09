from __future__ import annotations

import os
import sys
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parents[2]

APP_NAME = "EC-SERS Analyzer"


def _env_path(name: str, default: Path) -> Path:
    value = os.environ.get(name)

    if value:
        return Path(value).expanduser().resolve()

    return default


def _default_data_dir() -> Path:
    """
    Return the default writable data directory.

    When running from source:
        <project>/data/

    When running as a packaged Windows executable:
        %LOCALAPPDATA%/EC-SERS Analyzer/
    """

    if getattr(sys, "frozen", False):
        local_appdata = os.environ.get("LOCALAPPDATA")

        if local_appdata:
            return Path(local_appdata) / APP_NAME

        # Fallback in the unlikely case LOCALAPPDATA is unavailable.
        return Path.home() / "AppData" / "Local" / APP_NAME

    return PROJECT_ROOT / "data"


DATA_DIR = _env_path(
    "ECSERS_DATA_DIR",
    _default_data_dir(),
)

DEFAULT_HISTORY_PATH = _env_path(
    "ECSERS_HISTORY_PATH",
    DATA_DIR / "user_history" / "processing_runs.jsonl",
)

DEFAULT_LIBRARY_DIR = _env_path(
    "ECSERS_LIBRARY_DIR",
    DATA_DIR / "spectral_library",
)