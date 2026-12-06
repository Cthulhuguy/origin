"""Structured Abilities / Stats panels for Character Generators.

Each panel lists what to roll per ability, class/archetype mods, and enough
data for the shared Auto Generate button to follow the same rules as generate().

Future games
------------
When you add a new game with classes/archetypes/species, register a panel that
returns ``classes[name] = build_class_entry(mods=..., extras=..., notes=...)``.

* ``mods`` — flat ability/stat adjustments the class applies (dice or score).
* ``extras`` — concrete starting kit / features / powers the class comes with.
* ``notes`` — free-form rules text (optional; mods/extras are shown separately).
* ``summary`` — one- or two-sentence type-of-class line (from the class PDF / generator).

``public_catalog()`` normalizes every class entry so the Characters UI always
shows an **Ability / stat modifiers** block and a **Starting extras** block.
"""

from __future__ import annotations

from typing import Any

from generators.class_type_summaries import for_class


def _fmt_mod(n: int) -> str:
    if n > 0:
        return f"+{n}"
    if n < 0:
        return str(n)
    return "±0"


def _mb_map_legend() -> str:
    return (
        "3d6 total → modifier: 1–4 −3 · 5–6 −2 · 7–8 −1 · 9–12 0 · 13–14 +1 · 15–16 +2 · 17–20 +3. "
        "Class mods apply to the dice total before mapping (e.g. 3d6+2)."
    )


def _feature_lines(value: Any) -> list[str]:
    """Turn class feature/gear fields into display lines (dict, list, str, or skip)."""
    if value is None or value is False or value is True:
        return []
    if isinstance(value, dict):
        out: list[str] = []
        for k, v in value.items():
            ks = str(k).strip()
            vs = str(v).strip() if v is not None else ""
            if not ks:
                continue
            out.append(f"{ks}: {vs}" if vs else ks)
        return out
    if isinstance(value, (list, tuple, set)):
        out = []
        for item in value:
            out.extend(_feature_lines(item))
        return out
    text = str(value).strip()
    return [text] if text else []


def build_class_entry(
    *,
    mods: dict[str, int] | None = None,
    extras: list[str] | None = None,
    notes: list[str] | None = None,
    **flags: Any,
) -> dict[str, Any]:
    """Canonical class package for ability panels (use this for new games)."""
    entry: dict[str, Any] = {
        "mods": {str(k): int(v) for k, v in (mods or {}).items()},
        "extras": [str(x) for x in (extras or []) if str(x).strip()],
        "notes": [str(n) for n in (notes or []) if str(n).strip()],
    }
    entry.update(flags)
    return entry


def _stamp_summaries(
    game: str,
    classes: dict[str, Any],
    source: dict[str, Any] | None = None,
) -> None:
    """Attach a type-of-class summary to every class entry that lacks one."""
    source = source or {}
    for name, entry in classes.items():
        if not isinstance(entry, dict) or entry.get("summary"):
            continue
        data = source.get(name) if isinstance(source.get(name), dict) else {}
        summary = for_class(game, name, data)
        if summary:
            entry["summary"] = summary


def _mork_borg_panel() -> dict[str, Any]:
    from generators import mork_borg as mb

    classes: dict[str, Any] = {}
    for name, data in mb.CLASSES.items():
        rolls = dict(data.get("rolls") or {})
        notes: list[str] = []
        extras: list[str] = []
        if data.get("drop2"):
            notes.append("Classless: 4d6 drop lowest on two random abilities; d2 Omens.")
        if data.get("presence_2d6"):
            notes.append("Presence is rolled on 2d6 (not 3d6), then mapped.")
        if data.get("hp_dice"):
            extras.append(f"HP = {data['hp_dice']} (absolute).")
        elif data.get("hp"):
            extras.append(f"HP = Toughness + d{data['hp']}.")
        if data.get("omens"):
            extras.append(f"Omens die d{data['omens']}.")
        if data.get("silver"):
            extras.append(f"Silver {data['silver']}.")
        extras.extend(_feature_lines(data.get("extra")))
        extras.extend(_feature_lines(data.get("features")))
        classes[name] = build_class_entry(
            mods={k: int(v) for k, v in rolls.items()},
            notes=notes,
            extras=extras,
            drop2=bool(data.get("drop2")),
            presence_2d6=bool(data.get("presence_2d6")),
            special_rolls={
                "Presence": "2d6" if data.get("presence_2d6") else None,
            },
        )
    _stamp_summaries("mork_borg", classes, mb.CLASSES)
    return {
        "key": "mork_borg",
        "title": "Abilities",
        "accent": "#ffe500",
        "fg": "#ffe500",
        "bg": "rgba(0,0,0,0.85)",
        "border": "#ffe500",
        "abilities": [{"id": s, "label": s, "base": "3d6"} for s in mb.STATS],
        "output": "modifier",
        "map": "mb_mod",
        "map_legend": _mb_map_legend(),
        "class_select": "mb-class",
        "classes": classes,
        "field_prefix": "ability_",
        "auto_label": "Auto generate abilities",
    }


