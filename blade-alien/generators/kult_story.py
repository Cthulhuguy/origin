"""Kult: Divinity Lost — Stories Story Generator.

Builds a GM briefing around up to four made/roster PCs, official scenario,
named Tarot five-card readings (Tarot Story Generator), city pressure,
Higher Power shadow, custom notes, Latin American Threats, plus Archons,
Death Angels, Creatures, and Kult Cults dropdowns.

Every prompt includes always-on scenario-construction craft (Ch.10 reminders)
plus veil secrecy; TABLE VOICE / CRITICAL PACING are stamped by finalize_story.
"""

from __future__ import annotations

import json
import random
import re
from typing import Any, Optional, Sequence

from generators import kult_la_threats, kult_lore, kult_scenarios, kult_tarot
from generators.kult import INFLUENCES
from generators.kult_lore import (
    format_creature_dossiers,
    format_cult_dossiers,
    format_higher_power_dossiers,
)
from generators.kult_scenarios import (
    format_pregen_for_prompt,
    format_scenario_for_prompt,
    resolve_pregen,
    resolve_scenario,
)
from generators.kult_story_catalogs import COMPLICATIONS_AND_TWISTS, INCITING_HOOKS
from generators.kult_colombia_catalogs import (
    COLOMBIA_SCENARIOS,
    COLOMBIA_SCENARIOS_101_200,
    COLOMBIA_TWISTS,
)

GAME = "Kult: Divinity Lost"

CITIES = {
    "A coastal megacity nobody sleeps in": (
        "Container ports, night clubs under overpasses, hotels that smell of bleach and perfume. "
        "The Illusion is thick here — until a cry carries over the water."
    ),
    "A highland capital with colonial bones": (
        "Grid streets over older ground. Churches, ministries, markets. "
        "At night the altitude and the past share the same thin air."
    ),
    "A border town that pretends it is only transit": (
        "Motels, warehouses, currency exchanges, people who will not give their real names. "
        "Something older than the fence is using the fence."
    ),
    "A jungle city drowning in rain and neon": (
        "Rivers in the streets, power cuts, saints and satellites. "
        "Gaia presses close; the Illusion sweats."
    ),
    "A forgotten industrial belt outside the postcard": (
        "Factories, rail yards, company clinics, empty lots where children should not play. "
        "Disciples of Hierarchy and Avarice leave paperwork. Other things leave wet footprints."
    ),
    "A university district that collects forbidden theses": (
        "Lecture halls, basement archives, parties that end wrong. "
        "Reason is a favorite bait of the Illusion."
    ),
}

HOOKS = {
    "A disappearance that will not stay closed": (
        "Someone is gone. The official story is clean. The water, the night, or a relative knows better."
    ),
    "A cult wearing a charity's face": (
        "Soup kitchen, wellness brand, diaspora foundation — something feeds behind the logo. "
        "Do not assume Archons or Death Angels until the evidence forces you."
    ),
    "A family secret that woke up": (
        "A Dark Secret stops being private. Someone at the table (or their Relation) is already marked."
    ),
    "A ritual scheduled for a civic holiday": (
        "Parades, fireworks, TV cameras. The calendar is part of the trap."
    ),
    "A survivor who is wrong now": (
        "They lived. They know a name, a song, a street. Helping them may finish someone else's rite."
    ),
    "An Influence that wants a proxy, not a disciple": (
        "An Archon, Death Angel, or Higher Power is leaning on the scene — but the Latin American threat "
        "is not automatically their employee. Decide the heresy carefully."
    ),
}

PRESSURES = {
    "Stability first": "Open with Stability risk, not a fight. Let See Through the Illusion cost something.",
    "Violence late": "Keep Act Under Violence ugly and rare until the seam tears.",
    "Relations as bait": "Use Relations (+0 / +1 / +2) as leverage — the threat knows who they love.",
    "Paper and prisons": "Hierarchy and Law Disciples slow the PCs while the folklore moves.",
}

# Distilled GM craft from Kult: Divinity Lost Ch.10 Constructing a Scenario.
# Always-on reminders for Gemini — not a copyrighted dump; official scenarios still follow Notebook.
SCENARIO_CONSTRUCTION_MARK = "SCENARIO CONSTRUCTION (ALWAYS ON — GM CRAFT)"

