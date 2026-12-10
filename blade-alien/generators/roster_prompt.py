"""Shared helpers: dump Characters-page sheet fields into story GM prompts."""

from __future__ import annotations

from typing import Any, Iterable, Sequence

from generators import mental_conditions


def as_sheet(raw: Any) -> dict[str, Any]:
    if isinstance(raw, dict):
        return raw
    if isinstance(raw, str) and raw.strip():
        try:
            import json

            data = json.loads(raw)
            return data if isinstance(data, dict) else {}
        except Exception:
            return {}
    return {}


def sheet_get(sheet: dict[str, Any], *keys: str, default: str = "—") -> str:
    for k in keys:
        v = sheet.get(k)
        if v is not None and str(v).strip() != "":
            return str(v).strip()
    return default


def iter_prefixed(
    sheet: dict[str, Any],
    prefix: str = "skill_",
    *,
    skip: Sequence[str] | None = None,
) -> list[tuple[str, str]]:
    """Return (Label, value) pairs for sheet keys starting with prefix."""
    skip_set = {s.lower() for s in (skip or ())}
    out: list[tuple[str, str]] = []
    for key in sorted(sheet.keys()):
        if not key.startswith(prefix):
            continue
        if key.lower() in skip_set:
            continue
        val = sheet.get(key)
        if val is None or str(val).strip() == "":
            continue
        label = key[len(prefix) :].replace("_", " ").strip()
        if not label:
            continue
        out.append((label, str(val).strip()))
    return out


def format_skills_inline(
    sheet: dict[str, Any],
    *,
    prefix: str = "skill_",
    skip: Sequence[str] | None = None,
    min_numeric: float | None = None,
    sep: str = " · ",
) -> str:
    parts: list[str] = []
    for label, val in iter_prefixed(sheet, prefix, skip=skip):
        if min_numeric is not None:
            try:
                num = float(str(val).replace("%", "").strip())
                if num < min_numeric:
                    continue
            except ValueError:
                pass
        parts.append(f"{label} {val}")
    return sep.join(parts)


def format_skills_lines(
    sheet: dict[str, Any],
    *,
    prefix: str = "skill_",
    skip: Sequence[str] | None = None,
    min_numeric: float | None = None,
    indent: str = "  * ",
) -> list[str]:
    line = format_skills_inline(
        sheet, prefix=prefix, skip=skip, min_numeric=min_numeric
    )
    if not line:
        return []
    return [f"{indent}Skills: {line}"]


def dragonbane_roster_block(
    *,
    name: str,
    sheet: dict[str, Any],
    notes: str | None = None,
    health: Any = None,
    stress: Any = None,
    career: str | None = None,
    char_type: str | None = None,
    role_line: str | None = None,
) -> str:
    """Full Misty Vale / Arkand adventurer dump for GM prompts."""
    kin = sheet_get(sheet, "kin", "Kin", "race", "species", default=char_type or "Human")
    prof = sheet_get(
        sheet, "profession", "Profession", "class", "career", default=career or "Adventurer"
    )
    attrs = (
        f"STR {sheet_get(sheet, 'STR', 'attr_STR', 'str', default='—')} | "
        f"CON {sheet_get(sheet, 'CON', 'attr_CON', 'con', default='—')} | "
        f"AGL {sheet_get(sheet, 'AGL', 'attr_AGL', 'agl', default='—')} | "
        f"INT {sheet_get(sheet, 'INT', 'attr_INT', 'int', default='—')} | "
        f"WIL {sheet_get(sheet, 'WIL', 'attr_WIL', 'wil', default='—')} | "
        f"CHA {sheet_get(sheet, 'CHA', 'attr_CHA', 'cha', default='—')}"
    )
    hp = health or sheet_get(sheet, "HP", "hp", "health", default="—")
    wp = stress or sheet_get(sheet, "WP", "wp", "willpower", "stress", default="—")
    abilities = sheet_get(sheet, "skill_Abilities", "abilities", "Abilities", default="")
    memento = sheet_get(sheet, "memento", "Memento", default="—")
    weakness = sheet_get(sheet, "weakness", "Weakness", default="—")
    gear = sheet_get(sheet, "gear", "items", "equipment", "Equipment", default="—")

    lines = [
        f"OFFICIAL STAT BLOCK — {name.upper()} (ALWAYS USE THESE; DO NOT INVENT REPLACEMENTS)",
        f"- Active Adventurer: {name} ({kin} {prof})",
        f"  * Attributes: {attrs}",
        f"  * Status: HP {hp} | WP {wp} | Kin/Class: {kin} {prof}",
    ]
    if abilities and abilities != "—":
        lines.append(f"  * Abilities: {abilities}")
    skill_line = format_skills_inline(sheet, skip=("skill_Abilities",))
    if skill_line:
        lines.append(f"  * Skills: {skill_line}")
    lines.append(f"  * Memento: {memento}")
    lines.append(f"  * Weakness: {weakness}")
    lines.append(f"  * Carried Gear: {gear}")
    if role_line:
        lines.append(f"  * {role_line}")
    note = (notes or "").strip()
    if note:
        lines.append(f"  * Notes: {note}")
    lines.append("  Run these attributes, skills, and abilities exactly. Ask before inventing replacements.")
    return "\n".join(lines)


