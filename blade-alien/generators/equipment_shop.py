"""Shared Equipment.pdf shop kit for Stories (all games except excluded).

Catalog sourced from Corp-Borg Equipment.pdf (bags, office supplies, cantina,
lodging & services). Selected items stamp into the Gemini briefing as locked
shop purchases / price reminders.
"""

from __future__ import annotations

import random
from typing import Any, Callable, Mapping, MutableMapping, Optional, Sequence



# Inlined from Corp-Borg Equipment.pdf so Marvel / CoC / remaining hub
# games keep the shared shop after Corp-Borg leaves this app.
EQUIPMENT = [
    {"id": "backpack", "group": "Bags", "name": "Backpack", "price": "20¤", "note": "Holds 7 standard-sized items"},
    {"id": "handbag", "group": "Bags", "name": "Handbag/Laptop bag", "price": "15¤", "note": "Holds 4 standard-sized items"},
    {"id": "fanny_pack", "group": "Bags", "name": "Fanny pack", "price": "7¤", "note": "Holds 1 standard-sized item"},
    {
        "id": "rubber_bands",
        "group": "Office supplies",
        "name": "Rubber bands, staples, pushpins",
        "price": "1¤",
        "note": "Pack of 30",
    },
    {
        "id": "pens_pack",
        "group": "Office supplies",
        "name": "Pens, pencils, markers",
        "price": "1¤",
        "note": "Pack of 10",
    },
    {"id": "cables", "group": "Office supplies", "name": "Set of cables", "price": "5¤", "note": ""},
    {
        "id": "paper_clips",
        "group": "Office supplies",
        "name": "Cheap paper clips (20 pcs)",
        "price": "1¤",
        "note": "Too thin for lockpicking (or Test Flexibility DR16 to make them work anyway)",
    },
    {
        "id": "first_aid",
        "group": "Office supplies",
        "name": "First aid kit",
        "price": "10¤",
        "note": "d4 uses, stops bleeding, heals d6 HP",
    },
    {
        "id": "tape",
        "group": "Office supplies",
        "name": "Scotch, masking, or sealing tape",
        "price": "2¤",
        "note": "Pack of two medium sized rolls",
    },
    {
        "id": "scissors_stapler",
        "group": "Office supplies",
        "name": "Scissors, stapler",
        "price": "3¤",
        "note": "Not suitable as a weapon (1 damage)",
    },
    {
        "id": "envelopes",
        "group": "Office supplies",
        "name": "Envelopes, paper, cards",
        "price": "3¤",
        "note": "Pack of 50",
    },
    {
        "id": "soda",
        "group": "Cantina & Vending machine",
        "name": "Co-Da or other soda drinks",
        "price": "2¤",
        "note": "Bad for your health (and your free will)",
    },
    {
        "id": "candy",
        "group": "Cantina & Vending machine",
        "name": "Candy, cookies and other sweets",
        "price": "2¤",
        "note": "Just don’t",
    },
    {
        "id": "kitchen_coffee",
        "group": "Cantina & Vending machine",
        "name": "Coffee from a kitchen’s coffee machine",
        "price": "Free",
        "note": "Heals 1HP/day",
    },
    {
        "id": "vending_coffee",
        "group": "Cantina & Vending machine",
        "name": "Coffee from a vending machine",
        "price": "3¤",
        "note": "Heals 2HP/day; increases DR of all tests but Knowledge by 1 on each use (resets after sleep)",
    },
    {
        "id": "diet_meal",
        "group": "Cantina & Vending machine",
        "name": "Prepackaged diet meal",
        "price": "5¤",
        "note": "Tasteless but nutritional",
    },
    {
        "id": "fresh_dinner",
        "group": "Cantina & Vending machine",
        "name": "Freshly-made dinner",
        "price": "10¤",
        "note": "",
    },
    {
        "id": "executive_meal",
        "group": "Cantina & Vending machine",
        "name": "Executive meal",
        "price": "50¤",
        "note": "Might contain blood",
    },
    {
        "id": "taxi",
        "group": "Outside the office & Services",
        "name": "Taxi/Ridesharing",
        "price": "3–10¤",
        "note": "Depends on the distance and car class",
    },
    {
        "id": "motel",
        "group": "Outside the office & Services",
        "name": "Scruffy motel",
        "price": "15¤",
        "note": "One night",
    },
    {
        "id": "hotel",
        "group": "Outside the office & Services",
        "name": "Hotel",
        "price": "50¤",
        "note": "One night",
    },
    {
        "id": "exec_suite",
        "group": "Outside the office & Services",
        "name": "Executive suite",
        "price": "500¤",
        "note": "One night",
    },
    {
        "id": "one_room",
        "group": "Outside the office & Services",
        "name": "One-room flat",
        "price": "80¤",
        "note": "Monthly rent",
    },
    {
        "id": "apartment",
        "group": "Outside the office & Services",
        "name": "Apartment",
        "price": "150¤",
        "note": "Monthly rent",
    },
    {
        "id": "high_apt",
        "group": "Outside the office & Services",
        "name": "High standard apartment",
        "price": "600¤",
        "note": "Monthly rent",
    },
]

