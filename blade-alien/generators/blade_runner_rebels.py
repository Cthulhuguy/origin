"""Blade Runner RPG — Replicant Rebellion rebel character creator."""

from __future__ import annotations

import math
import random
from typing import Any

from generators.blade_runner import (
    ATTRS,
    DIE_SIZE,
    RANK,
    SKILLS,
    can_increase,
    increase,
    replicant_code,
)

# Origin packages (Rebel Creator D6 table).
ORIGINS: dict[str, dict[str, Any]] = {
    "Human": {
        "attrs": 2,
        "skills": 12,
        "specialties": 2,
        "chinyen": 1,
        "health_mod": 0,
        "resolve_mod": 0,
        "force_str_agi": False,
        "label": "Human",
        "nature": "Human",
        "roll": (1, 2),
    },
    "N-8 Replicant": {
        "attrs": 4,
        "skills": 10,
        "specialties": 1,
        "chinyen": -2,
        "health_mod": 1,
        "resolve_mod": -1,
        "force_str_agi": True,
        "label": "N-8 Replicant",
        "nature": "Replicant",
        "roll": (3, 4),
    },
    "N-9 Replicant": {
        "attrs": 5,
        "skills": 8,
        "specialties": 0,
        "chinyen": -1,
        "health_mod": 2,
        "resolve_mod": -2,
        "force_str_agi": True,
        "label": "N-9 Replicant",
        "nature": "Replicant",
        "roll": (5, 6),
    },
}

HUMAN_ARCHETYPE_TABLE = [
    "Doctor",
    "Doctor",
    "Powderkeg",
    "Powderkeg",
    "Powerbroker",
    "Powerbroker",
    "Street Rat",
    "Street Rat",
    "Tank",
    "Tank",
]
REPLICANT_ARCHETYPE_TABLE = [
    "Powderkeg",
    "Powderkeg",
    "Powerbroker",
    "Powerbroker",
    "Siren",
    "Siren",
    "Street Rat",
    "Street Rat",
    "Tank",
    "Tank",
]

COVER_OCCUPATIONS: dict[str, list[str]] = {
    "Blue Collar": [
        "Construction",
        "Janitor",
        "Factory",
        "Bus driver",
        "Beauty salon",
        "Mail carrier",
        "Electrician",
        "Protein farmer",
    ],
    "Corporate": [
        "Executive",
        "Assistant",
        "Mailroom",
        "Lawyer",
        "Receptionist",
        "Publicist",
        "Middle manager",
        "Accountant",
    ],
    "Crime": [
        "Smuggler",
        "Drug mule",
        "Bookie",
        "Syndicate",
        "Hitman",
        "Thief",
        "Sex club",
        "Gambling ring",
    ],
    "Entertainment": [
        "Artist",
        "Writer",
        "Actor",
        "Dancer",
        "Singer",
        "Comedian",
        "Photographer",
        "Journalist",
    ],
    "Science & Tech": [
        "Bioengineer",
        "Scholar",
        "Pharmacist",
        "Technician",
        "Nurse",
        "Paramedic",
        "Teacher",
        "Programmer",
    ],
    "Security": [
        "Bouncer",
        "Bodyguard",
        "Mall cop",
        "Mercenary",
        "Courthouse bailiff",
        "Security guard",
        "LAPD officer",
        "LAX security",
    ],
    "Street": [
        "Panhandler",
        "Street food",
        "Hustler",
        "Tuk tuk driver",
        "Street performer",
        "Newsstand",
        "Bartender",
        "Waiter",
    ],
    "Other": [
        "Art dealer",
        "Dropout",
        "Clerk",
        "Librarian",
        "Caregiver",
        "Interpreter",
        "Kid",
        "Private investigator",
    ],
}

COVER_WHEN = [
    "Full-time",
    "Part-time",
    "Regular shifts every week",
    "Night shift",
    "Graveyard shift",
    "Weekends only",
    "Irregular shifts",
    "On my own time and terms",
    "Whenever they call",
    "Currently on suspension",
    "I am the boss",
    "I answer to no one",
]

COVER_PROFILE = [
    "No one notices when I'm gone",
    "No one notices when I'm there",
    "A cubicle monkey",
    "Soldier bee",
    "Independent",
    "Shit breaks when I'm gone",
    "Office gossip topic",
    "Aloof",
    "Supervisor watches like a hawk",
    "Some may notice when I'm gone",
    "This is my found family",
    "This is a living nightmare",
]