def delta_green_roster_block(
    *,
    name: str,
    sheet: dict[str, Any],
    notes: str | None = None,
    health: Any = None,
    stress: Any = None,
    career: str | None = None,
) -> str:
    def stat(*keys: str, default: str = "10") -> str:
        return sheet_get(sheet, *keys, default=default)

    san = sheet_get(sheet, "san", "Sanity", "SAN", default=str(stress or "50"))
    hp = health or sheet_get(sheet, "hp", "HP", default="10")
    wp = sheet_get(sheet, "wp", "Willpower", "WP", default="10")
    bonds = sheet_get(sheet, "bonds", "Bonds", default="")
    motivations = sheet_get(sheet, "motivations", "Motivations", default="")
    education = sheet_get(sheet, "education", "Education", default="")
    employer = sheet_get(sheet, "employer", "Employer", default="")
    other = sheet_get(sheet, "other_skills", "Other_Skills", default="")

    lines = [
        f"OFFICIAL STAT BLOCK — {name.upper()} (ALWAYS USE THESE; DO NOT INVENT REPLACEMENTS)",
        f"- Linked Primary Field Agent: {name} ({career or 'Special Agent'})",
        (
            f"  * Stats: STR {stat('STR', 'attr_STR', 'stat_STR')} | "
            f"CON {stat('CON', 'attr_CON', 'stat_CON')} | "
            f"DEX {stat('DEX', 'attr_DEX', 'stat_DEX')} | "
            f"INT {stat('INT', 'attr_INT', 'stat_INT')} | "
            f"POW {stat('POW', 'attr_POW', 'stat_POW')} | "
            f"CHA {stat('CHA', 'attr_CHA', 'stat_CHA')}"
        ),
        f"  * Status: HP {hp} | WP {wp} | Current Sanity: {san}",
        f"  * Cover Agency & Profession: {career or 'Federal Law Enforcement'}",
    ]
    if education and education != "—":
        lines.append(f"  * Education: {education}")
    if employer and employer != "—":
        lines.append(f"  * Employer: {employer}")
    if bonds and bonds != "—":
        lines.append(f"  * Bonds: {bonds.replace(chr(10), '; ')}")
    if motivations and motivations != "—":
        lines.append(f"  * Motivations: {motivations.replace(chr(10), '; ')}")
    # Full skill % list from the Characters sheet (including low/base scores).
    skill_line = format_skills_inline(sheet)
    if skill_line:
        lines.append(f"  * Skills: {skill_line}")
    if other and other != "—":
        lines.append(f"  * Other skills: {other}")
    mc = mental_conditions.prompt_block(sheet, indent="  ")
    if mc:
        lines.append(mc)
    note = (notes or "").strip()
    if note:
        lines.append(f"  * Dossier & Psychological Notes: {note}")
    lines.append("  Use these skill percentages and Bonds exactly. Ask before inventing replacements.")
    return "\n".join(lines)