def _find_gear(rows: list[dict[str, Any]], choice: Optional[str]) -> dict[str, Any] | None:
    raw = (choice or "").strip()
    if not raw or raw in ("__NONE__", "None", "none"):
        return None
    if raw == "__RANDOM__":
        return None  # caller rolls
    hit = next((r for r in rows if r["id"] == raw or r["name"] == raw), None)
    if hit:
        return hit
    low = raw.lower()
    return next((r for r in rows if low in r["name"].lower()), None)

def _resolve_equipment(
    forced: Optional[list[Any]],
    rng: random.Random,
) -> list[dict[str, Any]]:
    """Optional Equipment.pdf shop picks. Empty / None → omit. Random → one item."""
    raw = list(forced or [])
    if not raw:
        return []
    picked: list[dict[str, Any]] = []
    for item in raw:
        s = str(item or "").strip()
        if not s or s in ("__NONE__", "__SKIP__"):
            continue
        if s == "__RANDOM__":
            picked.append(rng.choice(EQUIPMENT))
            continue
        row = _find_gear(EQUIPMENT, s)
        if row:
            picked.append(row)
    return picked

SHOP_MARK = "=== EQUIPMENT.pdf — SHOP KIT (LOCKED) ==="
SHOP_END = "=== END EQUIPMENT.pdf SHOP KIT ==="

# Games that should NOT show / stamp the shop kit (user exclusion list).
EXCLUDED_GAMES = frozenset(
    {
        "dragonbane",
        "drakar och demoner",
        "twilight sword",
        "twilightsword",
        "twilight_sword",
        "blade runner",
        "bladerunner",
        "alien",
    }
)


def game_allows_shop(game: str | None) -> bool:
    g = (game or "").strip().lower()
    if not g:
        return True
    for needle in EXCLUDED_GAMES:
        if needle in g:
            return False
    return True


def public_lists() -> dict[str, Any]:
    groups: dict[str, list[dict[str, str]]] = {}
    order: list[str] = []
    items: list[dict[str, str]] = []
    for row in EQUIPMENT:
        grp = str(row.get("group") or "Misc")
        if grp not in groups:
            groups[grp] = []
            order.append(grp)
        label = f"{row['name']} ({row['price']})"
        note = str(row.get("note") or "").strip()
        if note:
            label = f"{label} — {note}"
        opt = {"id": row["id"], "label": label, "group": grp, "name": row["name"], "price": row["price"]}
        groups[grp].append(opt)
        items.append(opt)
    return {
        "equipment": items,
        "equipment_groups": [{"label": g, "options": groups[g]} for g in order if g in groups],
        "count": len(items),
    }