def _corp_borg_panel() -> dict[str, Any]:
    from generators import corp_borg as cb

    classes: dict[str, Any] = {}
    for name, meta in cb.CLASSES.items():
        extras = list(meta.get("ability_notes") or [])
        for line in meta.get("extras") or meta.get("starting") or []:
            extras.append(str(line))
        tables = meta.get("tables") or {}
        if tables:
            extras.append(
                "Class tables: "
                + ", ".join(str(t.get("label") or tid) for tid, t in tables.items())
            )
        if meta.get("hp_die"):
            hp = str(meta["hp_die"])
            extras.append(f"HP = Integrity + {hp if hp.startswith('d') else 'd' + hp}.")
        if meta.get("savings_dice"):
            extras.append(f"Savings dice: {meta['savings_dice']}.")
        if meta.get("classless_d2"):
            extras.append("Classless: add d2 to each Trait roll before the table.")
        if meta.get("integrity_dice"):
            extras.append(f"Integrity uses {meta['integrity_dice']} instead of 3d6, then maps.")
        classes[name] = build_class_entry(
            mods=dict(meta.get("ability_mods") or {}),
            extras=extras,
            notes=[
                "Traits.pdf: after dice + class mods, map the total to a sticky-note score (−3…+3)."
            ],
            drop2=False,
            classless_d2=bool(meta.get("classless_d2")),
            special_rolls={
                "Integrity": meta.get("integrity_dice") or None,
            },
        )
    _stamp_summaries("corp_borg", classes, cb.CLASSES)
    return {
        "key": "corp_borg",
        "title": "Traits (sticky notes)",
        "accent": "#e02020",
        "fg": "#f0c0c0",
        "bg": "rgba(20,8,8,0.9)",
        "border": "#e02020",
        "abilities": [{"id": s, "label": s, "base": "3d6"} for s in cb.ABILITIES],
        "output": "modifier",
        "map": "mb_mod",
        "map_legend": (
            "Traits.pdf — roll 3d6 (or your position’s dice) for each Trait, apply class ± mods, "
            "then map: 1–4 → −3 · 5–6 → −2 · 7–8 → −1 · 9–12 → 0 · 13–14 → +1 · 15–16 → +2 · 17–20 → +3. "
            "Classless Corporat adds d2 to each Trait roll before mapping. Soft Skills / Hard Skills / "
            "Flexibility / Integrity / Knowledge fill the sticky notes on Your Resume."
        ),
        "class_select": "cb-klass",
        "method_select": None,
        "classes": classes,
        "field_prefix": "ability_",
        "auto_label": "Auto generate traits",
    }


def _cy_borg_panel() -> dict[str, Any]:
    from generators import cy_borg as cy

    # Class ability dice mods (applied to raw 3d6 before mapping).
    class_mods: dict[str, dict[str, int]] = {
        "Amateur Pro Wrestler": {"Agility": 2, "Strength": 2, "Knowledge": -4},
        "Classless Punk": {},
        "Burned Hacker": {"Knowledge": 2, "Strength": -1, "Toughness": -1},
        "Corp Killer": {"Toughness": 2, "Knowledge": -1, "Presence": -1},
        "Forsaken Gang-Goon": {"Strength": -2},
        "Hunted Doppelganger": {"Strength": 2, "Toughness": 2, "Knowledge": -2, "Presence": -2},
        "Void-Warped Freefaller": {"Knowledge": -1, "Agility": -1, "Presence": 2},
        "MoonPunk": {"Presence": 3},
        "Orphaned Gearhead": {"Knowledge": 2, "Presence": -2},
        "Private Detective": {"Presence": 2},
        "Renegade Cyberslasher": {"Strength": 1, "Presence": 1, "Knowledge": -2},
        "Rōnin": {"Presence": 2, "Knowledge": -2},
        "Shunned Nanonancer": {"Presence": 2, "Toughness": -2},
    }
    # Starting extras / class kit quirks shown under the ability panel.
    class_extras: dict[str, list[str]] = {
        "Amateur Pro Wrestler": [
            "HP Toughness+d6 · d2 Glitches · weapons d6 · armor d2.",
            "Special moves 3/day (Agility DR12 → d6, can't choose): Piledriver, Lehman Suplex, "
            "Powerbomb, Curb Stomp, Moonsault, Chair Shot — always hit, ignore armor −d2 or lower.",
            "Gimmick (d6): El Luchador (+1 Presence with mask) / Babyface (5 moves/day) / "
            "Supernatural (always start first) / The Beast (+1 dmg/move) / Technician (DR10) / "
            "Comic Relief (−1 DR next test per cumulative HP lost).",
        ],
        "Classless Punk": [
            "HP Toughness+d8 · d4 Glitches · standard street kit (creds, clothes, RCD, d8/d12/d12 junk).",
        ],
        "Burned Hacker": [
            "HP Toughness+d6 · d2 Glitches · Apps replace Nano/cybertech · cyberdeck Knowledge+4 slots.",
        ],
        "Corp Killer": [
            "HP Toughness+d8 · d2 Glitches · armor d4 (min −d2) · took employer weapon · Autofire −1DR.",
        ],
        "Forsaken Gang-Goon": [
            "HP Toughness+d6 · d3 Glitches · armor d2 · stealthy (−2DR Presence/Agility) · specialty gear.",
        ],
        "Hunted Doppelganger": [
            "HP Toughness+d8 · d2 Glitches · Macabre mask · Insatiable bloodlust · current face (d4).",
        ],
        "Void-Warped Freefaller": [
            "HP Toughness+d6 · d3 Glitches · armor d4 · weapons d4 · Apps/Cybertech → Nano · Alien Syndrome.",
        ],
        "MoonPunk": [
            "HP = Presence + d2 · d4 Glitches · Nano + Moon Gift (inactive by day) · −1DR at night.",
        ],
        "Orphaned Gearhead": [
            "HP Toughness+d8 · d4 Glitches · pilot machine (d6) · Knowledge DR10 repair/pilot.",
        ],
        "Private Detective": [
            "HP Toughness+d4 · d4 Glitches · Investigation Presence DR10 (fail → Knowledge DR14, 3/day).",
            "Always carry two detective tools (analog camera / skeleton-hack / micro-mic / InterViewer / "
            "cheap cigar / T-Trackers) + last-case fallout (d6).",
        ],
        "Renegade Cyberslasher": [
            "HP Toughness+d10 · d3 Glitches · signature cyber-blade · cybertech replaces Apps/Nano.",
        ],
        "Rōnin": [
            "HP Toughness+d4 · d3 Glitches · katana quirks (d6) · why you became a rōnin (d6).",
        ],
        "Shunned Nanonancer": [
            "HP Toughness+d4 · d2 Glitches · armor d2 · starts with Nano · Nano mark · Apps/cyber → Nano.",
        ],
    }
    blurbs = (cy.form_catalog() or {}).get("class_blurbs") or {}
    classes: dict[str, Any] = {}
    for name in cy.CLASSES:
        mods = class_mods.get(name, {})
        notes: list[str] = []
        if mods:
            bits = [f"{k} {('+' if v > 0 else '')}{v}" for k, v in mods.items()]
            notes.append("Ability modifiers: " + ", ".join(bits) + " (on 3d6 before mapping).")
        else:
            notes.append("Ability modifiers: none (standard 3d6 / classless drop rules).")
        if name == "Classless Punk":
            notes.append("4d6 drop lowest on two random abilities. d4 Glitches.")
        if blurbs.get(name):
            notes.append(blurbs[name])
        for extra in class_extras.get(name) or []:
            if extra not in notes:
                notes.append(extra)
        classes[name] = {
            "mods": mods,
            "notes": notes,
            "drop2": name == "Classless Punk",
            "extras": list(class_extras.get(name) or []),
        }
    _stamp_summaries("cy_borg", classes)
    return {
        "key": "cy_borg",
        "title": "Abilities",
        "accent": "#00ff00",
        "fg": "#9f9",
        "bg": "rgba(0,20,0,0.85)",
        "border": "#00ff00",
        "abilities": [{"id": s, "label": s, "base": "3d6"} for s in cy.STATS],
        "output": "modifier",
        "map": "mb_mod",
        "map_legend": _mb_map_legend() + " Method dropdown (3d6 / 4d6) applies before class re-rolls.",
        "class_select": "cy-klass",
        "method_select": None,  # abilities method select has no id; leave default 3d6 in auto
        "classes": classes,
        "field_prefix": "ability_",
        "auto_label": "Auto generate abilities",
    }