SCENARIO_CONSTRUCTION_LINES = [
    "--------------------------------------------------------------------------------",
    SCENARIO_CONSTRUCTION_MARK,
    "--------------------------------------------------------------------------------",
    "Base craft for every Kult story. If an official scenario is locked, its Notebook",
    "briefing is authoritative for plot/spoilers — still use these as how you GM the",
    "table. If Scenario is None / Random custom / from-scratch, build with this checklist.",
    "",
    "CHECKLIST (prep or invent as you go):",
    "1) Concept — one clear idea of what this story is about.",
    "2) Theme — often a Higher Power’s Principle/goals, or conflict between Powers.",
    "3) Setting — time + place that serve mood and theme (city, town, wilds, isolated",
    "   locale, a single building, or a real-world event frame).",
    "4) Backstory — a few sentences on what already happened here; flesh it as you lock",
    "   Archetypes, secrets, and threats (not a novella).",
    "5) Archetypes — pick / honor sheets that fit the concept (violence, investigation,",
    "   social, or supernatural insight). For short sessions, constrain Advantages if needed.",
    "6) Dark Secrets & Disadvantages — weave PC secrets into the backstory so they are",
    "   protagonists, not tourists.",
    "7) Detail — names, looks, Advantages, Relations as the story requires; for short/",
    "   intense play, seed Relations so the cast sticks together.",
    "8) Threats — antagonists tied to backstory and Dark Secrets; note what in the PCs’",
    "   lives they endanger and what each threat wants.",
    "9) Milestones — for key threats, 3–5 steps before the final goal so PCs can discover",
    "   and interfere; threats adjust when blocked. Never write milestones that force PC",
    "   actions — GM never decides what players do.",
    "10) Places & people — sensory notes (impressions, sound, smell, mood); prepare clues",
    "    for investigation scenes; let a Higher Power’s influence warp a threat’s home turf;",
    "    stock NPCs (allies, relatives, clue-givers) with names, behavior, and looks.",
    "11) Ending — know how it can close: threat goal succeeded/stopped; a set time;",
    "    a hard realization; a significant accomplishment; or when prepared threats feel",
    "    fully explored. Do not railroad the path — only frame possible finishes.",
    "",
    "Always prefer Stability, Relations, and See Through the Illusion over dungeon crawls.",
    "",
]

# Dedicated Archons / Death Angels slots (separate from the optional Influence shadow).
ARCHONS = [
    "Binah",
    "Chesed",
    "Chokmah",
    "Geburah",
    "Hod",
    "Kether",
    "Malkuth",
    "Netzach",
    "Tiphareth",
    "Yesod",
]

DEATH_ANGELS = [
    "Chagidiel",
    "Gamaliel",
    "Gamichicoth",
    "Golab",
    "Golachab",
    "Hareb-Serap",
    "Nahemoth",
    "Samael",
    "Sathariel",
    "Thaumiel",
    "Togarini",
]

