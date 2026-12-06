"""Shared Latin American Folklore Creatures & Beasts for every Story Generator.

Loads the 76 Origins / Mythic Americas folklore beings (grouped by region in
``generators/mork_borg_la_data/index.md``) and the 23 Latin American natural
beasts (``beasts.md``), strips system-specific Mörk Borg stat lines, and stamps
pure folklore lore + table hooks framed strictly for the active game's own
rules system inside ``finalize_story()``.
"""
from __future__ import annotations

import random
import re
from pathlib import Path
from typing import Any, Callable, Dict, List, Optional, Sequence

from generators import mork_borg_la_beasts, mork_borg_la_beings

CREATURE_SLOTS = 4
BEAST_SLOTS = 4

CREATURE_FIELD_KEYS = ("la_creature_1", "la_creature_2", "la_creature_3", "la_creature_4")
BEAST_FIELD_KEYS = ("la_beast_1", "la_beast_2", "la_beast_3", "la_beast_4")

_BEINGS_DIR = Path(__file__).resolve().parent / "mork_borg_la_data" / "beings"
_MB_SPLIT_RE = re.compile(r"\n---\s*\n+##\s*M[öo]rk\s+Borg\b|\n##\s*M[öo]rk\s+Borg\b", re.IGNORECASE)
_MB_STAT_LINE_RE = re.compile(
    r"^\*\*HP\*\*\s+\d+.*\*\*Morale\*\*|^Roll morale when\b|Omens may be rolled as in the base game",
    re.IGNORECASE,
)


def strip_mork_borg_section(md_text: str) -> str:
    """Return system-neutral folklore lore with Mörk Borg stat blocks removed."""
    parts = _MB_SPLIT_RE.split(md_text or "", maxsplit=1)
    cleaned_lines = [
        ln for ln in parts[0].splitlines() if not _MB_STAT_LINE_RE.search(ln.strip())
    ]
    return "\n".join(cleaned_lines).strip()


def _build_creatures() -> List[Dict[str, str]]:
    out: List[Dict[str, str]] = []
    for b in mork_borg_la_beings.BEINGS:
        eid = b["id"]
        md_path = _BEINGS_DIR / f"{eid}.md"
        raw_md = md_path.read_text(encoding="utf-8") if md_path.is_file() else b.get("gm_info", "")
        folklore_body = strip_mork_borg_section(raw_md)
        out.append(
            {
                "id": eid,
                "label": b["label"],
                "name": b["label"],
                "group": b["group"],
                "folklore": folklore_body,
            }
        )
    return out


def _build_beasts() -> List[Dict[str, str]]:
    out: List[Dict[str, str]] = []
    for b in mork_borg_la_beasts.BEASTS:
        raw_gm = b.get("gm_info") or ""
        # Strip Mörk Borg stat block tail ("### Stat block" onward)
        lore_only = re.split(r"\n###\s*Stat\s+block\b", raw_gm, maxsplit=1, flags=re.IGNORECASE)[0].strip()
        out.append(
            {
                "id": b["id"],
                "label": b["label"],
                "name": b["label"],
                "folklore": lore_only,
            }
        )
    return out


CREATURES: List[Dict[str, str]] = _build_creatures()
CREATURES_BY_ID: Dict[str, Dict[str, str]] = {c["id"]: c for c in CREATURES}

BEASTS: List[Dict[str, str]] = _build_beasts()
BEASTS_BY_ID: Dict[str, Dict[str, str]] = {b["id"]: b for b in BEASTS}


def public_lists() -> Dict[str, Any]:
    return {
        "creatures": [
            {"id": c["id"], "name": c["label"], "label": c["label"], "group": c["group"]}
            for c in CREATURES
        ],
        "creature_index_groups": [
            {"label": g} for g, _ in mork_borg_la_beings.INDEX_GROUPS
        ],
        "creature_slots": CREATURE_SLOTS,
        "beasts": [
            {"id": b["id"], "name": b["label"], "label": b["label"]}
            for b in BEASTS
        ],
        "beast_slots": BEAST_SLOTS,
    }