def _pirate_borg_panel() -> dict[str, Any]:
    from generators import pirate_borg as pb

    classes: dict[str, Any] = {}
    for name, data in pb.CLASSES.items():
        rolls = dict(data.get("rolls") or {})
        notes: list[str] = []
        extras: list[str] = []
        if data.get("classless") or name.lower().startswith("landlubber"):
            notes.append("Landlubber: 4d6 drop lowest on all abilities; HP Toughness+d10; Devil's Luck d2.")
        if data.get("blurb"):
            notes.append(str(data["blurb"]))
        if data.get("hp"):
            extras.append(f"HP die d{data['hp']} (HP = Toughness + die).")
        if data.get("luck") is not None:
            extras.append(f"Devil's Luck d{data['luck']}.")
        for key in ("extra", "extras", "features", "kit"):
            extras.extend(_feature_lines(data.get(key)))
        classes[name] = build_class_entry(
            mods={k: int(v) for k, v in rolls.items()},
            notes=notes,
            extras=extras,
            drop_all=bool(data.get("classless") or name.lower().startswith("landlubber")),
        )
    _stamp_summaries("pirate_borg", classes, pb.CLASSES)
    return {
        "key": "pirate_borg",
        "title": "Abilities",
        "accent": "#ff6b6b",
        "fg": "#ffd0d0",
        "bg": "rgba(40,8,8,0.85)",
        "border": "#b30000",
        "abilities": [{"id": s, "label": s, "base": "3d6"} for s in pb.STATS],
        "output": "modifier",
        "map": "mb_mod",
        "map_legend": _mb_map_legend(),
        "class_select": "pb-klass",
        "classes": classes,
        "field_prefix": "ability_",
        "auto_label": "Auto generate abilities",
    }


def _ronin_panel() -> dict[str, Any]:
    from generators import ronin as rn

    classes: dict[str, Any] = {}
    for name, data in rn.CLASSES.items():
        rolls = dict(data.get("rolls") or {})
        notes: list[str] = []
        extras: list[str] = []
        if data.get("classless"):
            notes.append("Custom warrior: 4d6 drop lowest; Resilience+d8 HP; 2d6×10 Ryō; d2 virtues.")
        if data.get("blurb"):
            notes.append(str(data["blurb"]))
        if data.get("hp"):
            extras.append(f"HP die d{data['hp']}.")
        if data.get("fixed_weapon"):
            extras.append(f"Weapon: {data['fixed_weapon']}")
        for key in ("extra", "extras", "features", "kit"):
            extras.extend(_feature_lines(data.get(key)))
        # Classless uses gear=True as a flag (roll gear), not a list.
        if data.get("gear") and data.get("gear") is not True:
            extras.extend(_feature_lines(data.get("gear")))
        elif data.get("gear") is True:
            extras.append("Starting gear: roll weapon/armor/gear dice.")
        classes[name] = build_class_entry(
            mods={k: int(v) for k, v in rolls.items()},
            notes=notes,
            extras=extras,
            drop_all=bool(data.get("classless")),
        )
    _stamp_summaries("ronin", classes, rn.CLASSES)
    return {
        "key": "ronin",
        "title": "Abilities",
        "accent": "#ff6666",
        "fg": "#ffd0d0",
        "bg": "rgba(40,8,8,0.85)",
        "border": "#cc0000",
        "abilities": [{"id": s, "label": s, "base": "3d6"} for s in rn.STATS],
        "output": "modifier",
        "map": "mb_mod",
        "map_legend": _mb_map_legend(),
        "class_select": "ronin-klass",
        "classes": classes,
        "field_prefix": "ability_",
        "auto_label": "Auto generate abilities",
    }