def call_of_cthulhu_roster_block(
    *,
    name: str,
    sheet: dict[str, Any],
    notes: str | None = None,
    health: Any = None,
    stress: Any = None,
    career: str | None = None,
) -> str:
    """Full CoC investigator dump for Stories GM prompts."""

    def stat(*keys: str, default: str = "50") -> str:
        return sheet_get(sheet, *keys, default=default)

    san = sheet_get(sheet, "san", "Sanity", "SAN", default=str(stress or "50"))
    hp = health or sheet_get(sheet, "hp", "HP", "health", default="10")
    mp = sheet_get(sheet, "magic_points", "MP", "mp", default="—")
    luck = sheet_get(sheet, "luck", "Luck", default="—")
    mov = sheet_get(sheet, "move", "Move", "MOV", default="—")
    build = sheet_get(sheet, "build", "Build", default="—")
    db = sheet_get(sheet, "dmg_bonus", "DB", "damage_bonus", default="—")
    dodge = sheet_get(sheet, "dodge", "Dodge", default="—")
    age = sheet_get(sheet, "age_pronoun", "age", default="—")
    residence = sheet_get(sheet, "residence", "Residence", default="—")
    birthplace = sheet_get(sheet, "birthplace", "Birthplace", default="—")
    other = sheet_get(sheet, "other_skills", "Other_Skills", default="")
    origin = sheet_get(sheet, "Country_of_Origin", "country_of_origin", default="")

    lines = [
        f"OFFICIAL STAT BLOCK — {name.upper()} (ALWAYS USE THESE; DO NOT INVENT REPLACEMENTS)",
        f"- Linked Investigator: {name} ({career or 'Investigator'})",
        (
            f"  * Characteristics: STR {stat('STR', 'attr_STR')} | "
            f"CON {stat('CON', 'attr_CON')} | "
            f"SIZ {stat('SIZ', 'attr_SIZ')} | "
            f"DEX {stat('DEX', 'attr_DEX')} | "
            f"APP {stat('APP', 'attr_APP')} | "
            f"INT {stat('INT', 'attr_INT')} | "
            f"POW {stat('POW', 'attr_POW')} | "
            f"EDU {stat('EDU', 'attr_EDU')}"
        ),
        f"  * Status: HP {hp} | Sanity {san} | MP {mp} | Luck {luck}",
        f"  * Move {mov} | Build {build} | DB {db} | Dodge {dodge}%",
        f"  * Occupation: {career or 'Investigator'} | Age/Pronouns: {age}",
        f"  * Residence: {residence} | Birthplace: {birthplace}",
    ]
    if origin and origin != "—":
        lines.append(f"  * Country of Origin: {origin}")
    skill_line = format_skills_inline(sheet)
    if skill_line:
        lines.append(f"  * Skills: {skill_line}")
    if other and other != "—":
        lines.append(f"  * Other skills: {other}")
    mc = mental_conditions.prompt_block(sheet, indent="  ")
    if mc:
        lines.append(mc)
    note = (notes or "").strip()
    if note:
        lines.append(f"  * Backstory & Notes: {note}")
    lines.append(
        "  Use these characteristics, skills, Sanity, and backstory exactly. "
        "Ask before inventing replacements."
    )
    return "\n".join(lines)