REL_WHO = [
    "Parent",
    "Sibling",
    "Child",
    "Spouse",
    "Romantic partner",
    "Old friend",
    "Mentor",
    "Neighbor",
    "Coworker",
    "Pet",
    "Ex",
    "Handler contact",
]
REL_LIKE = [
    "Loving",
    "Passionate",
    "Protective",
    "Codependent",
    "Distant",
    "Complicated",
    "Secretive",
    "Fiercely loyal",
    "Toxic",
    "Playful",
    "Transactional",
    "Desperate",
]
REL_NOW = [
    "They have no idea you are a Rebel.",
    "They suspect something, but keep quiet.",
    "They are entangled in your cover somehow.",
    "They need you more than the cause does, most days.",
    "They are a pressure point the RDU could exploit.",
    "You would burn a safehouse for them.",
    "They live in a Hot Zone you keep circling.",
    "They think you are still the person from before.",
    "They are the reason you joined the Underground.",
    "They are the reason you almost quit.",
    "They work somewhere that overlaps your missions.",
    "They do not know how close to retirement you really are.",
]
REL_NAMES = [
    "Mara",
    "Jin",
    "Sol",
    "Ivy",
    "Kade",
    "Noor",
    "Reed",
    "Sable",
    "Theo",
    "Vesper",
    "Yuri",
    "Ash",
]
REL_KNOWS = ["No", "Yes"]


def _pick_rel(options: list[str], val: str | None) -> str:
    raw = (val or "").strip()
    if raw and raw not in ("", "__RANDOM__", "__NONE__", "None", "none"):
        if raw in options:
            return raw
        for row in options:
            if row.lower() == raw.lower():
                return row
        return raw
    return random.choice(options)


def build_rebel_relationship(
    *,
    who_val: str | None = None,
    like_val: str | None = None,
    now_val: str | None = None,
    name_val: str | None = None,
    knows_val: str | None = None,
) -> dict[str, str]:
    who = _pick_rel(list(REL_WHO), who_val)
    like = _pick_rel(list(REL_LIKE), like_val)
    now = _pick_rel(list(REL_NOW), now_val)
    name = _pick_rel(list(REL_NAMES), name_val)
    knows_raw = (knows_val or "").strip()
    if knows_raw in ("", "__RANDOM__", "__NONE__", "None", "none"):
        # D12 table: 1–8 No, 9–12 Yes
        knows = "No" if d(12) <= 8 else "Yes"
    elif knows_raw.lower() in ("yes", "y", "true", "1"):
        knows = "Yes"
    elif knows_raw.lower() in ("no", "n", "false", "0"):
        knows = "No"
    else:
        knows = _pick_rel(list(REL_KNOWS), knows_raw)
    summary = (
        f"{name} ({who}; {like.lower()}). {now} "
        f"Knows about the Underground: {knows}."
    )
    return {
        "name": name,
        "who": who,
        "like": like,
        "now": now,
        "knows": knows,
        "summary": summary,
    }

SIGNATURE = [
    "A faded photograph of a family that may or may not be real",
    "A cracked origami crane folded from an LAPD citation",
    "A mismatched pair of earrings — one yours, one theirs",
    "A cigarette case engraved with a Wallace serial number",
    "A child's drawing of a Spinner that never comes",
    "A vial of rainwater labeled with a date",
    "A brass key that opens nothing you have found yet",
    "A dog-eared paperback of Do Androids Dream…",
    "A broken Nexus eye that still glows faintly",
    "A wedding band too small for your finger",
    "A metro token from a line that no longer runs",
    "A handwritten list of names, half crossed out",
]