# Creature categories — trailing ":" marks bold optgroup labels in the UI.
CREATURE_GROUPS: list[tuple[str, list[str]]] = [
    ("Alucinades:", [
        "The Child", "The Semblance", "The Wild Beast", "Amentoraz",
    ]),
    ("Angels:", [
        "BeneiHa’Elohim", "Chayot Ha Kodesh", "Cherubim", "Elohim", "Erelim",
        "Hashmallim", "Ishim", "Malakhim", "Ophanim", "Seraphim",
        "The Angels of the Ashes",
    ]),
    ("Astaroth’s Incarnates:", [
        "The Child with the Lantern", "John the Baptist’s Head", "The Prostitute",
        "The Revolver", "The Wild Beast", "Yes, You Can Dance",
        "The Biomechanical Keepers", "The Black Tree", "Borderliners", "Cairath",
    ]),
    ("The Children of the Underworld:", [
        "Azadaevae", "Beryn", "Famaria", "Hassan al-Nuri", "Judith Schiller",
        "Mirror", "The Others", "Stahlberg", "The Zatars", "Zishan Bangial",
        "The Crazed Dancers", "Damned Legionnaire", "Darthea",
    ]),
    ("Dream Beings:", [
        "The Child Collector", "The Moth Child", "Nachtschreck",
        "The Black-Eyed Children", "The Seamstress", "The Yearning",
    ]),
    ("Dream Wanderers:", [
        "John M.Chivington", "Yōko Sakai",
    ]),
    ("Elysium’s Gods:", [
        "Ašvieniai", "The Eyeless One", "The God of the Highways",
        "The Herald of Violence", "Iaineivša", "The Nightingale of the City",
        "Persephone", "The Slumbering Predator", "The Swap Dealer",
    ]),
    ("The Enlightened:", [
        "Alexandra Errante", "Marlon Bones, Nosferatu", "Gransangthir", "Ichtyria",
    ]),
    ("Inferno’s Clergy:", [
        "Chagidiel’s Clergy", "Gamaliel’s Clergy", "Gamichicoth’s Clergy",
        "Golab’s Clergy", "Hareb-Serap’s Clergy", "Nahemoth’s Clergy",
        "Samael’s Clergy", "Sathariel’s Clergy", "Thaumiel’s Clergy",
        "Togarini’s Clergy", "Iramin-Sul", "Jackals", "Larvae",
    ]),
    ("Libiths:", [
        "The Abomination", "The Doll", "The Domestic Abuser", "Eva Graue",
        "The Lure", "Mancipia",
    ]),
    ("Metropolis’ Survivors:", [
        "Acrotides", "Amenthills", "Azghouls", "Constructors", "Curatorids",
        "Ephoria", "Gynachids", "Kurfagi", "Magistrates", "Tekrons",
        "The Tomb Guardian", "Yeoman – The Lost God", "Nachtkäfer",
    ]),
    ("Nepharites:", [
        "Weaver",
    ]),
    ("People in Metropolis:", [
        "The Entranced", "The Feral", "People of the Shadows", "Phantoms",
        "The Pilgrims of Suffering", "Psyphagoes", "Purgatides",
    ]),
    ("Razides:", [
        "Hafiz Wahidi",
    ]),
    ("The Savage Beasts:", [
        "Crustacz", "Erinyes", "Ferocco", "Jatharna", "Methusa", "Wolven",
    ]),
    ("The Servants of the Archons:", [
        "Eldermensch", "Fallen Angels", "Akrasiel – the Sword of Hod",
        "Lictors", "Harold Knight", "Tiphany Reeder",
    ]),
    ("The Sleepers:", [
        "Civilian", "Gang Member", "Police Officer", "Strigatumulus", "Zeloths",
    ]),
]

KULT_CULTS = [
    "Atlantean Dreams",
    "Black Sails",
    "Coq Rouge",
    "Flakchatters",
    "Guardians of the Labyrinth",
    "The Liljenberg Institute",
    "Prophets of theThird Temple",
    "The Realms of Madmen",
    "The Red Brotherhood",
    "The Sacred Brotherhood",
    "Section",
    "The Sentinel Cults",
    "The Sirens",
    "The Stillwater Collective",
    "UE (Urban Elite)",
    "White Eagle Conglomerate",
]


def _slug(name: str) -> str:
    s = name.strip().lower()
    s = re.sub(r"[^\w]+", "_", s, flags=re.UNICODE)
    return s.strip("_") or "item"


# Flatten creatures: id → {id, label, group}
CREATURES: dict[str, dict[str, str]] = {}
for _group, _names in CREATURE_GROUPS:
    for _name in _names:
        _id = _slug(_name)
        # Disambiguate duplicate labels across groups (e.g. The Wild Beast).
        if _id in CREATURES:
            _id = f"{_slug(_group.rstrip(':'))}__{_id}"
        CREATURES[_id] = {"id": _id, "label": _name, "group": _group}

ARCHON_BY_ID = {_slug(n): n for n in ARCHONS}
DEATH_ANGEL_BY_ID = {_slug(n): n for n in DEATH_ANGELS}
CULT_BY_ID = {_slug(n): n for n in KULT_CULTS}


def _opt(mapping: dict[str, str], val: str | None) -> str:
    keys = list(mapping.keys())
    raw = (val or "").strip()
    if raw in ("__NONE__", "None", "none"):
        return "(none)"
    if raw and raw not in ("", "__RANDOM__") and raw in mapping:
        return raw
    return random.choice(keys)