def cy_borg_roster_block(
    *,
    name: str,
    sheet: dict[str, Any],
    notes: str | None = None,
    health: Any = None,
    stress: Any = None,
    career: str | None = None,
    char_type: str | None = None,
) -> str:
    def gv(*keys: str, default: str = "—") -> str:
        return sheet_get(sheet, *keys, default=default)

    note = (notes or "").strip()
    # Prefer first-class sheet keys; fall back to parsing CLASS notes block.
    parsed: dict[str, str] = {}
    for line in note.splitlines():
        if ":" not in line:
            continue
        key, _, val = line.partition(":")
        key = key.strip().lower()
        val = val.strip()
        if not val:
            continue
        if key in ("style", "feature", "want", "current obsession", "obsession", "quirk", "class"):
            parsed[key] = val

    style = gv("style", "Style", default=parsed.get("style", "—"))
    feature = gv("feature", "Feature", default=parsed.get("feature", "—"))
    want = gv("want", "Want", default=parsed.get("want", "—"))
    obsession = gv(
        "obsession",
        "Obsession",
        "current_obsession",
        default=parsed.get("current obsession") or parsed.get("obsession") or "—",
    )
    quirk = gv("quirk", "Quirk", default=parsed.get("quirk", "—"))
    face = gv("Current_Face", "current_face", "Current Face", default="")

    lines = [
        f"OFFICIAL STAT BLOCK — {name.upper()} (ALWAYS USE THESE; DO NOT INVENT REPLACEMENTS)",
        f"- Active punk: {name} ({char_type or 'PC'} | {career or parsed.get('class') or 'punk'})",
        f"  * Condition: HP {health or '—'} | Glitches {stress or '—'}",
        (
            f"  * Agility {gv('attr_Agility', 'Agility')} | Knowledge {gv('attr_Knowledge', 'Knowledge')} | "
            f"Presence {gv('attr_Presence', 'Presence')} | Strength {gv('attr_Strength', 'Strength')} | "
            f"Toughness {gv('attr_Toughness', 'Toughness')}"
        ),
        f"  * Style: {style} | Feature: {feature}",
        f"  * Want: {want} | Obsession: {obsession} | Quirk: {quirk}",
        f"  * Armor: {gv('armor_desc', 'armor_tier')}",
        f"  * Weapons: {gv('weapons', 'skill_Weapons')}",
        f"  * Apps/Nano: {gv('apps_nano', 'skill_Apps_Nano')}",
        f"  * Cybertech: {gv('cybertech', 'skill_Cybertech')}",
        f"  * Creds / Debt: {gv('creds')} / {gv('debt')}",
    ]
    if face and face != "—":
        lines.append(f"  * Current Face (Hunted Doppelganger): {face}")
    if note:
        lines.append(f"  * Notes / Inventory: {note}")
    lines.append("  Use these numbers, Apps, Nano, Cybertech, and debt exactly. Ask before inventing replacements.")
    return "\n".join(lines)


def walking_dead_roster_block(
    *,
    name: str,
    sheet: dict[str, Any],
    notes: str | None = None,
    health: Any = None,
    stress: Any = None,
    career: str | None = None,
    char_type: str | None = None,
) -> str:
    def gv(*keys: str, default: str = "—") -> str:
        return sheet_get(sheet, *keys, default=default)

    attrs = (
        f"Strength {gv('attr_Strength', 'Strength')} | "
        f"Agility {gv('attr_Agility', 'Agility')} | "
        f"Wits {gv('attr_Wits', 'Wits')} | "
        f"Empathy {gv('attr_Empathy', 'Empathy')}"
    )
    lines = [
        f"OFFICIAL STAT BLOCK — {name.upper()} (ALWAYS USE THESE; DO NOT INVENT REPLACEMENTS)",
        f"- Active survivor: {name} ({char_type or 'PC'} | {career or 'Survivor'})",
        f"  * Attributes: {attrs}",
        f"  * Condition: Health {health or gv('health', 'Health', default='3')} | Stress {stress or '0'}",
        f"  * Issue: {gv('Issue')} | Drive: {gv('Drive')}",
        f"  * Talent: {gv('Talent', 'talents')}",
        f"  * Anchors: PC {gv('PC_Anchor')} · NPC {gv('NPC_Anchor')}",
        (
            f"  * Haven: {gv('Haven')} "
            f"(Capacity {gv('Haven_Capacity')} / Defense {gv('Haven_Defense')})"
        ),
    ]
    skill_line = format_skills_inline(sheet)
    if skill_line:
        lines.append(f"  * Skills: {skill_line}")
    note = (notes or "").strip()
    if note:
        lines.append(f"  * Notes / Gear: {note}")
    lines.append("  Use these attributes, skills, Anchors, and Haven ratings exactly. Ask before inventing replacements.")
    return "\n".join(lines)