REBEL_ARCHETYPES: dict[str, dict[str, Any]] = {
    "Doctor": {
        "key": "Intelligence",
        "skills": ["Observation", "Medical Aid", "Tech"],
        "chinyen": 10,
        "human": True,
        "replicant": False,
        "covers": ["Blue Collar", "Corporate", "Science & Tech"],
        "specialties": ["Counselor", "Hidden Stash", "Scientist"],
        "gear": [
            ["Instant Fix (D6 doses)", "Optical Scanner", "Pepper Spray"],
            ["Surgeon's Field Kit", "Two-Way Radio Transceiver", "Automatic Knife"],
            ["Glue Medical Adhesive (D6 doses)", "Emergency Beacon", "9 mm Semi-Automatic Compact"],
        ],
        "homes": [
            "A monthly lease on the corner stall in the back of your favorite 24-hour uplink café in Sector 5.",
            "121st floor suite in the Garvey megacomplex overlooking DNA Row in Sector 4.",
            "You have twelve different registered addresses and aliases. None of them lead to the off-grid bunker in the Warehouse District (Sector 12) you call home.",
        ],
        "looks": [
            "At the end of days, you will die in an oxford shirt, stiff pressed and tucked in just right.",
            "You speak only in code and obscure pop cultural references.",
            "You got those face tattoos to guarantee that you never work in a respectable workplace again.",
        ],
        "names": ["Zev Planka", "Rowan Avery", "Ellis Mazu"],
    },
    "Powderkeg": {
        "key": "Agility",
        "skills": ["Firearms", "Tech", "Manipulation"],
        "chinyen": 8,
        "human": True,
        "replicant": True,
        "covers": ["Crime", "Street", "Other"],
        "specialties": ["Double Cover", "Friends in Low Places", "Hip Flask"],
        "gear": [
            ["EMP Harpoon Gun", ".357 Subcompact", "D6 Grenades"],
            ["Tri-Barreled Shotgun Pistol", "D6 Flash-Bang Grenades", "Instant Fix (D6 doses)"],
            ["Insight 9 mm Submachine Gun", "Explosive (Blast Power A)", "Soviet Happy (D6 doses)"],
        ],
        "homes": [
            "You have absolutely no idea who lives here. Or when they're coming back. But their wine cellar is to die for.",
            "The back seat of whichever car wasn't locked last night. Or was. It's hard to remember before the fire.",
            "On the dance floor anywhere there's an open bar and loose security.",
        ],
        "looks": [
            "You are a rock opera. Glamorous, cacophonous, and likely incriminating someday if anyone nearby decides to run for office.",
            "A panda with chainsaws for hands. Or at least that's what you see in the mirror.",
            "You brush your teeth with Adderall and instant coffee.",
        ],
        "names": ["Irony", "Nom Nom", "Nostradamus"],
    },
    "Powerbroker": {
        "key": "Empathy",
        "skills": ["Connections", "Insight", "Manipulation"],
        "chinyen": 12,
        "human": True,
        "replicant": True,
        "covers": ["Corporate", "Entertainment", "Science & Tech"],
        "specialties": ["Cashflow", "Kickbacks", "People Person"],
        "gear": [
            ["Civilian Ground Car", "Personal Driver", ".357 Subcompact"],
            ["Spinner Squad Transport", "Personal Driver", "Automatic Knife"],
            ["Spinner Carrier", "Personal Driver", "Pepper Spray"],
        ],
        "homes": [
            "A Central District suite right across the street from City Hall in Sector 5, so that the Mayor can see you through his window.",
            "A 20,000 square-foot gated compound in the Santa Barbara islands.",
            "A private loft atop Paradise Evolution, the hottest club in the Red Light District in Sector 1. You do own it, after all.",
        ],
        "looks": [
            "The genetic result of smart, successful people breeding with attractive, manipulative people since the beginning of time.",
            "A bull who prides itself as a connoisseur of china shops.",
            "A solar eclipse in a smart designer suit.",
        ],
        "names": ["Taylor Vaughan", "Nova Kai", "Arbor Cavendish"],
    },
    "Siren": {
        "key": "Empathy",
        "skills": ["Hand-To-Hand", "Mobility", "Manipulation"],
        "chinyen": 8,
        "human": False,
        "replicant": True,
        "covers": ["Crime", "Entertainment", "Street"],
        "specialties": ["Controlled", "Martial Arts", "Shadow"],
        "gear": [
            ["TC N6MAA10816 Blaster", "Ocular Implant"],
            ["9 mm Semi-Automatic Compact", "Prosthetic Arm"],
            ["Automatic Knife", "Synaptic Implants"],
        ],
        "homes": [
            "An unlisted room in Bibi's Bar's VIP section in Sector 5.",
            "Dressing Room 4 in the Snake Pit in Sector 1, second cot along the back wall.",
            "You are the property of Sun Xu Zhao, Shaw Financial's General Counsel, who lives in Suite AA of the Metropolitan luxury hotel in the Financial District in Sector 9.",
        ],
        "looks": [
            "A whirling vortex of chaos and curls.",
            "A killer strutting down a catwalk, smiling for the camera.",
            "A beautiful wedding cake left out in the rain.",
        ],
        "names": ["Amanita", "Singe", "Malady"],
    },
    "Street Rat": {
        "key": "Agility",
        "skills": ["Stealth", "Observation", "Connections"],
        "chinyen": 6,
        "human": True,
        "replicant": True,
        "covers": ["Crime", "Street", "Other"],
        "specialties": ["Friends in Low Places", "Gutter Rat", "Shadow"],
        "gear": [
            ["Pepper Spray", "Glue Medical Adhesive (D6 doses)"],
            ["Automatic Knife", "Instant Fix (D6 doses)"],
            [".357 Subcompact", "Soviet Happy (D6 doses)"],
        ],
        "homes": [
            "West stairwell of a Sector 5 megacomplex with your mom and two younger brothers.",
            "Hysteria Hall in Sector 2. Why even pretend you live anywhere else?",
            "Metrorail, car 7 on the B Line westbound.",
        ],
        "looks": [
            "You've worn the same trenchcoat since you were 16. You took it from a Blade Runner that tried to shoot you in the back. It's your most prized possession, and they'll pry it from your dead body, just like you did his.",
            "$1 T-shirt. $2 jeans. $500 sneakers.",
            "Gleaming eyes, a gas mask, and a smirk they'll never see.",
        ],
        "names": ["Mouse", "Csil", "Danzo"],
    },
    "Tank": {
        "key": "Strength",
        "skills": ["Force", "Hand-To-Hand", "Firearms"],
        "chinyen": 6,
        "human": True,
        "replicant": True,
        "covers": ["Blue Collar", "Crime", "Security"],
        "specialties": ["Killer", "Martial Arts", "Tough"],
        "gear": [
            ["Tri-Barreled Shotgun Pistol", "Insight 9 mm Submachine Gun"],
            ["PK-D M1887 20 Gauge", "Undershirt Armor (Armor rating C)"],
            [".50 Caliber Hail Mary", ".357 Magnum"],
        ],
        "homes": [
            "Redlands protein farm out in the Energy Empire.",
            "The bar counter at Early Q's in Sector 1. When you're not checking IDs at the door, that is.",
            "An utter shit heap near Retirement Row in Sector 9, and a damn miracle it's still standing. Then again, takes one to know one.",
        ],
        "looks": [
            "What? I got blood on my face or somethin'?",
            "Barely suppressed rage in a fitted tank top.",
            "A vengeance golem held together with cheap booze, bubblegum, and the wrath of a god.",
        ],
        "names": ["Burke Breslin", "Gibbor Valdis", "Tennessee Soon"],
    },
}