def choices_from_form(form_get: Callable[[str], Any] | Mapping[str, Any] | None,
                      getlist: Callable[[str], list] | None = None) -> list[str]:
    if form_get is None:
        return []

    def _getlist(name: str) -> list[str]:
        if getlist is not None:
            try:
                return list(getlist(name) or [])
            except Exception:
                return []
        if hasattr(form_get, "getlist"):
            try:
                return list(form_get.getlist(name) or [])  # type: ignore[union-attr]
            except Exception:
                return []
        if callable(form_get):
            one = form_get(name)
            return [one] if one is not None else []
        if hasattr(form_get, "get"):
            one = form_get.get(name)  # type: ignore[union-attr]
            return [one] if one is not None else []
        return []

    raw = _getlist("equipment_shop") or _getlist("shop_equipment") or _getlist("equipment")
    out: list[str] = []
    for v in raw:
        s = str(v or "").strip()
        if s:
            out.append(s)
    return out


def resolve_picks(choices: Sequence[str] | None) -> list[dict[str, Any]]:
    return _resolve_equipment(list(choices or []), random.Random())


def format_shop_block(rows: Sequence[dict[str, Any]]) -> str:
    if not rows:
        return ""
    lines = [
        SHOP_MARK,
        "Bags, office supplies, cantina, lodging & services from Equipment.pdf.",
        "Treat purchases below as locked table purchases / price anchors. ASK if a line is missing.",
        "",
    ]
    for i, row in enumerate(rows, start=1):
        note = str(row.get("note") or "").strip()
        line = f"  {i}. {row.get('name')} ({row.get('price')})"
        if note:
            line += f" — {note}"
        grp = row.get("group")
        if grp:
            line += f"  [{grp}]"
        lines.append(line)
    lines.append(SHOP_END)
    return "\n".join(lines)


def strip_shop_block(text: str) -> str:
    body = str(text or "")
    start = body.find(SHOP_MARK)
    if start == -1:
        return body
    end = body.find(SHOP_END, start)
    if end == -1:
        return body[:start].rstrip()
    after = body[end + len(SHOP_END) :].lstrip("\n")
    before = body[:start].rstrip()
    if before and after:
        return before + "\n\n" + after
    return before or after


def apply_equipment_shop_to_story(
    built: MutableMapping[str, Any],
    form_get: Callable[[str], Any] | Mapping[str, Any] | None = None,
    *,
    getlist: Callable[[str], list] | None = None,
    game: str | None = None,
) -> MutableMapping[str, Any]:
    if not isinstance(built, dict):
        return built
    game_name = game or built.get("game")
    if not game_allows_shop(str(game_name) if game_name else None):
        return built
    picks = resolve_picks(choices_from_form(form_get, getlist=getlist))
    block = format_shop_block(picks)
    if not block:
        return built
    built["equipment_shop"] = [
        {"id": r.get("id"), "name": r.get("name"), "price": r.get("price"), "group": r.get("group")}
        for r in picks
    ]
    from generators.gm_voice import TABLE_VOICE_MARK

    for key in ("text", "gm_prompt", "prompt"):
        raw = built.get(key)
        if not isinstance(raw, str) or not raw.strip():
            continue
        base = strip_shop_block(raw)
        mark_at = base.find(TABLE_VOICE_MARK)
        if mark_at != -1:
            head = base[:mark_at].rstrip()
            tail = base[mark_at:]
            built[key] = (head + "\n\n" + block + "\n\n" + tail).strip() + "\n"
        else:
            built[key] = (base.rstrip() + "\n\n" + block).strip() + "\n"
    if isinstance(built.get("gm_prompt"), str) and built["gm_prompt"].strip():
        if not (isinstance(built.get("text"), str) and built["text"].strip()):
            built["text"] = built["gm_prompt"]
    elif isinstance(built.get("text"), str) and built["text"].strip():
        if not (isinstance(built.get("gm_prompt"), str) and built["gm_prompt"].strip()):
            built["gm_prompt"] = built["text"]
    return built