def _mork_dod_panel() -> dict[str, Any]:
    from generators import mork_dod as md

    classes: dict[str, Any] = {}
    for name, data in md.CLASSES.items():
        rolls = dict(data.get("rolls") or {})
        notes = list(data.get("abilities") or [])
        extras: list[str] = [
            f"HP = Toughness + d{data.get('hp_die', 8)} + {data.get('hp_bonus', 6)}."
        ]
        if data.get("pacts") is not None:
            extras.append(f"Pacts: {data['pacts']}.")
        if data.get("powers") is not None:
            extras.append(f"Powers: {data['powers']}.")
        extras.extend(_feature_lines(data.get("gear")))
        classes[name] = build_class_entry(
            mods={k: int(v) for k, v in rolls.items()},
            notes=notes,
            extras=extras,
        )
    _stamp_summaries("mork_dod", classes, md.CLASSES)
    return {
        "key": "mork_dod",
        "title": "Abilities",
        "accent": "#fff",
        "fg": "#ddd",
        "bg": "rgba(20,20,20,0.9)",
        "border": "#fff",
        "abilities": [{"id": s, "label": s, "base": "3d6"} for s in md.STATS],
        "output": "modifier",
        "map": "mb_mod",
        "map_legend": _mb_map_legend(),
        "class_select": "md-class",
        "classes": classes,
        "field_prefix": "ability_",
        "auto_label": "Auto generate abilities",
    }


def _kokotona_panel() -> dict[str, Any]:
    from generators import kokotona as kk

    classes: dict[str, Any] = {}
    for name, data in kk.CLASSES.items():
        mods = {k: int(v) for k, v in (data.get("mods") or {}).items()}
        notes: list[str] = []
        extras: list[str] = []
        if data.get("classless"):
            notes.append("Classless: 4d6 drop lowest on two attributes; the other two stay 3d6.")
        if data.get("special"):
            notes.append(str(data["special"]))
        if data.get("hp"):
            extras.append(f"HP die {data['hp']}.")
        if data.get("sw"):
            extras.append(f"SW {data['sw']}.")
        if data.get("tz"):
            extras.append(f"TZ {data['tz']}.")
        if data.get("extra_label") and data.get("extras"):
            extras.append(f"{data['extra_label']}: pick/roll one — " + "; ".join(str(x) for x in data["extras"]))
        else:
            extras.extend(_feature_lines(data.get("extras")))
        classes[name] = build_class_entry(
            mods=mods,
            notes=notes,
            extras=extras,
            drop2=bool(data.get("classless")),
        )
    _stamp_summaries("kokotona", classes, kk.CLASSES)
    return {
        "key": "kokotona",
        "title": "Abilities",
        "accent": "#ffb300",
        "fg": "#ffe0a0",
        "bg": "rgba(20,16,0,0.85)",
        "border": "#ffb300",
        "abilities": [{"id": s, "label": s, "base": "3d6"} for s in kk.STATS],
        "output": "modifier",
        "map": "mb_mod",
        "map_legend": _mb_map_legend(),
        "class_select": "kk-klass",
        "classes": classes,
        "field_prefix": "ability_",
        "auto_label": "Auto generate abilities",
    }


def _hellspawn_panel() -> dict[str, Any]:
    from generators import hellspawn as hs

    classes = {
        "Hellspawn": build_class_entry(
            mods={},
            extras=["HP = Resilience + d8.", "Daily Torment uses = Guile + d4.", "Unveil uses = Guile (min 1)."],
            notes=["4d6 drop lowest → −3…+3. Form, Binding, Relics."],
        ),
        "Hellslayer": build_class_entry(
            mods={"Wrath": 2, "Finesse": 1, "Resilience": 1},
            extras=["HP = Resilience + 2d6.", "Slayer armor/weapons, 3RD-ADV-HS third arm, Leech Vitality."],
            notes=["3d6 with Slayer bonuses → −3…+3. No Hellspawn Form / Relics / Binding."],
        ),
    }
    _stamp_summaries("hellspawn", classes)
    return {
        "key": "hellspawn",
        "title": "Attributes",
        "accent": "#ffb84d",
        "fg": "#ffd7a0",
        "bg": "rgba(40,10,10,0.85)",
        "border": "#8b0000",
        "abilities": [{"id": s, "label": s, "base": "4d6 drop lowest"} for s in hs.STATS],
        "output": "modifier",
        "map": "mb_mod",
        "map_legend": (
            "Hellspawn: 4d6 drop lowest → −3…+3; HP = Resilience + d8. "
            "Hellslayer: Wrath 3d6+2, Finesse 3d6+1, Guile 3d6, Resilience 3d6+1 → −3…+3; HP = Resilience + 2d6. "
            "Daily Torment uses = Guile + d4. Unveil uses (Hellspawn) = Guile (min 1)."
        ),
        "class_select": "hs-hunter-type",
        "classes": classes,
        "field_prefix": "ability_",
        "auto_label": "Auto generate attributes",
        "dice": "4d6dl",
    }


def _miami86_panel() -> dict[str, Any]:
    return {
        "key": "miami86",
        "title": "Abilities",
        "accent": "#2ec4b6",
        "fg": "#b8fff4",
        "bg": "rgba(6,20,28,0.9)",
        "border": "#ff2d95",
        "abilities": [
            {"id": "STR", "label": "STR", "base": "3d6"},
            {"id": "DEX", "label": "DEX", "base": "3d6"},
            {"id": "WIL", "label": "WIL", "base": "3d6"},
        ],
        "output": "raw",
        "map": None,
        "map_legend": (
            "Roll 3d6 each in order (scores 3–18). Optionally swap any two after rolling. "
            "Hit Protection = 1d6. Starting cash = 3d6+10 $."
        ),
        "class_select": None,
        "classes": {},
        "field_prefix": "ability_",
        "auto_label": "Auto generate abilities",
        "dice": "3d6",
        "allow_swap": True,
    }