def _resolve_named(
    val: str | None,
    *,
    by_id: dict[str, str],
    labels: Sequence[str],
) -> Optional[str]:
    """Resolve None / Random / id-or-label into a display name, or None."""
    if not val or val in ("", "__NONE__", "none"):
        return None
    if val == "__RANDOM__":
        return random.choice(list(labels))
    if val in by_id:
        return by_id[val]
    if val in labels:
        return val
    # Accept raw names even if slug mismatch.
    for label in labels:
        if label.lower() == val.lower():
            return label
    return None


def _resolve_creature(val: str | None, *, used: set[str]) -> Optional[dict[str, str]]:
    if not val or val in ("", "__NONE__", "none"):
        return None
    pool = [c for c in CREATURES.values() if c["id"] not in used]
    if not pool:
        pool = list(CREATURES.values())
    if val == "__RANDOM__":
        pick = random.choice(pool)
        used.add(pick["id"])
        return dict(pick)
    if val in CREATURES:
        pick = CREATURES[val]
        used.add(pick["id"])
        return dict(pick)
    for c in CREATURES.values():
        if c["label"].lower() == val.lower():
            used.add(c["id"])
            return dict(c)
    return None


def _char_block(
    conn: Any,
    character_id: str | None,
    table_id: Any,
    *,
    slot: int | None = None,
) -> str:
    if not character_id or character_id in ("", "__NONE__", "__RANDOM__"):
        return ""
    cid = str(character_id).strip()
    # Official scenario pregens (Judgement Caldwells, Seven Sisters agents, …)
    if cid.startswith("pregen:") or resolve_pregen(cid):
        pg = resolve_pregen(cid)
        if pg:
            return format_pregen_for_prompt(pg, slot=slot)
    if not conn:
        return ""
    try:
        row = None
        if table_id:
            row = conn.execute(
                "SELECT id, name, char_type, career, health, stress, sheet, notes "
                "FROM characters WHERE id = ? AND table_id = ?",
                (int(character_id), table_id),
            ).fetchone()
        if not row:
            row = conn.execute(
                "SELECT id, name, char_type, career, health, stress, sheet, notes "
                "FROM characters WHERE id = ?",
                (int(character_id),),
            ).fetchone()
        if not row:
            label = f"PC {slot}" if slot else "PC"
            return f"- {label}: Unnamed Aware. Ask who walks this city."
        sh = row["sheet"] or {}
        if isinstance(sh, str):
            try:
                sh = json.loads(sh)
            except Exception:
                sh = {}
        if not isinstance(sh, dict):
            sh = {}

        def gv(*keys: str, default: str = "—") -> str:
            for k in keys:
                if sh.get(k):
                    return str(sh.get(k))
            return default

        head = (
            f"- MAIN PLAYER CHARACTER {slot} — FROM CHARACTERS ROSTER "
            "(use this sheet; do not invent a different PC):"
            if slot
            else "- FROM CHARACTERS ROSTER (use this sheet; do not invent a different PC):"
        )
        return "\n".join([
            head,
            f"- Name: {row['name']} ({row['char_type'] or 'PC'}) — {row['career'] or 'Aware'}",
            f"  * Stability: {row['stress'] or gv('Stability', default='Composed')} | "
            f"Wounds: {row['health'] or gv('health', default='Unwounded')}",
            f"  * Occupation: {gv('occupation', 'Occupation')}",
            f"  * Dark Secrets: {gv('dark_secrets', 'Dark Secrets')[:500]}",
            f"  * Disadvantages: {gv('disadvantages', 'Disadvantages')[:400]}",
            f"  * Advantages: {gv('advantages', 'Advantages')[:400]}",
            f"  * Appearance: {gv('appearance', 'Appearance')[:300]}",
            f"  * Notes: {(row['notes'] or '')[:800]}",
        ])
    except Exception:
        label = f"PC {slot}" if slot else "PC"
        return f"- {label}: Use the Kult sheet at the table."


