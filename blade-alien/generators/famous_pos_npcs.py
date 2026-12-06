"""Famous POS NPCs — 100 Celebrities, Actors, Hosts & Musicians for every game.

Provides:
  - 100 richly detailed celebrity & musician NPCs, led by Tom Hanks, Jerry Seinfeld,
    Oprah Winfrey (Oprah), Jennifer Lopez (J-Lo), Jay-Z, and Beyoncé (Beyonce).
  - Accurate, unflinching GM dossiers (who they are, public brand vs. documented
    behind-the-scenes behavior/controversies, vocal cadence & mannerisms, and
    concrete instructions for running them in any tabletop RPG setting).
  - Story prompt injection via ``apply_famous_pos_npcs_to_story`` (called from
    ``finalize_story`` across all 34 Story routes) and Characters-page sheet
    generation via ``generate_character_pack``.
"""

from __future__ import annotations

import json
import random
from pathlib import Path
from typing import Any, Callable, Optional

DATA_PATH = Path(__file__).with_name("famous_pos_npcs.json")
POS_NPC_SLOTS = 3
POS_NPC_FIELD_KEYS: tuple[str, ...] = tuple(f"pos_npc_{i}" for i in range(1, POS_NPC_SLOTS + 1))

_CACHE: dict[str, Any] | None = None


def _load() -> dict[str, Any]:
    global _CACHE
    if _CACHE is None:
        raw = json.loads(DATA_PATH.read_text(encoding="utf-8"))
        entries: list[dict[str, Any]] = raw.get("entries", [])
        by_id: dict[str, dict[str, Any]] = {}
        by_alias: dict[str, dict[str, Any]] = {}
        groups_order: list[str] = []
        for e in entries:
            eid = str(e["id"]).strip()
            by_id[eid] = e
            by_alias[eid.lower()] = e
            by_alias[f"pos:{eid}".lower()] = e
            by_alias[str(e["name"]).strip().lower()] = e
            by_alias[str(e["label"]).strip().lower()] = e
            for al in e.get("aliases") or []:
                by_alias[str(al).strip().lower()] = e
            grp = str(e.get("group") or "Celebrities & Musicians")
            if grp not in groups_order:
                groups_order.append(grp)
        _CACHE = {
            "entries": entries,
            "by_id": by_id,
            "by_alias": by_alias,
            "groups": groups_order,
        }
    return _CACHE


def all_entries() -> list[dict[str, Any]]:
    return list(_load()["entries"])


def lookup(raw: str | None) -> dict[str, Any] | None:
    val = str(raw or "").strip()
    if not val or val in ("__NONE__", "__RANDOM__", "None", "none", "Random", "random"):
        return None
    cache = _load()
    low = val.lower()
    return cache["by_id"].get(val) or cache["by_alias"].get(low)


def public_lists() -> dict[str, Any]:
    cache = _load()
    entries = cache["entries"]
    grouped: list[dict[str, Any]] = []
    for grp in cache["groups"]:
        opts = [
            {
                "id": e["id"],
                "value": f"pos:{e['id']}",
                "name": e["name"],
                "label": e["label"],
                "category": e.get("category", ""),
            }
            for e in entries
            if e.get("group") == grp
        ]
        if opts:
            grouped.append({"label": grp, "options": opts})
    return {
        "count": len(entries),
        "slot_keys": list(POS_NPC_FIELD_KEYS),
        "groups": grouped,
        "options": [
            {
                "id": e["id"],
                "value": f"pos:{e['id']}",
                "name": e["name"],
                "label": e["label"],
                "group": e.get("group", ""),
            }
            for e in entries
        ],
    }


def format_gm_dossier(entry: dict[str, Any], *, game_name: str = "this game") -> str:
    """Format a complete, accurate GM playbook block for Gemini."""
    name_up = str(entry["name"]).upper()
    lines = [
        f"{name_up} — FAMOUS POS NPC DOSSIER (RUN UNFLINCHINGLY; DO NOT WHITEWASH OR FAWN):",
        f"Category / Billing: {entry.get('category', 'Celebrity / Musician')}",
        f"Who They Are (Public Brand vs. Reality): {entry['who_they_are']}",
        f"Why They Are on the Famous POS Roster (Documented Reputation & Persona): {entry['pos_reputation']}",
        f"Voice, Cadence & Physical Tells: {entry['voice_and_mannerisms']}",
        f"Entourage, Leverage & Weaknesses: {entry['entourage_and_leverage']}",
        (
            f"How to Run {entry['name']} in {game_name}: {entry['how_to_run']} "
            f"(Adapt their trappings to {game_name}'s setting and rules if needed — or drop them in "
            "literally — while keeping their exact name, ego, hypocrisy, speech cadence, and "
            "self-serving behavior 100% recognizable.)"
        ),
    ]
    return "\n".join(lines)


def generate_character_pack(game_name: str = "", *, raw: str | None = None) -> dict[str, Any] | None:
    """Build a Characters-table NPC sheet for any of the 100 Famous POS NPCs."""
    entry = lookup(raw)
    if not entry:
        return None
    gname = (game_name or "Shared").strip()
    dossier = format_gm_dossier(entry, game_name=gname)
    sheet: dict[str, Any] = {
        "Name": entry["name"],
        "Role": entry.get("category") or "Famous POS Celebrity",
        "Public Brand": entry["who_they_are"],
        "True Nature": entry["pos_reputation"],
        "Voice & Mannerisms": entry["voice_and_mannerisms"],
        "Entourage & Leverage": entry["entourage_and_leverage"],
        "How to Run": entry["how_to_run"],
        "Notes": dossier,
    }
    return {
        "name": entry["name"],
        "game": gname,
        "char_type": "NPC",
        "career": entry.get("category") or "Celebrity / Mogul",
        "health": "pampered / guarded",
        "stress": "fragile ego (volcanic when exposed)",
        "notes": dossier,
        "sheet": sheet,
        "pos_id": entry["id"],
        "from_famous_pos": True,
    }