def blade_runner_roster_block(
    *,
    name: str,
    sheet: dict[str, Any],
    notes: str | None = None,
    health: Any = None,
    stress: Any = None,
    career: str | None = None,
    char_type: str | None = None,
) -> str:
    def gv(*keys: str, default: str = "—") -> str:
        return sheet_get(sheet, *keys, default=default)

    note = (notes or "").strip()
    parsed: dict[str, str] = {}
    # Pull KEY MEMORY / RELATIONSHIP / SIGNATURE style sections from notes.
    current_section = ""
    section_buf: list[str] = []
    for line in note.splitlines():
        upper = line.strip().upper()
        if upper in ("KEY MEMORY", "KEY RELATIONSHIP", "SIGNATURE ITEM", "APPEARANCE", "HOME"):
            if current_section and section_buf:
                parsed[current_section] = " ".join(section_buf).strip()
            current_section = upper
            section_buf = []
            continue
        if current_section:
            if line.strip():
                section_buf.append(line.strip())
        elif ":" in line:
            k, _, v = line.partition(":")
            parsed[k.strip().lower()] = v.strip()
    if current_section and section_buf:
        parsed[current_section] = " ".join(section_buf).strip()

    kind = gv("species", "type", "Nature", default=parsed.get("nature") or char_type or "Human")
    key_mem = gv(
        "key_memory",
        "Key_Memory",
        default=parsed.get("KEY MEMORY") or parsed.get("key memory") or "—",
    )
    key_rel = gv(
        "key_relationship",
        "Key_Relationship",
        default=parsed.get("KEY RELATIONSHIP") or parsed.get("key relationship") or "—",
    )
    sig = gv(
        "signature_item",
        "Signature_Item",
        default=parsed.get("SIGNATURE ITEM") or parsed.get("signature item") or "—",
    )

    lines = [
        f"OFFICIAL STAT BLOCK — {name.upper()} (ALWAYS USE THESE; DO NOT INVENT REPLACEMENTS)",
        f"- Active Character: {name} ({kind} | {career or parsed.get('archetype') or 'Blade Runner'})",
        (
            f"  * Attributes: STR {gv('STR', 'attr_Strength', 'Strength', default='—')} | "
            f"AGL {gv('AGL', 'attr_Agility', 'Agility', default='—')} | "
            f"INT {gv('INT', 'attr_Intelligence', 'Intelligence', default='—')} | "
            f"EMP {gv('EMP', 'attr_Empathy', 'Empathy', default='—')}"
        ),
        f"  * Condition: Health {health or '—'} | Resolve {stress or '—'}",
    ]
    skill_line = format_skills_inline(sheet)
    if skill_line:
        lines.append(f"  * Skills: {skill_line}")
    lines.append(f"  * Key Memory: {key_mem}")
    lines.append(f"  * Key Relationship: {key_rel}")
    lines.append(f"  * Signature Item: {sig}")
    if note:
        lines.append(f"  * Officer Notes: {note}")
    lines.append("  Use these attributes and skill die ratings exactly. Ask before inventing replacements.")
    return "\n".join(lines)