def _frontier_scum_panel() -> dict[str, Any]:
    from generators import frontier_scum as fs

    classes: dict[str, Any] = {}
    for code, bg in (getattr(fs, "BACKGROUNDS", {}) or {}).items():
        extras = []
        if bg.get("item_label"):
            extras.append(str(bg["item_label"]))
        extras.extend(str(x) for x in (bg.get("items") or [])[:4])
        notes = [str(bg.get("skill_prompt") or "").strip()] if bg.get("skill_prompt") else []
        if bg.get("drifter"):
            notes.append("Drifter skips background skill/item tables and rolls twice on Bonus Skill + Bonus Item instead.")
        entry = build_class_entry(mods={}, extras=extras, notes=notes)
        classes[str(code)] = entry
        if bg.get("name"):
            classes[str(bg["name"])] = entry
    _stamp_summaries("frontier_scum", classes, getattr(fs, "BACKGROUNDS", {}) or {})
    return {
        "key": "frontier_scum",
        "title": "Abilities",
        "accent": "#e6a15c",
        "fg": "#f0caa3",
        "bg": "rgba(24,19,14,0.9)",
        "border": "#c97d34",
        "abilities": [
            {"id": "Grit", "label": "Grit", "base": "3d6"},
            {"id": "Slick", "label": "Slick", "base": "3d6"},
            {"id": "Wits", "label": "Wits", "base": "3d6"},
            {"id": "Luck", "label": "Luck", "base": "3d6"},
        ],
        "output": "modifier",
        "map": "mb_mod",
        "map_legend": (
            _mb_map_legend()
            + " Background (BackGround_Class.pdf) adds skill/item prompts — not flat ability score mods. "
            "Silver: d10 per ability under +0."
        ),
        "class_select": "fs-char-background",
        "classes": classes,
        "field_prefix": "ability_",
        "auto_label": "Auto generate abilities",
    }


def _torque_borg_panel() -> dict[str, Any]:
    from generators import torque_borg as tb

    # Flat post-map mods applied by class (see generate()).
    class_info = {
        "Roaming Waster": {
            "mods": {},
            "notes": ["Classless: 4d6 drop lowest on abilities."],
            "extras": ["HP Toughness+d10. Armor d10, headware d8."],
            "drop_all": True,
        },
        "Bloodied Butcher": {
            "mods": {"Strength": 2, "Cognition": -2},
            "notes": ["Studied the Blade +2 Strength. Blood Soaked −2 Cognition."],
            "extras": ["HP Toughness+d10."],
        },
        "Unbridled Esper": {
            "mods": {"Cognition": 2, "Presence": -2},
            "notes": ["Mind Over Matter +2 Cognition. Throbbing Migraine −2 Presence."],
            "extras": ["HP Toughness+d6."],
        },
        "Unstable Cultist": {
            "mods": {"Cognition": 2, "Strength": -2},
            "notes": ["Sanguine +2 Cognition. Tainted −2 Strength."],
            "extras": ["HP Toughness+d8."],
        },
        "Wretched Headhunter": {
            "mods": {"Presence": 2, "Toughness": -1, "Strength": -1},
            "notes": ["Crack Shot +2 Presence. Atrophied −1 Toughness, −1 Strength."],
            "extras": ["HP Toughness+d8."],
        },
        "Doomed Acolyte": {
            "mods": {"Cognition": 1, "Toughness": 1, "Strength": -2},
            "notes": ["Resilient +1 Cognition, +1 Toughness. Decrepit −2 Strength."],
            "extras": ["HP Toughness+d6."],
        },
        "Insidious Artificer": {
            "mods": {},
            "notes": ["No flat ability mods in the class spread. Scrap / jury-rig rules."],
            "extras": ["HP Toughness+d8."],
        },
        "Mutated BioPunk": {
            "mods": {"Toughness": 2, "Presence": -1, "Agility": -1},
            "notes": ["Swollen Glands +2 Toughness. Twitching Mass −1 Presence, −1 Agility."],
            "extras": ["HP Toughness+d8."],
        },
        "Savage Beastmaster": {
            "mods": {"Presence": 2, "Toughness": -2},
            "notes": ["Troglodyte +2 Presence. Infirm −2 Toughness."],
            "extras": ["HP Toughness+d8."],
        },
    }
    # Drop the duplicate Roaming Waster stub above the class_info merge.
    classes = {k: v for k, v in class_info.items() if k in tb.CLASSES}
    for name in tb.CLASSES:
        classes.setdefault(name, {"mods": {}, "notes": [], "extras": []})
    _stamp_summaries("torque_borg", classes)
    return {
        "key": "torque_borg",
        "title": "Abilities",
        "accent": "#ff5500",
        "fg": "#f5d8c0",
        "bg": "rgba(30,15,5,0.85)",
        "border": "#ff5500",
        "abilities": [{"id": s, "label": s, "base": "3d6"} for s in tb.STATS],
        "output": "modifier",
        "map": "mb_mod",
        "map_legend": (
            _mb_map_legend()
            + " Class flat mods apply after mapping (clamped −3…+3). Roaming Waster uses 4d6 drop lowest."
        ),
        "class_select": "tb-klass",
        "classes": classes,
        "field_prefix": "ability_",
        "auto_label": "Auto generate abilities",
        "post_map_mods": True,  # torque applies mods after mapping
    }


