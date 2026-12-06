"""Shared Player Character slots (×5) for every Story Generator.

Form fields: character_id_1 .. character_id_5 (legacy character_id = slot 1).
Also accepts CoC investigator_id / DG agent_id as slot-1 fallbacks.
Sheets are stamped as separately addressed PLAYER CHARACTER blocks so Gemini
speaks to each player by name.
"""

from __future__ import annotations

import re
from typing import Any, Callable, Sequence

from generators.roster_prompt import (
    as_sheet,
    blade_runner_roster_block,
    call_of_cthulhu_roster_block,
    cy_borg_roster_block,
    delta_green_roster_block,
    dragonbane_roster_block,
    format_skills_inline,
    miami86_roster_block,
    pirate_borg_roster_block,
    sheet_get,
    walking_dead_roster_block,
)

PC_SLOT_COUNT = 5
PC_FIELD_KEYS = tuple(f"character_id_{i}" for i in range(1, PC_SLOT_COUNT + 1))
PC_MARKER = "=== PLAYER CHARACTERS (FROM CHARACTERS — ADDRESS EACH SEPARATELY) ==="
PC_SPEAK_NOTE = (
    "Speak to each named player character separately (by name). "
    "Do not lump the party into one voice. Do not speak or decide for any of them. "
    "Do not over-narrate — describe what is immediately perceptible, then let the "
    "players make decisions."
)

# Singular / legacy PC headers that generators stamp for one roster pick.
_LEGACY_PC_MARKERS = (
    "=== PLAYER CHARACTERS (FROM CHARACTERS — ADDRESS EACH SEPARATELY) ===",
    "=== PLAYER CHARACTER (FROM CHARACTERS) ===",
    "=== PLAYER CHARACTER ===",
    "PLAYER CHARACTER (from the Characters page — use this sheet; do not invent a different class, HP, or Omens):",
    "PLAYER CHARACTER: none selected from the Characters page. Use the Mörk Borg sheet at the table. Do not invent a different class, HP, or Omens.",
    "PLAYER CHARACTER DOSSIER:",
    "PLAYER CHARACTER INVOLVED:",
    "MAIN PLAYER CHARACTERS (made / roster PCs and/or official scenario pregens):",
)

SheetBuilder = Callable[..., str]


def character_ids_from_form(form_get: Any, *, slots: int = PC_SLOT_COUNT) -> list[str]:
    """Collect up to `slots` character ids from a form mapping / get callable."""

    def _get(key: str) -> str:
        if callable(form_get):
            raw = form_get(key)
        else:
            raw = form_get.get(key) if hasattr(form_get, "get") else None
        return (raw or "").strip()

    out: list[str] = []
    seen: set[str] = set()
    for i in range(1, int(slots) + 1):
        cid = _get(f"character_id_{i}")
        if i == 1 and not cid:
            # Legacy single selects + CoC / DG aliases.
            for alt in ("character_id", "investigator_id", "agent_id"):
                cid = _get(alt)
                if cid:
                    break
        if not cid or cid in ("", "__NONE__", "__RANDOM__"):
            continue
        if cid in seen:
            continue
        seen.add(cid)
        out.append(cid)
    # Marvel-style multi checkbox fallback
    if not out and hasattr(form_get, "getlist"):
        for cid in form_get.getlist("player_ids") or []:
            cid = (cid or "").strip()
            if not cid or cid in seen or cid in ("__NONE__", "__RANDOM__"):
                continue
            seen.add(cid)
            out.append(cid)
            if len(out) >= slots:
                break
    return out


def format_pc_slot_block(slot: int, name: str, sheet_text: str) -> str:
    label = (name or f"Player {slot}").strip() or f"Player {slot}"
    body = (sheet_text or "").strip()
    lines = [
        f"=== PLAYER CHARACTER {slot}: {label} ===",
        f"Address this player as {label}. Speak to them separately from the other PCs. "
        f"Do not dictate {label}'s dialogue, thoughts, feelings, or actions. "
        f"Do not over-narrate for {label} — let them decide.",
    ]
    if body:
        lines.append(body)
    else:
        lines.append(f"Use {label}'s sheet at the table. Do not invent a different character.")
    return "\n".join(lines)


def format_pcs_prompt_block(
    slots: Sequence[tuple[str, str]],
) -> str:
    """slots = [(name, sheet_text), ...] in order."""
    if not slots:
        return ""
    parts = [PC_MARKER, PC_SPEAK_NOTE, ""]
    for i, (name, sheet) in enumerate(slots, start=1):
        parts.append(format_pc_slot_block(i, name, sheet))
        parts.append("")
    return "\n".join(parts).rstrip()


