"""Syntax reference datasets keyed by language id."""

from __future__ import annotations

from cheethos.data import cpp, java, javascript, python

REFERENCES: dict[str, dict] = {
    "python": python.REFERENCE,
    "javascript": javascript.REFERENCE,
    "java": java.REFERENCE,
    "cpp": cpp.REFERENCE,
}


def get_reference(language: str) -> dict:
    return REFERENCES[language]


def get_categories(language: str) -> list[str]:
    return list(get_reference(language)["categories"].keys())


def get_snippets(language: str, category: str) -> list[dict]:
    return get_reference(language)["categories"][category]
