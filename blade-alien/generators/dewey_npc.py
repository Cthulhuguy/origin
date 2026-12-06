"""Dewey — shared cross-game NPC (shim).

Implementation lives in generators.shared_npcs with Anton and Martin.
This module keeps older imports working.
"""

from __future__ import annotations

from typing import Any

from generators.shared_npcs import (
    APPEARANCE,
    DEWEY_NOTES,
    HELP_RULE,
    NAME,
    PERSONALITY_LINES,
    SHARED_ID,
    TOKEN,
    catalog_option,
    ensure_dewey_notes,
    generate as _shared_generate,
    is_dewey_token,
)

__all__ = [
    "APPEARANCE",
    "DEWEY_NOTES",
    "HELP_RULE",
    "NAME",
    "PERSONALITY_LINES",
    "SHARED_ID",
    "TOKEN",
    "catalog_option",
    "ensure_dewey_notes",
    "generate",
    "is_dewey_token",
]


def generate(game_key: str = "") -> dict[str, Any]:
    return _shared_generate(game_key, shared_id="dewey")