def _strip_legacy_pc_sections(text: str) -> str:
    """Remove prior singular / multi PC stamps so the shared block can replace them."""
    if not text:
        return text
    body = text
    # Drop prior shared multi-PC marker + following content until next major === section.
    if PC_MARKER in body:
        head, _sep, tail = body.partition(PC_MARKER)
        cut = _find_section_cut(tail)
        body = head.rstrip() + ("\n\n" + tail[cut:].lstrip("\n") if cut is not None else "")
    # Drop common singular headers through the next blank-line + === or TABLE VOICE.
    patterns = [
        r"(?ms)^=== PLAYER CHARACTER \(FROM CHARACTERS\) ===\n.*?(?=\n=== |\n\n=== |\Z)",
        r"(?ms)^=== PLAYER CHARACTER ===\n.*?(?=\n=== |\n\n=== |\Z)",
        r"(?ms)^PLAYER CHARACTER \(from the Characters page[^\n]*\n.*?(?=\n[A-Z][A-Z0-9 /&'\-]{6,}:|\n=== |\Z)",
        r"(?ms)^PLAYER CHARACTER: none selected from the Characters page\.[^\n]*\n?",
        r"(?ms)^PLAYER CHARACTER DOSSIER:\n.*?(?=\n[A-Z][A-Z0-9 /&'\-]{6,}:|\n=== |\Z)",
        r"(?ms)^PLAYER CHARACTER INVOLVED:\n.*?(?=\n[A-Z][A-Z0-9 /&'\-]{6,}:|\n=== |\Z)",
        r"(?ms)^PLAYER CHARACTER\n.*?(?=\n[A-Z][A-Z0-9 /&'\-]{6,}:|\n=== |\Z)",
        r"(?ms)^MAIN PLAYER CHARACTERS \(made / roster PCs and/or official scenario pregens\):\n.*?(?=\n=== |\n[A-Z][A-Z0-9 /&'\-]{8,}:|\Z)",
    ]
    for pat in patterns:
        body = re.sub(pat, "\n", body)
    return re.sub(r"\n{3,}", "\n\n", body).strip()


def _find_section_cut(rest: str) -> int | None:
    cut = None
    for stop in (
        "\n=== TABLE VOICE",
        "\n=== PARTY NPCS",
        "\n=== RIVALS",
        "\n=== SOCIETY",
        "\nROMANCE (optional seed",
        "\nSOCIETY / GROUP (optional seed",
        "\nPARTY NPCS (team companions",
        "\nRIVALS (antagonist competitors",
    ):
        idx = rest.find(stop)
        if idx != -1 and (cut is None or idx < cut):
            cut = idx
    return cut


def inject_pcs_block(built: dict[str, Any], block: str) -> dict[str, Any]:
    """Stamp / replace the shared PC marker in text / gm_prompt / prompt."""
    block = (block or "").strip()
    if not block:
        return built
    chunk = block + "\n"
    for key in ("text", "gm_prompt", "prompt"):
        val = built.get(key)
        if not isinstance(val, str) or not val.strip():
            continue
        cleaned = _strip_legacy_pc_sections(val)
        if PC_MARKER in cleaned:
            head, _sep, tail = cleaned.partition(PC_MARKER)
            cut = _find_section_cut(tail)
            if cut is None:
                cleaned = head.rstrip() + "\n\n" + chunk
            else:
                cleaned = head.rstrip() + "\n\n" + chunk + tail[cut:].lstrip("\n")
            built[key] = cleaned
            continue
        mark = "=== TABLE VOICE (EVERY GAME) ==="
        romance = "ROMANCE (optional seed"
        society = "SOCIETY / GROUP (optional seed"
        party = "PARTY NPCS (team companions"
        rivals = "RIVALS (antagonist competitors"
        # Prefer replacing THE CHAMPION stub, then sit before long Notebook / Trials text.
        notebook = "GEMINI NOTEBOOK RESOURCES"
        pregen_story = "PRE-GENERATED STORY — THE TWILIGHT TRIALS"
        champion_hdr = "THE CHAMPION (from the Characters page):"
        if champion_hdr in cleaned:
            # Replace the thin single-Champion stub with the full multi-PC cast.
            head, sep, tail = cleaned.partition(champion_hdr)
            # Drop the old champion body through the next major rule line.
            cut = None
            for stop in (
                "\n================================================================================",
                "\n--------------------------------------------------------------------------------\nINCITING",
                "\n--------------------------------------------------------------------------------\nPLAYER-ADDED",
                "\n**Patron",
                "\nGEMINI NOTEBOOK",
                "\nPRE-GENERATED STORY",
                "\n=== TABLE VOICE",
                "\nPARTY NPCS",
                "\nROMANCE",
                "\nSOCIETY / GROUP",
            ):
                idx = tail.find(stop)
                if idx != -1 and (cut is None or idx < cut):
                    cut = idx
            if cut is None:
                built[key] = head.rstrip() + "\n\n" + chunk
            else:
                built[key] = head.rstrip() + "\n\n" + chunk + "\n" + tail[cut:].lstrip("\n")
        elif notebook in cleaned:
            built[key] = cleaned.replace(notebook, chunk + "\n" + notebook, 1)
        elif pregen_story in cleaned:
            built[key] = cleaned.replace(pregen_story, chunk + "\n" + pregen_story, 1)
        elif romance in cleaned:
            built[key] = cleaned.replace(romance, chunk + "\n" + romance, 1)
        elif society in cleaned:
            built[key] = cleaned.replace(society, chunk + "\n" + society, 1)
        elif party in cleaned:
            built[key] = cleaned.replace(party, chunk + "\n" + party, 1)
        elif rivals in cleaned:
            built[key] = cleaned.replace(rivals, chunk + "\n" + rivals, 1)
        elif mark in cleaned:
            head, sep, tail = cleaned.partition(mark)
            built[key] = head.rstrip() + "\n\n" + chunk + "\n" + sep + tail
        else:
            built[key] = cleaned.rstrip() + "\n\n" + chunk
    if not any(isinstance(built.get(k), str) and built.get(k).strip() for k in ("text", "gm_prompt", "prompt")):
        built["text"] = chunk
    return built