def _living_dead_panel() -> dict[str, Any]:
    from generators import rotld

    classes: dict[str, Any] = {}
    for name, data in rotld.CLASSES.items():
        extras: list[str] = []
        if data.get("archetype"):
            extras.append(f"Everyday Heroes archetype: {data['archetype']}.")
        if data.get("living_dead"):
            extras.append("Living Dead origin required.")
        if data.get("hd"):
            extras.append(f"Hit Die d{data['hd']}.")
        if data.get("pack"):
            extras.append(f"Pack: {data['pack']}")
        if data.get("weapons"):
            extras.append(f"Weapons: {data['weapons']}")
        classes[name] = build_class_entry(mods={}, extras=extras, notes=[])
    _stamp_summaries("rotld", classes, rotld.CLASSES)
    return {
        "key": "living_dead",
        "title": "Ability scores",
        "accent": "#a32a1e",
        "fg": "#2c1e45",
        "bg": "rgba(245,243,238,0.95)",
        "border": "#a32a1e",
        "abilities": [
            {"id": s, "label": s, "base": "4d6 drop lowest / array"}
            for s in ("STR", "DEX", "CON", "INT", "WIS", "CHA")
        ],
        "output": "raw",
        "map": None,
        "map_legend": (
            "Standard Array 15, 14, 13, 12, 10, 8 — or roll 4d6 drop lowest six times and assign. "
            "Background / profession ASIs apply on Generate."
        ),
        "class_select": "rotld-class",
        "classes": classes,
        "field_prefix": "ability_",
        "auto_label": "Auto generate (4d6 drop lowest)",
        "dice": "4d6dl",
        "array_option": [15, 14, 13, 12, 10, 8],
    }


def _kult_panel() -> dict[str, Any]:
    from generators import kult as k

    classes: dict[str, Any] = {}
    for name, arch in k.ARCHETYPES.items():
        # Stable suggestions for the panel (Sleeper / no-focus: empty mods → shuffle on Auto).
        focus = k.attribute_focus(arch)
        suggested = (
            k.suggested_attribute_scores(arch, shuffle_if_empty=False)
            if focus
            else {}
        )
        extras: list[str] = []
        if arch.get("auto_disadvantage"):
            extras.append(f"Locked Disadvantage: {arch['auto_disadvantage']}.")
        if arch.get("sleeper"):
            extras.append("Sleeper: no starting Advantages; Dark Secret forgotten until awakening.")
            dists = [str(d) for d in (arch.get("distractions") or []) if str(d).strip()]
            if dists:
                extras.append(
                    "Distractions: "
                    + ", ".join(dists[:8])
                    + ("…" if len(dists) > 8 else "")
                    + "."
                )
        else:
            extras.append(
                "Pick 3 Advantages from this Archetype’s list"
                + ((" — focus: " + ", ".join(focus)) if focus else "")
                + "."
            )
        if arch.get("occupations"):
            extras.append(
                "Occupations: " + ", ".join(str(o) for o in arch["occupations"][:8])
                + ("…" if len(arch["occupations"]) > 8 else "")
            )
        looks_bits = []
        for label, key in (
            ("Clothes", "clothes"),
            ("Face", "face"),
            ("Eyes", "eyes"),
            ("Body", "body"),
        ):
            opts = [str(x) for x in (arch.get(key) or []) if str(x).strip()]
            if opts:
                looks_bits.append(f"{label}: " + ", ".join(opts[:6]) + ("…" if len(opts) > 6 else ""))
        if looks_bits:
            extras.append("Looks — " + "; ".join(looks_bits) + ".")
        rels = [str(r) for r in (arch.get("relations") or []) if str(r).strip()]
        if rels:
            extras.append("PC Relations: " + " | ".join(rels[:3]) + ("…" if len(rels) > 3 else ""))
            extras.append("Also set Neutral (0), Meaningful (+1), and Vital (+2) Relations.")
        notes: list[str] = []
        if focus:
            notes.append(
                "Suggested high Attributes (from Advantage tags): " + ", ".join(focus) + "."
            )
        notes.append(
            "Passive +2/+1/+0 and Active +3/+2/+1/+1/+0/−1/−2 — Auto Generate places the "
            "high values on this Archetype’s focus Attributes."
        )
        notes.append(
            "Generate rolls Looks from this Archetype and stamps one PC Relation onto the sheet."
        )
        classes[name] = build_class_entry(
            mods=suggested,
            extras=extras,
            notes=notes,
            attr_focus=focus,
        )
    # Freehand / no archetype: still list NONE so the dropdown can clear mods.
    classes["__NONE__"] = build_class_entry(
        mods={},
        extras=["Freehand: assign Passive +2/+1/+0 and Active +3/+2/+1/+1/+0/−1/−2 yourself."],
        notes=["No Archetype focus — Auto Generate shuffles both arrays."],
    )
    _stamp_summaries("kult", classes, k.ARCHETYPES)
    return {
        "key": "kult",
        "title": "Attributes",
        "accent": "#ff8a80",
        "fg": "#ffcdd2",
        "bg": "rgba(40,10,10,0.85)",
        "border": "#721c24",
        "abilities": [
            {"id": "Fortitude", "label": "Fortitude (Passive)", "base": "array +2/+1/+0"},
            {"id": "Reflexes", "label": "Reflexes (Passive)", "base": "array +2/+1/+0"},
            {"id": "Willpower", "label": "Willpower (Passive)", "base": "array +2/+1/+0"},
            {"id": "Charisma", "label": "Charisma (Active)", "base": "array"},
            {"id": "Coolness", "label": "Coolness (Active)", "base": "array"},
            {"id": "Intuition", "label": "Intuition (Active)", "base": "array"},
            {"id": "Perception", "label": "Perception (Active)", "base": "array"},
            {"id": "Reason", "label": "Reason (Active)", "base": "array"},
            {"id": "Soul", "label": "Soul (Active)", "base": "array"},
            {"id": "Violence", "label": "Violence (Active)", "base": "array"},
        ],
        "output": "raw",
        "map": None,
        "map_legend": (
            "No dice. Passive array: +2 / +1 / +0. Active array: +3 / +2 / +1 / +1 / +0 / −1 / −2. "
            "Select an Archetype to see suggested Attribute placements (from its Advantage tags). "
            "Occupation does not change Attributes. Auto Generate applies the suggestion."
        ),
        "class_select": "kult-archetype",
        "occupation_select": "kult-occupation",
        "classes": classes,
        "field_prefix": "ability_",
        "auto_label": "Auto generate attributes",
        "dice": "kult_arrays",
        "mods_are_scores": True,
    }