def resolve_pos_slots(
    raw_choices: list[str | None],
    *,
    rng: random.Random | None = None,
) -> list[dict[str, Any]]:
    """Resolve pos_npc_1..3 into unique Famous POS NPC entries."""
    r = rng or random
    entries = all_entries()
    if not entries:
        return []
    picked: list[dict[str, Any]] = []
    used_ids: set[str] = set()
    pending_random = 0

    for raw in (raw_choices or [])[:POS_NPC_SLOTS]:
        val = str(raw or "").strip()
        if not val or val in ("__NONE__", "None", "none"):
            continue
        if val in ("__RANDOM__", "Random", "random"):
            pending_random += 1
            continue
        entry = lookup(val)
        if entry and entry["id"] not in used_ids:
            used_ids.add(entry["id"])
            picked.append(entry)

    for _ in range(pending_random):
        pool = [e for e in entries if e["id"] not in used_ids]
        if not pool:
            pool = entries
        choice = r.choice(pool)
        used_ids.add(choice["id"])
        picked.append(choice)

    return picked


def apply_famous_pos_npcs_to_story(
    built: dict[str, Any],
    *,
    form_get: Optional[Callable[[str], Optional[str]]] = None,
    game: Optional[str] = None,
) -> dict[str, Any]:
    """Stamp selected / random Famous POS NPCs (pos_npc_1..3) into the GM prompt."""
    if not isinstance(built, dict) or form_get is None:
        return built
    choices = [
        form_get(k) if callable(form_get) else form_get.get(k)
        for k in POS_NPC_FIELD_KEYS
    ]
    entries = all_entries()
    if not entries:
        return built
    r = random
    slot_map: dict[str, dict[str, Any]] = {}
    used_ids: set[str] = set()
    pending_slots: list[str] = []
    for k, raw in zip(POS_NPC_FIELD_KEYS, choices):
        val = str(raw or "").strip()
        if not val or val in ("__NONE__", "None", "none"):
            continue
        if val in ("__RANDOM__", "Random", "random"):
            pending_slots.append(k)
            continue
        entry = lookup(val)
        if entry and entry["id"] not in used_ids:
            used_ids.add(entry["id"])
            slot_map[k] = entry
    for k in pending_slots:
        pool = [e for e in entries if e["id"] not in used_ids] or entries
        choice = r.choice(pool)
        used_ids.add(choice["id"])
        slot_map[k] = choice

    resolved = [slot_map[k] for k in POS_NPC_FIELD_KEYS if k in slot_map]
    if not resolved:
        return built

    built["famous_pos_npcs"] = [
        {"id": e["id"], "name": e["name"], "label": e["label"], "category": e.get("category", "")}
        for e in resolved
    ]
    rolls = built.setdefault("rolls", {})
    if isinstance(rolls, dict):
        for k in POS_NPC_FIELD_KEYS:
            if k in slot_map:
                e = slot_map[k]
                rolls[k] = {
                    "n": f"pos:{e['id']}",
                    "id": e["id"],
                    "text": e["label"],
                    "v": e["label"],
                }

    gname = (game or built.get("game") or "this game").strip()
    lines: list[str] = [
        "=== FAMOUS POS NPCs (CELEBRITIES & MUSICIANS SELECTED FOR THIS STORY) ===",
        (
            f"GM DIRECTIVE — ACCURATE CELEBRITY SATIRE & PORTRAYAL IN {gname.upper()}: "
            "Each Famous POS NPC below was explicitly chosen by the player to appear in this "
            "story. Portray them with sharp, unmistakable accuracy: use their real vocal cadence, "
            "public PR mask, behind-closed-doors entitlement, documented hypocrisy, handlers/NDAs, "
            f"and ego triggers. Adjudicate all checks, social leverage, and combat strictly with {gname}'s "
            "own rules. NEVER whitewash them into heroic saviors or generic bland NPCs — let the "
            "contrast between their polished celebrity brand and their rotten, self-serving behavior "
            "drive dramatic and darkly comic friction with the PCs."
        ),
        "",
    ]
    for idx, entry in enumerate(resolved, start=1):
        lines.append("=" * 72)
        lines.append(f"FAMOUS POS NPC {idx}: {entry['label']}")
        lines.append("=" * 72)
        lines.append(format_gm_dossier(entry, game_name=gname))
        lines.append("")

    block = "\n".join(lines).rstrip()
    marker = "=== FAMOUS POS NPCs (CELEBRITIES & MUSICIANS SELECTED FOR THIS STORY) ==="

    def _stamp(txt: str) -> str:
        if marker in txt:
            return txt
        voice = "=== TABLE VOICE (EVERY GAME) ==="
        sel_mark = "=== STORY SELECTIONS (LOCKED FORM CHOICES) ==="
        if sel_mark in txt:
            return txt.replace(sel_mark, block + "\n\n" + sel_mark, 1)
        if voice in txt:
            return txt.replace(voice, block + "\n\n" + voice, 1)
        return txt.rstrip() + "\n\n" + block + "\n"

    stamped_any = False
    for key in ("text", "gm_prompt", "prompt", "body"):
        val = built.get(key)
        if isinstance(val, str) and val.strip():
            built[key] = _stamp(val)
            stamped_any = True
    if not stamped_any:
        built["text"] = block + "\n"
    return built