def _generic_pc_sheet(
    *,
    name: str,
    sheet: dict[str, Any],
    notes: str | None = None,
    health: Any = None,
    stress: Any = None,
    career: str | None = None,
    char_type: str | None = None,
) -> str:
    attrs = []
    for key in (
        "Strength",
        "Agility",
        "Presence",
        "Toughness",
        "Spirit",
        "Wits",
        "Empathy",
        "Intelligence",
        "Charisma",
        "Will",
        "Vitality",
        "Perception",
        "Stealth",
        "Speed",
        "Intellect",
        "Combat",
        "Knowledge",
    ):
        val = sheet_get(sheet, key, f"attr_{key}", default="")
        if val and val != "—":
            attrs.append(f"{key} {val}")
    lines = [
        f"OFFICIAL STAT BLOCK — {name.upper()} (ALWAYS USE THESE; DO NOT INVENT REPLACEMENTS)",
        f"- Active player character: {name} ({char_type or 'PC'} | {career or sheet_get(sheet, 'Class', 'class', 'Career', 'career', default='PC')})",
    ]
    if attrs:
        lines.append(f"  * Attributes: {' | '.join(attrs)}")
    lines.append(
        f"  * Condition: HP/Health {health or sheet_get(sheet, 'HP', 'health', 'Hearts', default='—')} | "
        f"Stress/Other {stress or sheet_get(sheet, 'stress', 'Stress', 'Stamina', 'Devils_Luck', default='—')}"
    )
    weapons = sheet_get(sheet, "weapons", "Weapons", "Weapon", "Inventory", default="")
    if weapons and weapons != "—":
        lines.append(f"  * Weapons / kit: {str(weapons).replace(chr(10), '; ')[:900]}")
    powers = sheet_get(
        sheet, "Powers", "Abilities", "abilities", "class_abilities", "Adaptation_Abilities", default=""
    )
    if powers and powers != "—":
        lines.append(f"  * Powers / abilities: {str(powers).replace(chr(10), '; ')[:900]}")
    skills = format_skills_inline(sheet)
    if skills:
        lines.append(f"  * Skills: {skills}")
    note = (notes or "").strip()
    if note:
        clipped = note if len(note) <= 1800 else note[:1800].rstrip() + "…"
        lines.append(f"  * Notes: {clipped.replace(chr(10), ' / ')}")
    lines.append(
        "  Use this player character sheet exactly. Speak to this player by name. "
        "Do not invent a different character."
    )
    return "\n".join(lines)


def _twilight_sword_pc_sheet(
    *,
    name: str,
    sheet: dict[str, Any],
    notes: str | None = None,
    health: Any = None,
    stress: Any = None,
    career: str | None = None,
    char_type: str | None = None,
) -> str:
    """Full Twilight Sword Champion dump (Kin / Way / Hearts / Hope / feats)."""
    from generators.twilight_sword_story import format_roster_champion_sheet

    class _Row(dict):
        def __getitem__(self, key):  # type: ignore[override]
            return dict.get(self, key)

    row = _Row(
        {
            "name": name,
            "sheet": sheet,
            "notes": notes or "",
            "health": health,
            "stress": stress,
            "career": career or "Champion",
            "char_type": char_type or "PC",
        }
    )
    return format_roster_champion_sheet(row)


