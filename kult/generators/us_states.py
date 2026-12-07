"""US states (+ D.C.) for Stories setting dropdowns.

Used by Call of Cthulhu and Delta Green Stories for State 1/2/3 setting slots.
"""

from __future__ import annotations

import random
from typing import Any

RANDOM = "__RANDOM__"
NONE = "__NONE__"

US_STATES: tuple[str, ...] = (
    "Alabama",
    "Alaska",
    "Arizona",
    "Arkansas",
    "California",
    "Colorado",
    "Connecticut",
    "Delaware",
    "Florida",
    "Georgia",
    "Hawaii",
    "Idaho",
    "Illinois",
    "Indiana",
    "Iowa",
    "Kansas",
    "Kentucky",
    "Louisiana",
    "Maine",
    "Maryland",
    "Massachusetts",
    "Michigan",
    "Minnesota",
    "Mississippi",
    "Missouri",
    "Montana",
    "Nebraska",
    "Nevada",
    "New Hampshire",
    "New Jersey",
    "New Mexico",
    "New York",
    "North Carolina",
    "North Dakota",
    "Ohio",
    "Oklahoma",
    "Oregon",
    "Pennsylvania",
    "Rhode Island",
    "South Carolina",
    "South Dakota",
    "Tennessee",
    "Texas",
    "Utah",
    "Vermont",
    "Virginia",
    "Washington",
    "West Virginia",
    "Wisconsin",
    "Wyoming",
    "Washington, D.C.",
)

_STATE_SET = frozenset(US_STATES)

STATE_SLOTS = 3


def public_lists() -> dict[str, Any]:
    return {
        "states": list(US_STATES),
        "random": RANDOM,
        "none": NONE,
        "slots": STATE_SLOTS,
    }


def resolve_state(choice: str | None, *, default: str = NONE) -> str:
    raw = (choice if choice is not None else default) or default
    raw = str(raw).strip()
    if raw in ("", NONE):
        return ""
    if raw == RANDOM:
        return random.choice(US_STATES)
    if raw in _STATE_SET:
        return raw
    return random.choice(US_STATES)


def resolve_state_slots(choices: list[str | None] | None = None) -> list[str]:
    raw = list(choices or [])[:STATE_SLOTS]
    while len(raw) < STATE_SLOTS:
        raw.append(NONE)
    out: list[str] = []
    used: set[str] = set()
    for choice in raw:
        val = resolve_state(choice, default=NONE)
        if not val:
            continue
        if val in used and choice == RANDOM:
            # re-roll once for variety
            candidates = [s for s in US_STATES if s not in used]
            val = random.choice(candidates) if candidates else val
        if val and val not in used:
            used.add(val)
            out.append(val)
        elif val:
            out.append(val)
    return out