def _mothership_panel() -> dict[str, Any]:
    from generators import mothership_chargen as ms

    classes: dict[str, Any] = {}
    for name, data in ms.CLASSES.items():
        mods = {k: int(v) for k, v in (data.get("stat_mods") or {}).items()}
        extras: list[str] = []
        save_mods = data.get("save_mods") or {}
        if save_mods:
            extras.append(
                "Save mods: "
                + ", ".join(f"{k} {_fmt_mod(int(v))}" for k, v in save_mods.items())
            )
        if data.get("wounds_bonus"):
            extras.append(f"+{data['wounds_bonus']} maximum Wounds.")
        if data.get("bonus"):
            extras.append(f"Bonus skills: {data['bonus']}")
        for skill in data.get("class_skills_trained") or []:
            extras.append(f"Trained: {skill}")
        for pick in data.get("class_skill_picks") or []:
            extras.append(
                f"Pick {pick.get('pick', 1)} from: " + ", ".join(pick.get("from") or [])
            )
        if data.get("trauma"):
            extras.append(f"Trauma response: {data['trauma']}")
        notes: list[str] = []
        if data.get("blurb"):
            notes.append(str(data["blurb"]))
        if data.get("source"):
            notes.append(f"Source: {data['source']}")
        classes[name] = build_class_entry(mods=mods, extras=extras, notes=notes)
    _stamp_summaries("mothership", classes, ms.CLASSES)
    return {
        "key": "mothership",
        "title": "Stats",
        "accent": "#ffffff",
        "fg": "#eeeeee",
        "bg": "rgba(10,10,10,0.92)",
        "border": "#ffffff",
        "abilities": [{"id": s, "label": s, "base": "2d10×5"} for s in ms.STATS],
        "output": "raw",
        "map": None,
        "map_legend": (
            "Roll 2d10×5 for Strength / Speed / Intellect / Combat, then apply class "
            "stat mods. Save mods and trauma are listed under Starting extras."
        ),
        "class_select": "mothership-klass",
        "classes": classes,
        "field_prefix": "ability_",
        "auto_label": "Auto generate stats",
        "dice": "2d10x5",
    }


def _yokai_panel() -> dict[str, Any]:
    from generators import yokai as yk

    classes: dict[str, Any] = {}
    for name, data in yk.SPECIES.items():
        mods = {k: int(v) for k, v in (data.get("attr_mods") or {}).items()}
        extras: list[str] = []
        if data.get("spheres"):
            extras.append("Spheres: " + ", ".join(str(s) for s in data["spheres"]))
        for skill in data.get("monstrous_skills") or []:
            extras.append(f"Monstrous skill: {skill}")
        for pname, pfx in (data.get("racial_powers") or {}).items():
            extras.append(f"Racial power — {pname}: {pfx}")
        notes: list[str] = []
        if data.get("traits"):
            notes.append(str(data["traits"]))
        classes[name] = build_class_entry(mods=mods, extras=extras, notes=notes)
    _stamp_summaries("yokai", classes, yk.SPECIES)
    return {
        "key": "yokai",
        "title": "Attributes",
        "accent": "#c4122f",
        "fg": "#f0d0d0",
        "bg": "rgba(30,8,12,0.9)",
        "border": "#c4122f",
        "abilities": [{"id": s, "label": s.replace("_", " "), "base": "25 + species mod"} for s in yk.ATTRS],
        "output": "raw",
        "map": None,
        "map_legend": (
            "Base 25 in every attribute, then apply the species modifiers shown below. "
            "Racial powers and monstrous skills are Starting extras."
        ),
        "class_select": "yokai-species",
        "classes": classes,
        "field_prefix": "ability_",
        "auto_label": "Auto generate attributes",
        "dice": "yokai_base25",
    }


def _vaesen_panel() -> dict[str, Any]:
    from generators import vaesen as vs

    classes: dict[str, Any] = {}
    for name, data in vs.ARCHETYPES.items():
        notes: list[str] = []
        extras: list[str] = []
        key_attr = data.get("key_attribute")
        key_skill = data.get("key_skill")
        if key_attr:
            extras.append(f"Key Attribute: {key_attr} (cap 4 on allocate).")
        if key_skill:
            extras.append(f"Key Skill: {key_skill} (starts at 2).")
        if data.get("resources") is not None:
            extras.append(f"Resources: {data['resources']}.")
        talents = data.get("talents") or data.get("talent_options") or []
        if talents:
            extras.append("Talents: " + ", ".join(str(t) for t in talents[:8]))
        # Gear options may be nested (Athlete sports)
        gear_opts = data.get("gear_options") or data.get("gear") or []
        if gear_opts and isinstance(gear_opts, list):
            sample = []
            for g in gear_opts[:4]:
                if isinstance(g, dict):
                    sample.extend(_feature_lines(g.get("gear") or g.get("name") or g))
                else:
                    sample.append(str(g))
            if sample:
                extras.append("Starting gear options include: " + "; ".join(sample[:6]))
        if data.get("blurb") or data.get("description"):
            notes.append(str(data.get("blurb") or data.get("description")))
        classes[name] = build_class_entry(mods={}, extras=extras, notes=notes)
    _stamp_summaries("vaesen", classes, vs.ARCHETYPES)
    return {
        "key": "vaesen",
        "title": "Attributes",
        "accent": "#8b6914",
        "fg": "#e8dcc8",
        "bg": "rgba(26,20,16,0.92)",
        "border": "#8b6914",
        "abilities": [
            {"id": s, "label": s, "base": "allocate (key=4)"}
            for s in ("Physique", "Precision", "Logic", "Empathy")
        ],
        "output": "raw",
        "map": None,
        "map_legend": (
            "No flat dice mods — archetypes set Key Attribute / Key Skill and starting "
            "gear. Allocate 12 attribute points (key attribute = 4)."
        ),
        "class_select": "vaesen-class",
        "classes": classes,
        "field_prefix": "ability_",
        "auto_label": "Show archetype package",
    }