def _chars_block(
    conn: Any,
    character_ids: Sequence[Optional[str]] | None,
    table_id: Any,
) -> str:
    """Stamp every selected made character / scenario pregen into the briefing as main PCs."""
    ids: list[str] = []
    seen: set[str] = set()
    for raw in character_ids or []:
        cid = (raw or "").strip()
        if not cid or cid in ("", "__NONE__", "__RANDOM__"):
            continue
        if cid in seen:
            continue
        seen.add(cid)
        ids.append(cid)
    if not ids:
        return (
            "- No Characters-page PCs or scenario pregens selected. Use the sheets at the table. "
            "Do not invent different Archetypes, Dark Secrets, or Advantages."
        )
    blocks = [
        block
        for i, cid in enumerate(ids, start=1)
        if (block := _char_block(conn, cid, table_id, slot=i))
    ]
    if not blocks:
        return (
            "- No Characters-page PCs or scenario pregens selected. Use the sheets at the table. "
            "Do not invent different Archetypes, Dark Secrets, or Advantages."
        )
    return "\n\n".join(blocks)

def public_lists() -> dict[str, Any]:
    lists = kult_la_threats.public_lists()
    scen_lists = kult_scenarios.public_scenario_lists()
    return {
        **lists,
        "cities": list(CITIES.keys()),
        "hooks": list(HOOKS.keys()),
        "pressures": list(PRESSURES.keys()),
        "influences": list(INFLUENCES.keys()),
        **scen_lists,
        "archons": list(ARCHONS),
        "archon_options": [{"id": _slug(n), "label": n} for n in ARCHONS],
        "death_angels": list(DEATH_ANGELS),
        "death_angel_options": [{"id": _slug(n), "label": n} for n in DEATH_ANGELS],
        "creature_groups": [
            {
                "label": group,
                "items": [c for c in CREATURES.values() if c["group"] == group],
            }
            for group, _names in CREATURE_GROUPS
        ],
        "kult_cults": list(KULT_CULTS),
        "kult_cult_options": [{"id": _slug(n), "label": n} for n in KULT_CULTS],
        "inciting_hooks": list(INCITING_HOOKS),
        "complications_and_twists": list(COMPLICATIONS_AND_TWISTS),
        "colombia_scenarios": list(COLOMBIA_SCENARIOS),
        "colombia_scenarios_101_200": list(COLOMBIA_SCENARIOS_101_200),
        "colombia_twists": list(COLOMBIA_TWISTS),
    }


def _opt_list(options: list, val: str | None, *, allow_none: bool = False) -> str | None:
    """Resolve Random / None / exact pick from a flat list of strings."""
    raw = (val or "").strip()
    if raw in ("__NONE__", "None", "none"):
        return None
    if raw and raw not in ("", "__RANDOM__"):
        if raw in options:
            return raw
        for row in options:
            if row.lower() == raw.lower():
                return row
        return raw
    return random.choice(list(options))


