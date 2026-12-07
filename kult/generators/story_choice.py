"""Shared Random / None / exact-pick resolution for Stories dropdowns.

None omits (returns None or a display placeholder). Random rolls. Exact locks.
"""

from __future__ import annotations

import random
from typing import Any, Optional, Sequence

NONE_TOKENS = frozenset({"__NONE__", "None", "none"})
RANDOM_TOKENS = frozenset({"", "__RANDOM__", "random", "Random"})
NONE_DISPLAY = "(none)"


def is_none(val: Any) -> bool:
    if val is None:
        return True
    return str(val).strip() in NONE_TOKENS


def is_random(val: Any) -> bool:
    if val is None:
        return True
    return str(val).strip() in RANDOM_TOKENS


def resolve_str(
    options: Sequence[str],
    val: Any,
    *,
    allow_none: bool = True,
    none_display: Optional[str] = None,
) -> Optional[str]:
    """Resolve a flat string catalog.

    When allow_none and the form posts __NONE__, returns None (omit) unless
    none_display is set — then returns that placeholder string for f-string use.
    """
    raw = "" if val is None else str(val).strip()
    if raw in NONE_TOKENS:
        if not allow_none:
            return random.choice(list(options)) if options else None
        return none_display
    if not raw or raw in RANDOM_TOKENS:
        return random.choice(list(options)) if options else None
    if raw in options:
        return raw
    for row in options:
        if row.lower() == raw.lower():
            return row
    return raw


def resolve_index_pick(
    table: Sequence[str],
    chosen: Any,
    *,
    allow_none: bool = True,
) -> tuple[int, str]:
    """1-based index pick used by Miami 86 / Pirate Borg mission tables."""
    if is_none(chosen):
        if allow_none:
            return 0, NONE_DISPLAY
        idx = random.randint(0, len(table) - 1)
        return idx + 1, table[idx]
    if chosen not in (None, "") and not is_random(chosen):
        try:
            idx = int(chosen) - 1
            if 0 <= idx < len(table):
                return idx + 1, table[idx]
        except (TypeError, ValueError):
            text = str(chosen).strip()
            for i, row in enumerate(table):
                if row == text or row.lower() == text.lower():
                    return i + 1, row
    idx = random.randint(0, len(table) - 1)
    return idx + 1, table[idx]
