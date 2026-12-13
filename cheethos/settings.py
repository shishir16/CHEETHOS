"""Persist and load user settings."""

from __future__ import annotations

import json
from pathlib import Path

DEFAULT_LANGUAGE = "python"
SUPPORTED_LANGUAGES = {
    "python": "Python",
    "javascript": "JavaScript / Node",
    "java": "Java",
    "cpp": "C / C++",
}

CONFIG_DIR = Path.home() / ".config" / "cheethos"
CONFIG_FILE = CONFIG_DIR / "settings.json"


def load_settings() -> dict:
    if not CONFIG_FILE.exists():
        return {"language": DEFAULT_LANGUAGE}
    try:
        data = json.loads(CONFIG_FILE.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return {"language": DEFAULT_LANGUAGE}
    language = data.get("language", DEFAULT_LANGUAGE)
    if language not in SUPPORTED_LANGUAGES:
        language = DEFAULT_LANGUAGE
    return {"language": language}


def save_settings(settings: dict) -> None:
    CONFIG_DIR.mkdir(parents=True, exist_ok=True)
    CONFIG_FILE.write_text(
        json.dumps(settings, indent=2) + "\n",
        encoding="utf-8",
    )