def d(sides: int) -> int:
    return random.randint(1, sides)


def roll_origin() -> str:
    n = d(6)
    for key, row in ORIGINS.items():
        lo, hi = row["roll"]
        if lo <= n <= hi:
            return key
    return "Human"


def pick_archetype(origin_key: str, wanted: str | None) -> str:
    origin = ORIGINS[origin_key]
    human = origin["nature"] == "Human"
    if wanted in REBEL_ARCHETYPES:
        row = REBEL_ARCHETYPES[wanted]
        if human and not row["human"]:
            return random.choice([a for a, r in REBEL_ARCHETYPES.items() if r["human"]])
        if not human and not row["replicant"]:
            return random.choice([a for a, r in REBEL_ARCHETYPES.items() if r["replicant"]])
        return wanted
    table = HUMAN_ARCHETYPE_TABLE if human else REPLICANT_ARCHETYPE_TABLE
    return table[d(10) - 1]


def spend_rebel_attributes(
    key: str,
    n: int,
    *,
    force_str_agi: bool,
    dump: bool,
) -> dict[str, str]:
    attrs = {a: "C" for a in ATTRS}
    if dump:
        dump_from = [a for a in ATTRS if a != key]
        random.shuffle(dump_from)
        attrs[dump_from[0]] = "D"
        n += 1

    spent_str_agi = 0
    while RANK.index(attrs[key]) < 2 and n:
        attrs[key] = increase(attrs[key])
        n -= 1
        if key in ("Strength", "Agility"):
            spent_str_agi += 1

    if force_str_agi and spent_str_agi == 0 and n:
        targets = [a for a in ("Strength", "Agility") if can_increase(attrs[a])]
        if targets:
            pick = random.choice(targets)
            attrs[pick] = increase(attrs[pick])
            n -= 1
            spent_str_agi += 1

    while n:
        choices = [a for a in ATTRS if can_increase(attrs[a])]
        if not choices:
            break
        if force_str_agi and spent_str_agi == 0:
            forced = [a for a in ("Strength", "Agility") if a in choices]
            if forced:
                choices = forced
        weighted: list[str] = []
        for a in choices:
            weighted.append(a)
            if a == key:
                weighted.append(a)
        pick = random.choice(weighted)
        attrs[pick] = increase(attrs[pick])
        n -= 1
        if pick in ("Strength", "Agility"):
            spent_str_agi += 1
    return attrs