def _walking_dead_panel() -> dict[str, Any]:
    from generators import walking_dead as twd

    classes: dict[str, Any] = {}
    for name, data in twd.ARCHETYPES.items():
        extras: list[str] = []
        notes: list[str] = []
        if data.get("key_attribute"):
            extras.append(f"Key Attribute: {data['key_attribute']}.")
        if data.get("key_skill"):
            extras.append(f"Key Skill: {data['key_skill']}.")
        extras.extend(_feature_lines(data.get("gear") or data.get("gear_options")))
        extras.extend(_feature_lines(data.get("talents") or data.get("talent_options")))
        if data.get("blurb") or data.get("description"):
            notes.append(str(data.get("blurb") or data.get("description")))
        classes[name] = build_class_entry(mods={}, extras=extras, notes=notes)
    _stamp_summaries("walking_dead", classes, twd.ARCHETYPES)
    return {
        "key": "walking_dead",
        "title": "Attributes",
        "accent": "#6b4f2a",
        "fg": "#f5ecd8",
        "bg": "rgba(28,24,18,0.92)",
        "border": "#6b4f2a",
        "abilities": [
            {"id": s, "label": s, "base": "allocate"}
            for s in ("Strength", "Agility", "Wits", "Empathy")
        ],
        "output": "raw",
        "map": None,
        "map_legend": (
            "Archetypes set Key Attribute / Key Skill and starting gear — no flat "
            "ability dice modifiers."
        ),
        "class_select": "twd-class",
        "classes": classes,
        "field_prefix": "ability_",
        "auto_label": "Show archetype package",
    }


def _normalize_class_entry(info: dict[str, Any] | None) -> dict[str, Any]:
    """Guarantee every class entry exposes mods + extras for the Characters UI.

    Future game panels should set ``mods`` (ability → int) and ``extras`` (list of
    starting kit / class feature lines). Notes may already include those; we only
    prepend a clear modifiers line when missing.
    """
    data = dict(info or {})
    raw_mods = {str(k): int(v) for k, v in (data.get("mods") or {}).items()}
    mods = {k: v for k, v in raw_mods.items() if v}
    extras = [str(x) for x in (data.get("extras") or []) if str(x).strip()]
    # De-dupe extras while preserving order
    seen: set[str] = set()
    deduped: list[str] = []
    for x in extras:
        if x not in seen:
            seen.add(x)
            deduped.append(x)
    extras = deduped
    notes = [str(n) for n in (data.get("notes") or []) if str(n).strip()]
    summary = str(data.get("summary") or "").strip()
    if summary:
        data["summary"] = summary
    mod_line = (
        "Ability modifiers: "
        + ", ".join(f"{k} {_fmt_mod(v)}" for k, v in mods.items())
        + " (applied per that game's rules)."
        if mods
        else "Ability modifiers: none (standard rolls / allocate for this class)."
    )
    if not any(n.lower().startswith("ability modifier") for n in notes):
        notes.insert(0, mod_line)
    for extra in extras:
        if extra not in notes:
            notes.append(extra)
    data["mods"] = raw_mods
    data["extras"] = extras
    data["notes"] = notes
    return data


def public_catalog() -> dict[str, dict[str, Any]]:
    builders = [
        _mork_borg_panel,
        _cy_borg_panel,
        _corp_borg_panel,
        _pirate_borg_panel,
        _ronin_panel,
        _mork_dod_panel,
        _kokotona_panel,
        _hellspawn_panel,
        _miami86_panel,
        _frontier_scum_panel,
        _torque_borg_panel,
        _living_dead_panel,
        _kult_panel,
        _mothership_panel,
        _yokai_panel,
        _vaesen_panel,
        _walking_dead_panel,
    ]
    out: dict[str, dict[str, Any]] = {}
    for fn in builders:
        try:
            panel = fn()
            key = str(panel.get("key") or fn.__name__.lstrip("_").removesuffix("_panel"))
            classes = panel.get("classes") or {}
            if isinstance(classes, dict) and classes:
                panel["classes"] = {
                    name: _normalize_class_entry(info if isinstance(info, dict) else {})
                    for name, info in classes.items()
                }
            out[key] = panel
        except Exception as exc:  # noqa: BLE001 — keep Characters page up if one game fails
            # Prefer a stable key matching ability_stats_panel('…') usage.
            guess = fn.__name__.lstrip("_")
            if guess.endswith("_panel"):
                guess = guess[: -len("_panel")]
            out[guess] = {
                "key": guess,
                "title": "Abilities",
                "error": str(exc),
                "abilities": [],
                "classes": {},
            }
    return out


def parse_ability_overrides(form, ability_ids: list[str], prefix: str = "ability_") -> dict[str, int] | None:
    """Read optional ability_* fields from a request form. Returns None if none set."""
    got: dict[str, int] = {}
    for aid in ability_ids:
        raw = form.get(f"{prefix}{aid}")
        if raw is None or str(raw).strip() in ("", "__NONE__", "__RANDOM__"):
            continue
        try:
            got[aid] = int(str(raw).strip())
        except ValueError:
            continue
    return got or None