def generate_kult_story(
    *,
    character_id: str | None = None,
    character_id_1: str | None = None,
    character_id_2: str | None = None,
    character_id_3: str | None = None,
    character_id_4: str | None = None,
    character_id_5: str | None = None,
    character_choices: Sequence[Optional[str]] | None = None,
    scenario_id: str | None = None,
    city: str | None = None,
    hook: str | None = None,
    pressure: str | None = None,
    influence: str | None = None,
    custom_scenario: str | None = None,
    threat_choices: Sequence[Optional[str]] | None = None,
    threat_1: str | None = None,
    threat_2: str | None = None,
    threat_3: str | None = None,
    threat_4: str | None = None,
    archon_choices: Sequence[Optional[str]] | None = None,
    archon_1: str | None = None,
    archon_2: str | None = None,
    death_angel_choices: Sequence[Optional[str]] | None = None,
    death_angel_1: str | None = None,
    death_angel_2: str | None = None,
    death_angel_3: str | None = None,
    death_angel_4: str | None = None,
    creature_choices: Sequence[Optional[str]] | None = None,
    creature_1: str | None = None,
    creature_2: str | None = None,
    cult_choices: Sequence[Optional[str]] | None = None,
    kult_cult_1: str | None = None,
    kult_cult_2: str | None = None,
    tarot_reading_id: str | None = None,
    conn: Any = None,
    table_id: Any = None,
    inciting_hook: str | None = None,
    complication_twist: str | None = None,
    colombia_scenario: str | None = None,
    colombia_scenario_101_200: str | None = None,
    colombia_twist: str | None = None,
) -> dict[str, Any]:
    ci = _opt(CITIES, city)
    hk = _opt(HOOKS, hook)
    pr = _opt(PRESSURES, pressure)
    extra = (custom_scenario or "").strip()
    # Prefer explicit multi-slot list; fall back to character_id_1..5 / legacy character_id.
    if character_choices is not None:
        char_ids = list(character_choices)
    else:
        char_ids = [
            character_id_1 or character_id,
            character_id_2,
            character_id_3,
            character_id_4,
            character_id_5,
        ]
    char_txt = _chars_block(conn, char_ids, table_id)
    scen = resolve_scenario(scenario_id)
    tarot_row = kult_tarot.get_saved_reading(conn, tarot_reading_id)
    tarot_block = (
        kult_tarot.format_reading_for_prompt(tarot_row) if tarot_row else ""
    )

    choices = list(threat_choices) if threat_choices is not None else [
        threat_1, threat_2, threat_3, threat_4,
    ]
    resolved = kult_la_threats.resolve_threats(choices)
    threat_block = kult_la_threats.format_threats_for_prompt(resolved)

    archon_vals = list(archon_choices) if archon_choices is not None else [archon_1, archon_2]
    archons_resolved = [
        name for name in (
            _resolve_named(v, by_id=ARCHON_BY_ID, labels=ARCHONS) for v in archon_vals
        ) if name
    ]

    da_vals = list(death_angel_choices) if death_angel_choices is not None else [
        death_angel_1, death_angel_2, death_angel_3, death_angel_4,
    ]
    death_angels_resolved = [
        name for name in (
            _resolve_named(v, by_id=DEATH_ANGEL_BY_ID, labels=DEATH_ANGELS) for v in da_vals
        ) if name
    ]

    creature_vals = list(creature_choices) if creature_choices is not None else [
        creature_1, creature_2,
    ]
    used_creatures: set[str] = set()
    creatures_resolved = [
        c for c in (_resolve_creature(v, used=used_creatures) for v in creature_vals) if c
    ]

    cult_vals = list(cult_choices) if cult_choices is not None else [kult_cult_1, kult_cult_2]
    cults_resolved = [
        name for name in (
            _resolve_named(v, by_id=CULT_BY_ID, labels=KULT_CULTS) for v in cult_vals
        ) if name
    ]

    inf_line = "None selected — do not invent an Archon/Death Angel leash for the folklore."
    if influence and influence not in ("", "__NONE__", "none"):
        if influence == "__RANDOM__":
            inf_name = random.choice(list(INFLUENCES))
        else:
            inf_name = influence if influence in INFLUENCES else None
        if inf_name:
            dossier = INFLUENCES[inf_name].rstrip(". ")
            inf_line = (
                f"{inf_name} — {dossier}. "
                "Optional shadow only. Latin American Threats are not Disciples by default; "
                "binding one to an Influence is campaign heresy, not folklore canon."
            )

    threat_names = ", ".join(t["label"] for t in resolved) if resolved else "no folklore threat locked"
    if scen:
        title = f"Kult — {scen['title']}"
    elif tarot_row:
        title = f"Kult Tarot — {tarot_row.get('name') or 'Reading'}"
    elif resolved:
        title = f"Kult — {resolved[0]['label']}"
    elif archons_resolved:
        title = f"Kult — {archons_resolved[0]}"
    elif death_angels_resolved:
        title = f"Kult — {death_angels_resolved[0]}"
    elif creatures_resolved:
        title = f"Kult — {creatures_resolved[0]['label']}"
    elif cults_resolved:
        title = f"Kult — {cults_resolved[0]}"
    else:
        title = f"Kult — {hk}"

    archon_dossier_lines = format_higher_power_dossiers(
        archons_resolved, kind="archon"
    )
    da_dossier_lines = format_higher_power_dossiers(
        death_angels_resolved, kind="death_angel"
    )
    creature_dossier_lines = format_creature_dossiers(creatures_resolved)
    cult_dossier_lines = format_cult_dossiers(cults_resolved)

    lines = [
        "================================================================================",
        "KULT: DIVINITY LOST — MASTER GAME MASTER (GEMINI) STORY BRIEFING",
        "================================================================================",
        "",
        "You are Gemini, Game Master for Kult: Divinity Lost. I am the player / table.",
        "Write modern occult horror. The Illusion holds until it tears. Prefer Stability,",
        "Relations, and See Through the Illusion over dungeon crawls.",
        "PCs are Aware (or Sleepers waking). Do not invent contradicting lore for the threats.",
        "",
        "CORE MOVES (reminders): Keep It Together, See Through the Illusion, Act Under Pressure,",
        "Engage in Combat / Act Under Violence, Influence Other, Read a Person, Investigate,",
        "Avoid Harm. Misses trigger GM Moves. Serious wounds then critical. Stability tracks the mind.",
        "",
        "--------------------------------------------------------------------------------",
        "HIGHER ENTITIES — VEIL SECRECY (ALWAYS ON — GM ONLY)",
        "--------------------------------------------------------------------------------",
        "Archons, Death Angels, and other higher entities are not to be revealed so easily —",
        "often not at all. Any Archon / Death Angel / Influence / Higher Power named in this",
        "briefing is GM-facing manipulation context only: it exists so you understand how",
        "those forces shape and pull the player's world behind the Illusion. Do not dump",
        "their names, titles, cosmology, or true nature into narration, NPC dialogue, or",
        "opening scenes. Prefer ordinary faces, symptoms, disciples, clergy, lures, and",
        "paperwork. Reveal a Principle only if the player has clearly earned that tear —",
        "and even then, hold back; most tables never see the Principle itself.",
        "",
        "Rules and definitions for Archons, Death Angels, and higher entities live in the",
        "Notebook sources provided. Those sources are authoritative. If you do not know a",
        "rule, definition, or lore detail, ASK the user — never invent Kult rules,",
        "Principles, Disciples, or cosmology.",
        "",
        *SCENARIO_CONSTRUCTION_LINES,
        "--------------------------------------------------------------------------------",
        "MAIN PLAYER CHARACTERS (made / roster PCs and/or official scenario pregens):",
        "--------------------------------------------------------------------------------",
        char_txt,
        "",
    ]
    if scen:
        lines.extend([
            "--------------------------------------------------------------------------------",
            "OFFICIAL SCENARIO (GM EYES ONLY — title + briefing; do not paste full copyrighted text):",
            "--------------------------------------------------------------------------------",
            format_scenario_for_prompt(scen),
            "",
            "Spoilers stay GM-side. Reveal truths through investigation, Stability hits, and",
            "See Through the Illusion — never dump the synopsis at the table.",
            "",
        ])
    if tarot_block:
        lines.extend([
            "--------------------------------------------------------------------------------",
            "TAROT STORY GENERATOR — NAMED FIVE-CARD READING (USE EVERY CARD)",
            "--------------------------------------------------------------------------------",
            "A saved Kult Tarot five-card star reading is locked for this session.",
            "Treat it as primary story fuel alongside Made Characters / Official Scenario.",
            "Do not invent different cards or ignore the template questions.",
            "",
            tarot_block,
            "",
        ])

    catalog_hook = _opt_list(INCITING_HOOKS, inciting_hook, allow_none=True)
    catalog_twist = _opt_list(COMPLICATIONS_AND_TWISTS, complication_twist, allow_none=True)
    catalog_colombia = _opt_list(COLOMBIA_SCENARIOS, colombia_scenario, allow_none=True)
    catalog_colombia_101 = _opt_list(
        COLOMBIA_SCENARIOS_101_200, colombia_scenario_101_200, allow_none=True
    )
    catalog_colombia_twist = _opt_list(COLOMBIA_TWISTS, colombia_twist, allow_none=True)
    if catalog_hook:
        lines.extend([
            "--------------------------------------------------------------------------------",
            "INCITING HOOKS & SCENARIOS (CASE SEED):",
            "--------------------------------------------------------------------------------",
            catalog_hook,
            "Use this as the cold open / mission seed that brings the Aware into play.",
            "",
        ])
    if catalog_twist:
        lines.extend([
            "--------------------------------------------------------------------------------",
            "COMPLICATIONS & TWISTS (LOCKED — GM KNOWLEDGE):",
            "--------------------------------------------------------------------------------",
            catalog_twist,
            "Hold this twist as unrevealed GM knowledge. Spring it when earned —",
            "never dump it in the opening paragraph or first reply.",
            "",
        ])
    if catalog_colombia:
        lines.extend([
            "--------------------------------------------------------------------------------",
            "SCENARIOS (COLOMBIA) — CASE SEED:",
            "--------------------------------------------------------------------------------",
            catalog_colombia,
            "Use this as the cold open / mission seed rooted in Bogotá, Cartagena, or Medellín.",
            "",
        ])
    if catalog_colombia_101:
        lines.extend([
            "--------------------------------------------------------------------------------",
            "SCENARIOS 101–200 (COLOMBIA) — CASE SEED:",
            "--------------------------------------------------------------------------------",
            catalog_colombia_101,
            "Use this as an additional cold open / mission seed rooted in Colombia.",
            "",
        ])
    if catalog_colombia_twist:
        lines.extend([
            "--------------------------------------------------------------------------------",
            "COMPLICATIONS & TWISTS (COLOMBIA) (LOCKED — GM KNOWLEDGE):",
            "--------------------------------------------------------------------------------",
            catalog_colombia_twist,
            "Hold this twist as unrevealed GM knowledge. Spring it when earned —",
            "never dump it in the opening paragraph or first reply.",
            "",
        ])

    if extra:
        lines.extend([
            "--------------------------------------------------------------------------------",
            "PLAYER-ADDED SCENARIO TEXT (weave in; do not override agency):",
            "--------------------------------------------------------------------------------",
            extra,
            "",
        ])
    lines.extend([
        "================================================================================",
        "STORY BLUEPRINT",
        "================================================================================",
        "",
        "**1. CITY / SEAM**",
        f"**Place:** {ci}. {CITIES.get(ci, '(none)')}",
        "Open in a place that looks ordinary. Smell, sound, paperwork, neon. Then one wrong detail.",
        "If an official scenario is locked above, prefer its setting over a random city seam.",
        "",
        "**2. HOOK**",
        f"**Pressure:** {hk}. {HOOKS.get(hk, '(none)')}",
        "Give the hook in the first scene the PCs can touch — a call, a body, a Relation, a news clip.",
        "If an official scenario is locked, weave this pressure into that scenario’s opening beat.",
        "",
        "**3. TABLE PRESSURE**",
        f"**Emphasis:** {pr}. {PRESSURES.get(pr, '(none)')}",
        "",
        "**4. OPTIONAL INFLUENCE SHADOW**",
        inf_line,
        "",
        "**5. ARCHONS**",
        *archon_dossier_lines,
        "",
        "**6. DEATH ANGELS**",
        *da_dossier_lines,
        "",
        "**7. CREATURES**",
        *creature_dossier_lines,
        "",
        "**8. KULT CULTS**",
        *cult_dossier_lines,
        "",
        "**9. LATIN AMERICAN THREATS**",
        f"Locked for this session: {threat_names}.",
        "Use the sheet blocks below as living tears in Gaia / the Illusion. Prefer wounds, GM moves,",
        "and 'to end it' over inventing softer stats or Archon payrolls.",
        "",
        threat_block,
        "",
        "================================================================================",
        "BEGIN:",
        "================================================================================",
    ])
    if scen:
        lines.extend([
            f"Open on the first beat of {scen['title']}. The ordinary world still holds.",
            f"Tagline in mind: {scen.get('tagline', '')}",
        ])
    else:
        lines.extend([
            "Night in the city. The ordinary world still holds.",
            f"Somewhere nearby: {threat_names}.",
        ])
    lines.extend([
        "Describe only what they can see, hear, smell, and feel.",
        "Then ask: What do you do?",
    ])
    built = {
        "game": GAME,
        "title": title,
        "text": "\n".join(lines),
        "scenario": (
            {"id": scen["id"], "title": scen["title"], "tagline": scen.get("tagline", "")}
            if scen else None
        ),
        "tarot_reading": (
            {
                "id": tarot_row["id"],
                "name": tarot_row.get("name"),
                "template_id": tarot_row.get("template_id"),
                "template_name": tarot_row.get("template_name"),
            }
            if tarot_row
            else None
        ),
        "la_threats": [{"id": t["id"], "label": t["label"]} for t in resolved],
        "archons": list(archons_resolved),
        "death_angels": list(death_angels_resolved),
        "creatures": [{"id": c["id"], "label": c["label"], "group": c["group"]} for c in creatures_resolved],
        "kult_cults": list(cults_resolved),
        "inciting_hook": catalog_hook,
        "complication_twist": catalog_twist,
        "colombia_scenario": catalog_colombia,
        "colombia_scenario_101_200": catalog_colombia_101,
        "colombia_twist": catalog_colombia_twist,
    }
    return built