def spend_skills(key_skills: list[str], n: int) -> dict[str, str]:
    skills = {s: "D" for s in SKILLS}
    for skill in key_skills:
        if n <= 0:
            break
        skills[skill] = increase(skills[skill])
        n -= 1
    while n:
        keys_open = [s for s in key_skills if can_increase(skills[s])]
        others = [s for s in SKILLS if s not in key_skills and can_increase(skills[s])]
        pool = keys_open * 3 + others
        if not pool:
            break
        pick = random.choice(pool)
        skills[pick] = increase(skills[pick])
        n -= 1
    return skills


def health_resolve(attrs: dict[str, str], origin: dict[str, Any]) -> tuple[int, int]:
    health = math.ceil((DIE_SIZE[attrs["Strength"]] + DIE_SIZE[attrs["Agility"]]) / 4)
    resolve = math.ceil((DIE_SIZE[attrs["Intelligence"]] + DIE_SIZE[attrs["Empathy"]]) / 4)
    health += int(origin["health_mod"])
    resolve += int(origin["resolve_mod"])
    return max(1, health), max(1, resolve)


def roll_cover(cover_types: list[str]) -> dict[str, str]:
    cover_type = random.choice(cover_types)
    jobs = COVER_OCCUPATIONS.get(cover_type, COVER_OCCUPATIONS["Other"])
    occupation = jobs[d(8) - 1]
    when = COVER_WHEN[d(12) - 1]
    profile = COVER_PROFILE[d(12) - 1]
    return {
        "type": cover_type,
        "occupation": occupation,
        "when": when,
        "profile": profile,
        "status": "Secure",
        "summary": f"{cover_type} — {occupation}; {when}; {profile}. Cover status: Secure.",
    }