def miami86_roster_block(
    *,
    name: str,
    sheet: dict[str, Any],
    notes: str | None = None,
    health: Any = None,
    stress: Any = None,
    career: str | None = None,
    char_type: str | None = None,
) -> str:
    def gv(*keys: str, default: str = "—") -> str:
        return sheet_get(sheet, *keys, default=default)

    lines = [
        f"OFFICIAL STAT BLOCK — {name.upper()} (ALWAYS USE THESE; DO NOT INVENT REPLACEMENTS)",
        f"- Active hustler / crew: {name} ({char_type or 'PC'} | {career or gv('Background', 'attr_Background', default='Street')})",
        (
            f"  * Attributes: STR {gv('STR', 'attr_STR')} | "
            f"DEX {gv('DEX', 'attr_DEX')} | "
            f"WIL {gv('WIL', 'attr_WIL')}"
        ),
        f"  * Condition: HP {health or gv('health', 'HP', default='—')} | Stress {stress or '0'}",
        f"  * Age: {gv('Age', 'attr_Age')} | Appearance: {gv('Appearance', 'attr_Appearance')}",
        f"  * Background: {gv('Background', 'attr_Background', default=career or '—')}",
        f"  * Armor: {gv('Armor_Type', 'attr_Armor_Type')} ({gv('Armor', 'attr_Armor')})",
        f"  * Starter pack: {gv('Starter_Pack', 'attr_Starter_Pack')}",
        (
            f"  * Vehicle: {gv('Vehicle', 'attr_Vehicle')} "
            f"(HP {gv('Vehicle_HP', 'attr_Vehicle_HP')} / "
            f"STR {gv('Vehicle_STR', 'attr_Vehicle_STR')} / "
            f"DEX {gv('Vehicle_DEX', 'attr_Vehicle_DEX')})"
        ),
        f"  * Cocaine / stash note: {gv('Cocaine', 'attr_Cocaine')}",
    ]
    if gv("Vice_Cop", "attr_Vice_Cop", default="") not in ("", "—", "0"):
        lines.append("  * Flag: Undercover / Vice Cop heat is in play.")
    skill_line = format_skills_inline(sheet)
    if skill_line:
        lines.append(f"  * Skills / Traits: {skill_line}")
    mc = mental_conditions.prompt_block(sheet, indent="  ")
    if mc:
        lines.append(mc)
    note = (notes or "").strip()
    if note:
        lines.append(f"  * Notes / Gear: {note}")
    lines.append(
        "  Use this Miami 86 sheet exactly. Ask before inventing stats, guns, or pack replacements."
    )
    return "\n".join(lines)


def pirate_borg_roster_block(
    *,
    name: str,
    sheet: dict[str, Any],
    notes: str | None = None,
    health: Any = None,
    stress: Any = None,
    career: str | None = None,
    char_type: str | None = None,
) -> str:
    def gv(*keys: str, default: str = "—") -> str:
        return sheet_get(sheet, *keys, default=default)

    lines = [
        f"OFFICIAL STAT BLOCK — {name.upper()} (ALWAYS USE THESE; DO NOT INVENT REPLACEMENTS)",
        f"- Active corsair: {name} ({char_type or 'PC'} | {career or gv('Class', 'class', default='Pirate')})",
        (
            f"  * Abilities: Strength {gv('Strength', 'attr_Strength')} | "
            f"Agility {gv('Agility', 'attr_Agility')} | "
            f"Presence {gv('Presence', 'attr_Presence')} | "
            f"Toughness {gv('Toughness', 'attr_Toughness')} | "
            f"Spirit {gv('Spirit', 'attr_Spirit')}"
        ),
        f"  * Condition: HP {health or gv('HP', 'health', default='—')} | Devil's Luck / Stress {stress or gv('Devils_Luck', 'Devil_Luck', default='—')}",
        f"  * Class / feature: {career or gv('Class', 'Feature', 'feature')}",
        f"  * Weapon / kit: {gv('Weapon', 'Weapons', 'weapon')}",
        f"  * Clothes / hat: {gv('Clothes', 'Hat', 'clothes')}",
    ]
    skill_line = format_skills_inline(sheet)
    if skill_line:
        lines.append(f"  * Skills: {skill_line}")
    note = (notes or "").strip()
    if note:
        lines.append(f"  * Notes / Inventory: {note}")
    lines.append(
        "  Use this Pirate Borg sheet exactly. Ask before inventing class features, HP, or Devil's Luck."
    )
    return "\n".join(lines)