def _resolve_slots(
    choices: Sequence[Optional[str]],
    pool_list: List[Dict[str, str]],
    by_id: Dict[str, Dict[str, str]],
    max_slots: int,
) -> List[Dict[str, str]]:
    used: set[str] = set()
    resolved: List[Dict[str, str]] = []
    for raw in list(choices or [])[:max_slots]:
        val = (raw or "").strip()
        if not val or val.lower() in ("__none__", "none"):
            continue
        if val.upper() == "__RANDOM__" or val.lower() == "random":
            avail = [x for x in pool_list if x["id"] not in used] or list(pool_list)
            if avail:
                pick = random.choice(avail)
                used.add(pick["id"])
                resolved.append(pick)
            continue
        hit = by_id.get(val) or by_id.get(val.replace("_", "-")) or by_id.get(val.replace("-", "_"))
        if hit and hit["id"] not in used:
            used.add(hit["id"])
            resolved.append(hit)
    return resolved


def apply_to_story(
    built: Dict[str, Any],
    *,
    form_get: Optional[Callable[[str], Optional[str]]] = None,
    game: Optional[str] = None,
) -> Dict[str, Any]:
    """Inject selected/random shared Latin American Folklore Creatures & Beasts."""
    if not isinstance(built, dict) or form_get is None:
        return built
    creature_choices = [form_get(k) for k in CREATURE_FIELD_KEYS]
    beast_choices = [form_get(k) for k in BEAST_FIELD_KEYS]
    creatures = _resolve_slots(creature_choices, CREATURES, CREATURES_BY_ID, CREATURE_SLOTS)
    beasts = _resolve_slots(beast_choices, BEASTS, BEASTS_BY_ID, BEAST_SLOTS)
    if creatures:
        built["la_folklore_creatures"] = [
            {"id": c["id"], "name": c["label"], "group": c["group"]} for c in creatures
        ]
    if beasts:
        built["la_folklore_beasts"] = [
            {"id": b["id"], "name": b["label"]} for b in beasts
        ]
    if not creatures and not beasts:
        return built

    gname = (game or built.get("game") or "this game").strip()
    lines: List[str] = []
    if creatures:
        lines.extend(
            [
                "=== LATIN AMERICAN FOLKLORE CREATURES (SELECTED / ROLLED FOR THIS STORY) ===",
                f"Rules framing: Run every creature below strictly using {gname}'s own core mechanics, dice, and resolution rules (never import mechanics or terms from another RPG). Honor each being's folk origin, signs, abilities, weakness, and how people in the stories lay it to rest.",
                "",
            ]
        )
        for idx, c in enumerate(creatures, start=1):
            lines.append("=" * 72)
            lines.append(f"LATIN AMERICAN FOLKLORE CREATURE {idx}: {c['label']} ({c['group']})")
            lines.append("=" * 72)
            lines.append(c["folklore"])
            lines.append("")
    if beasts:
        lines.extend(
            [
                "=== LATIN AMERICAN BEASTS (NATURAL WILDLIFE SELECTED / ROLLED FOR THIS STORY) ===",
                f"Rules framing: Natural animals (not spirits unless the story says someone is using them). Adjudicate strictly with {gname}'s own creature/animal rules.",
                "",
            ]
        )
        for idx, b in enumerate(beasts, start=1):
            lines.append("-" * 64)
            lines.append(f"LATIN AMERICAN BEAST {idx}: {b['label']}")
            lines.append("-" * 64)
            lines.append(b["folklore"])
            lines.append("")

    block = "\n".join(lines).rstrip()
    marker = "=== LATIN AMERICAN FOLKLORE CREATURES"
    marker_b = "=== LATIN AMERICAN BEASTS (NATURAL WILDLIFE"

    def _stamp(txt: str) -> str:
        if marker in txt or marker_b in txt:
            return txt
        voice = "=== TABLE VOICE (EVERY GAME) ==="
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