def generate_rebel(
    *,
    origin: str | None = None,
    archetype_name: str | None = None,
    char_type: str = "PC",
    dump_attr: bool = False,
    rel_who: str | None = None,
    rel_like: str | None = None,
    rel_now: str | None = None,
    rel_name: str | None = None,
    rel_knows: str | None = None,
) -> dict[str, Any]:
    if origin not in ORIGINS:
        origin = roll_origin()
    origin_row = ORIGINS[origin]
    name_key = pick_archetype(origin, archetype_name)
    arch = REBEL_ARCHETYPES[name_key]
    replicant = origin_row["nature"] == "Replicant"

    attrs = spend_rebel_attributes(
        arch["key"],
        origin_row["attrs"],
        force_str_agi=bool(origin_row["force_str_agi"]),
        dump=dump_attr,
    )
    skills = spend_skills(arch["skills"], origin_row["skills"])
    health, resolve = health_resolve(attrs, origin_row)

    n_spec = int(origin_row["specialties"])
    specialties = random.sample(arch["specialties"], k=min(n_spec, len(arch["specialties"])))
    appearance = arch["looks"][d(3) - 1]
    home = arch["homes"][d(3) - 1]
    given = random.choice(arch["names"])
    if replicant:
        code = replicant_code(given)
        pc_name = f"{code} “{given}”"
    else:
        pc_name = given

    cover = roll_cover(arch["covers"])
    gear_pack = arch["gear"][d(3) - 1]
    signature = SIGNATURE[d(12) - 1]
    chinyen = max(0, d(arch["chinyen"]) + int(origin_row["chinyen"]))

    rel = build_rebel_relationship(
        who_val=rel_who,
        like_val=rel_like,
        now_val=rel_now,
        name_val=rel_name,
        knows_val=rel_knows,
    )
    relationship = rel["summary"]

    inventory = "\n".join(f"{i + 1}. {item}" for i, item in enumerate([*gear_pack, signature]))
    skill_lines = ", ".join(f"{s} {skills[s]}" for s in SKILLS if skills[s] != "D")

    extra: list[str] = []
    if char_type == "NPC":
        extra.append("NPC: treat as an Underground contact or street extra unless the scene needs full Cover tracking.")
    if origin == "Human":
        extra.append("Human Rebel: push once. Spend Cover Points / Rebel Points (not Promotion / Humanity).")
    elif origin == "N-8 Replicant":
        extra.append(
            "N-8 Replicant: +1 Health, −1 Resolve; at least one attribute increase on Strength or Agility; "
            "live one mistake from retirement. Spend Cover / Rebel Points."
        )
    else:
        extra.append(
            "N-9 Replicant: +2 Health, −2 Resolve; at least one attribute increase on Strength or Agility; "
            "street-legal but less autonomy. Spend Cover / Rebel Points."
        )

    notes = (
        f"Path: Rebel (Replicant Rebellion)\n"
        f"Origin: {origin}\n"
        f"Archetype: {name_key}\n"
        f"Key attribute: {arch['key']} (must be B+)\n"
        f"Key skills: {', '.join(arch['skills'])} (must be C+)\n"
        f"Specialties: {', '.join(specialties) if specialties else 'none (N-9 starts with none)'}\n"
        f"Appearance: {appearance}\n"
        f"Home: {home}\n"
        f"Cover: {cover['summary']}\n"
        f"Cover Points: 0\n"
        f"Rebel Points: 0\n"
        f"Chinyen Points: {chinyen}\n\n"
        f"KEY RELATIONSHIP\n{relationship}\n\n"
        f"SIGNATURE ITEM\n{signature}\n\n"
        f"STARTING GEAR\n{inventory}\n\n"
        f"Skills above D: {skill_lines or 'none'}\n"
    )
    if extra:
        notes += "\n" + "\n".join(extra)

    sheet: dict[str, Any] = {
        "attr_Strength": attrs["Strength"],
        "attr_Agility": attrs["Agility"],
        "attr_Intelligence": attrs["Intelligence"],
        "attr_Empathy": attrs["Empathy"],
        "Strength": attrs["Strength"],
        "Agility": attrs["Agility"],
        "Intelligence": attrs["Intelligence"],
        "Empathy": attrs["Empathy"],
        "path": "Rebel",
        "origin": origin,
        "archetype": name_key,
        "cover": cover["summary"],
        "key_relationship": relationship,
        "love_interest": relationship,
        "rel_name": rel["name"],
        "rel_who": rel["who"],
        "rel_like": rel["like"],
        "rel_now": rel["now"],
        "rel_knows": rel["knows"],
    }
    for skill, level in skills.items():
        sheet[f"skill_{skill}"] = level
        sheet[skill] = level

    return {
        "name": pc_name,
        "game": "Blade Runner",
        "char_type": char_type if char_type in ("PC", "NPC") else "PC",
        "career": f"Rebel {name_key} ({origin})",
        "health": str(health),
        "stress": str(resolve),
        "notes": notes,
        "sheet": sheet,
    }


def public_lists() -> dict[str, Any]:
    """Dropdown metadata for Characters → Blade Runner → Replicant Rebellion."""
    from generators.class_type_summaries import for_class

    return {
        "origins": list(ORIGINS.keys()),
        "archetypes": {
            name: {
                "key": data["key"],
                "skills": list(data["skills"]),
                "human": bool(data["human"]),
                "replicant": bool(data["replicant"]),
                "covers": list(data.get("covers") or []),
                "specialties": list(data.get("specialties") or []),
                "summary": for_class("blade_runner_rebels", name, data),
            }
            for name, data in REBEL_ARCHETYPES.items()
        },
        "archetype_names": list(REBEL_ARCHETYPES.keys()),
        "rel_who": list(REL_WHO),
        "rel_like": list(REL_LIKE),
        "rel_now": list(REL_NOW),
        "rel_names": list(REL_NAMES),
        "rel_knows": list(REL_KNOWS),
    }
