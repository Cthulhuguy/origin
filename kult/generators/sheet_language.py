"""Character sheet language (English / Spanish) for generate + print.

Stored on sheet JSON as sheet_language so the Character Sheet page and
Print to PDF show the same language.
"""

from __future__ import annotations

import json
from typing import Any, Mapping, MutableMapping

_ALIASES = {
    "en": "en",
    "english": "en",
    "eng": "en",
    "ingles": "en",
    "inglés": "en",
    "es": "es",
    "spanish": "es",
    "espanol": "es",
    "español": "es",
    "spa": "es",
}


def normalize_sheet_language(raw: Any) -> str:
    val = str(raw or "").strip().lower()
    if not val or val in ("__none__", "none", "__random__", "random"):
        return "en"
    return _ALIASES.get(val, "en")


def stamp_sheet_language(
    built: MutableMapping[str, Any] | None,
    form_get: Mapping[str, Any] | None = None,
    *,
    language: str | None = None,
) -> MutableMapping[str, Any] | None:
    """Write sheet_language onto built['sheet'] from the generate form."""
    if not isinstance(built, dict):
        return built
    if language is not None:
        code = normalize_sheet_language(language)
    else:
        raw = None
        if form_get is not None and hasattr(form_get, "get"):
            raw = form_get.get("sheet_language")
        code = normalize_sheet_language(raw)
    sheet = built.get("sheet")
    if not isinstance(sheet, dict):
        sheet = {}
        built["sheet"] = sheet
    sheet["sheet_language"] = code
    built["sheet_language"] = code
    return built


def dumps_character_sheet(
    built: MutableMapping[str, Any],
    form_get: Mapping[str, Any] | None = None,
) -> str:
    """Stamp language then JSON-encode the sheet for INSERT."""
    stamp_sheet_language(built, form_get=form_get)
    return json.dumps(built.get("sheet") or {})