def _roster_builder_for_game(game_key: str | None) -> SheetBuilder:
    key = (game_key or "").strip().lower().replace(" ", "_").replace("-", "_")
    mapping = {
        "pirate_borg": pirate_borg_roster_block,
        "call_of_cthulhu": call_of_cthulhu_roster_block,
        "delta_green": delta_green_roster_block,
        "cy_borg": cy_borg_roster_block,
        "walking_dead": walking_dead_roster_block,
        "the_walking_dead": walking_dead_roster_block,
        "blade_runner": blade_runner_roster_block,
        "miami86": miami86_roster_block,
        "miami_86": miami86_roster_block,
        "dragonbane": dragonbane_roster_block,
        "twilight_sword": _twilight_sword_pc_sheet,
    }
    return mapping.get(key, _generic_pc_sheet)


def load_pc_slots_for_game(
    conn: Any,
    character_ids: Sequence[str],
    game_needle: str,
    builder: SheetBuilder,
    access_row: Callable[[Any, int], Any],
    as_sheet_fn: Callable[[Any], dict] | None = None,
) -> list[tuple[str, str]]:
    """Resolve ids → (name, sheet_block) for the same game only."""
    from generators.story_npcs import row_matches_story_game

    sheet_fn = as_sheet_fn or as_sheet
    out: list[tuple[str, str]] = []
    for raw in character_ids or []:
        cid = (raw or "").strip()
        if not cid or cid in ("", "__NONE__", "__RANDOM__"):
            continue
        try:
            cid_i = int(cid)
        except (TypeError, ValueError):
            continue
        row = access_row(conn, cid_i)
        if not row:
            continue
        row_game = row["game"] if hasattr(row, "keys") else getattr(row, "game", None)
        if game_needle and not row_matches_story_game(row_game, game_needle):
            # Soft fallback: substring match
            rg = (row_game or "").lower()
            needle = (game_needle or "").lower()
            if needle and needle not in rg and needle.replace(" ", "") not in rg.replace(" ", ""):
                continue
        name = (row["name"] if hasattr(row, "keys") else getattr(row, "name", None)) or f"PC {len(out) + 1}"
        sheet = sheet_fn(row["sheet"] if hasattr(row, "keys") else getattr(row, "sheet", {}))
        notes = (row["notes"] if hasattr(row, "keys") else getattr(row, "notes", None)) or ""
        health = row["health"] if hasattr(row, "keys") else getattr(row, "health", None)
        stress = row["stress"] if hasattr(row, "keys") else getattr(row, "stress", None)
        career = row["career"] if hasattr(row, "keys") else getattr(row, "career", None)
        char_type = row["char_type"] if hasattr(row, "keys") else getattr(row, "char_type", None)
        try:
            block = builder(
                name=name,
                sheet=sheet,
                notes=notes,
                health=health,
                stress=stress,
                career=career,
                char_type=char_type,
            )
        except TypeError:
            block = _generic_pc_sheet(
                name=name,
                sheet=sheet,
                notes=notes,
                health=health,
                stress=stress,
                career=career,
                char_type=char_type,
            )
        out.append((name, block or ""))
    return out


def apply_story_pcs_to_story(
    built: dict[str, Any],
    *,
    form_get: Any = None,
    game: str | None = None,
    conn: Any = None,
    access_row: Callable[[Any, int], Any] | None = None,
) -> dict[str, Any]:
    """Load up to five Made Characters from the form and stamp them into the GM prompt."""
    if form_get is None or conn is None or access_row is None:
        return built
    # Kult (and similar) already stamps MAIN PLAYER CHARACTERS with scenario pregens.
    for key in ("text", "gm_prompt", "prompt"):
        val = built.get(key)
        if isinstance(val, str) and "MAIN PLAYER CHARACTERS" in val:
            return built
    ids = character_ids_from_form(form_get)
    if not ids:
        return built

    from generators.story_npcs import resolve_game_key

    game_name = game or built.get("game")
    game_key = resolve_game_key(game_name, form_get) or ""
    builder = _roster_builder_for_game(game_key)
    slots = load_pc_slots_for_game(
        conn,
        ids,
        game_name or game_key,
        builder,
        access_row,
    )
    if not slots:
        return built
    block = format_pcs_prompt_block(slots)
    inject_pcs_block(built, block)
    built["story_pcs"] = [
        {"name": n, "slot": i, "id": ids[i - 1] if i - 1 < len(ids) else None}
        for i, (n, _s) in enumerate(slots, start=1)
    ]
    return built
