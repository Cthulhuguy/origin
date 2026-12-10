"""Blade Runner RPG character generator (core archetypes)."""

from __future__ import annotations

import math
import random
from typing import Any

ATTRS = ("Strength", "Agility", "Intelligence", "Empathy")
RANK = ("D", "C", "B", "A")
DIE_SIZE = {"A": 12, "B": 10, "C": 8, "D": 6}

# Sheet field names (Hand-To-Hand / Medical Aid match character_sheet.html).
SKILLS = (
    "Force",
    "Hand-To-Hand",
    "Stamina",
    "Firearms",
    "Mobility",
    "Stealth",
    "Medical Aid",
    "Observation",
    "Tech",
    "Connections",
    "Insight",
    "Manipulation",
    "Driving",
)

YEARS = {
    "Rookie": {
        "range": (0, 1),
        "attrs": 4,
        "skills": 8,
        "specialties": 0,
        "promo": 3,
        "chinyen": -1,
        "roll": (1, 2),
    },
    "Seasoned": {
        "range": (2, 7),
        "attrs": 3,
        "skills": 10,
        "specialties": 1,
        "promo": 6,
        "chinyen": 0,
        "roll": (3, 6),
    },
    "Veteran": {
        "range": (8, 15),
        "attrs": 2,
        "skills": 12,
        "specialties": 2,
        "promo": 8,
        "chinyen": 1,
        "roll": (7, 10),
    },
    "Old-Timer": {
        "range": (16, 24),
        "attrs": 1,
        "skills": 14,
        "specialties": 3,
        "promo": 10,
        "chinyen": 2,
        "roll": (11, 12),
    },
}

HUMAN_ARCHETYPE = [
    "Analyst",
    "Cityspeaker",
    "Cityspeaker",
    "Enforcer",
    "Enforcer",
    "Fixer",
    "Fixer",
    "Inspector",
    "Inspector",
    "Inspector",
    "Skimmer",
    "Skimmer",
]
REPLICANT_ARCHETYPE = [
    "Analyst",
    "Analyst",
    "Analyst",
    "Doxie",
    "Doxie",
    "Doxie",
    "Enforcer",
    "Enforcer",
    "Fixer",
    "Inspector",
    "Inspector",
    "Inspector",
]

ARCHETYPES: dict[str, dict[str, Any]] = {
    "Analyst": {
        "key": "Intelligence",
        "skills": ["Observation", "Medical Aid", "Tech"],
        "chinyen": 8,
        "human": True,
        "replicant": True,
        "specialties": ["Insider", "Musician", "Scientist"],
        "looks": [
            "A pristinely kept tragedy taped off from the public — you'd need a microscope to read it.",
            "OCD and a god complex wrapped in an emotionally guarded scarf.",
            "Your mom says you're a catch.",
        ],
        "names": ["Fisher Vaas", "Piper Dallos", "Quinn Kosonan"],
    },
    "Cityspeaker": {
        "key": "Empathy",
        "skills": ["Mobility", "Connections", "Insight"],
        "chinyen": 8,
        "human": True,
        "replicant": False,
        "specialties": ["Gutter Rat", "Hardened", "Origami"],
        "looks": [
            "You look like street trash, because you are street trash.",
            "The ugliest side of humanity on the outside. Its greatest hope on the inside.",
            "A Dickensian acid trip.",
        ],
        "names": ["Chiyo", "Sammon", "Corso"],
    },
    "Doxie": {
        "key": "Agility",
        "skills": ["Hand-To-Hand", "Mobility", "Manipulation"],
        "chinyen": 8,
        "human": False,
        "replicant": True,
        "specialties": ["Fast Reflexes", "Interrogator", "Merciful"],
        "looks": [
            "You are a thing of beauty. Quite literally.",
            "It doesn't matter how stunning you are. All they see are those sad, soulful eyes.",
            "You don't mind that people don't look you in the eyes. They'd otherwise notice how closely you're studying them.",
        ],
        "names": ["Fenna", "Cadence", "Remedy"],
    },
    "Enforcer": {
        "key": "Strength",
        "skills": ["Hand-To-Hand", "Stamina", "Firearms"],
        "chinyen": 6,
        "human": True,
        "replicant": True,
        "specialties": ["Fast Reflexes", "Killer", "Tough"],
        "looks": [
            "Ass-kicking boots. The rest is whatever wasn't dirty or bloody from the day before.",
            "Human C4: a drab, mushy square that's sexiest when it's armed.",
            "You only have two outfits: gym clothes and riot gear.",
        ],
        "names": ["Oelson Baaker", "Basher Kerrigan", "Dutch Szalay"],
    },
    "Fixer": {
        "key": "Empathy",
        "skills": ["Connections", "Manipulation", "Insight"],
        "chinyen": 10,
        "human": True,
        "replicant": True,
        "specialties": ["Cashflow", "Insider", "Protected"],
        "looks": [
            "Everything you wear is a statement, and they all say either Screw You or You Wish.",
            "You dress for whatever you want today. You've got a walk-in closet.",
            "You walk, talk, and dress like somebody who is going to fire everybody you know one day.",
        ],
        "names": ["Visser Janssen", "Mieko Saneda", "Elon Amancio"],
    },
    "Inspector": {
        "key": "Agility",
        "skills": ["Firearms", "Observation", "Connections"],
        "chinyen": 6,
        "human": True,
        "replicant": True,
        "specialties": ["Hardened", "Married to the Job", "Smokes"],
        "looks": [
            "That old trenchcoat is a reflection of you: a desire or regret behind every scuff, stain, wrinkle, and tear.",
            "A smirk that cuts glass. A stare that stretches for miles. A clenched jaw that can take a punch.",
            "You can't stop fidgeting with the dent in your finger where your wedding ring used to be.",
        ],
        "names": ["Willem Novak", "Foster Worth", "Chaya Hoff"],
    },
    "Skimmer": {
        "key": "Empathy",
        "skills": ["Firearms", "Connections", "Manipulation"],
        "chinyen": 12,
        "human": True,
        "replicant": False,
        "specialties": ["Cashflow", "Kickbacks", "Sycophant"],
        "looks": [
            "What? I got mustard on my face or somethin'?",
            "People can tell what you're getting into by what you smell like. You always smell like something.",
            "You look like you live off shitty coffee, shitty takeout, and shitty people. And you're in your prime.",
        ],
        "names": ["Tanner Rigo", "Mirren Smythe", "Dino Esposito"],
    },
}

MEMORY_WHEN = [
    "When you were a small child. The memory is now a fleeting vision.",
    "During childhood. You remember it like it was yesterday.",
    "When you were a young teen. The event defined your view of the adult world.",
    "When you were an older teenager, turning into a young adult.",
    "Some years back.",
    "Just a few weeks ago.",
]
MEMORY_WHERE = [
    "Standing in the rain on a city street corner in downtown LA.",
    "In a lavish penthouse suite overlooking the Fashion District.",
    "While ogling the synthetic fish tanks on Animoid Row.",
    "Lost in a seething crowd in a loud, dimly lit nightclub.",
    "In a serene, exclusive corporate headquarters.",
    "In the derelict housing projects of Los Angeles Hills.",
    "Off the grid in the Kipple wastelands.",
    "On a protein farm deep within the Energy Empire.",
    "On a distant farmstead, in the stillness of the rural countryside.",
    "In a wintry landscape, covered by snow.",
    "In a foreign land, surrounded by crowds speaking a language you didn't understand.",
    "Somewhere in the off-world colonies.",
]
MEMORY_WHO = [
    "Your parent(s)",
    "Your sibling",
    "A superior or authority figure",
    "Your romantic partner",
    "A trusted friend",
    "An LAPD cop",
    "A Blade Runner",
    "A throng of faceless people",
    "Masked killers",
    "A perfect stranger",
    "A hunted Replicant",
    "No one but you",
]
MEMORY_WHAT = [
    "You saw something extraordinary that you cannot explain.",
    "You took part in a violent crime, or witnessed one.",
    "You witnessed a natural phenomenon.",
    "You took part in a battle or a massacre.",
    "You were physically attacked or abused.",
    "You were psychologically abused.",
    "You suffered a breach of trust or betrayal.",
    "You made an unforgivable compromise.",
    "You suffered or witnessed a horrible accident.",
    "You made or witnessed a selfless sacrifice.",
    "You suffered a moment of weakness.",
    "You witnessed a miracle.",
]
MEMORY_FEEL = [
    "Hopeful",
    "Lost",
    "Vulnerable",
    "Jaded",
    "Haunted",
    "Blessed",
    "Loved",
    "Bold",
    "Disgusted",
    "Shameful",
    "Terrified",
    "Tempted",
]
REL_WHO = [
    "Parent",
    "Sibling",
    "Child",
    "Spouse",
    "Romantic partner",
    "Old friend",
    "Colleague",
    "Superior",
    "Suspect",
    "Neighbor",
    "Doxie",
    "DiJi",
]
REL_LIKE = [
    "Friendly",
    "Loving",
    "Passionate",
    "Trusting",
    "Protective",
    "Estranged",
    "Violent",
    "Deceitful",
    "One-sided",
    "Hateful",
    "Distant",
    "Only in your head",
]
REL_NOW = [
    "You're in a fight about something.",
    "They have gone missing.",
    "They want something from you.",
    "They want you to quit your job.",
    "You think they are hiding something.",
    "They constantly disappoint you.",
    "You constantly disappoint them.",
    "They need help with something.",
    "Their life is in danger.",
    "They are suspected of a crime.",
    "They know your deepest secret.",
    "They threaten you with something.",
]
REL_NAMES = [
    "Ray Okada",
    "Lian Chen",
    "Marta Ruiz",
    "Eddie Vogel",
    "Suki Nakamura",
    "Paul Tranh",
    "Helena Kade",
    "Josie Park",
    "Ibrahim Salim",
    "Nora Voss",
    "Cal Rourke",
    "Yuna Ishikawa",
]
SIGNATURE = [
    "A photograph",
    "A book",
    "A ring",
    "A necklace",
    "A musical instrument",
    "An old coat",
    "A dog tag",
    "An origami bird",
    "A cheap souvenir",
    "A second-hand animoid pet",
    "An open stool at your favorite bar",
    "A tombstone",
]
HOMES = [
    "A sparsely furnished LAPD housing apartment in Sector 5, small and claustrophobic.",
    "A sparsely furnished LAPD housing apartment in Sector 5, small and claustrophobic.",
    "A sparsely furnished LAPD housing apartment in Sector 5, small and claustrophobic.",
    "A sparsely furnished LAPD housing apartment in Sector 5, small and claustrophobic.",
    "A condo filled with old mementos and a balcony overlooking the neon-lit streets of Little Tokyo.",
    "A cheap run-down hotel room by Hawker's Circle, with flickering lights and dripping water pipes.",
    "A huge but dilapidated old apartment in an abandoned building on Retirement Row, with leaking ceilings and full of debris.",
    "In a dingy flat on top of a seedy bar off Nightclub Row.",
    "In a cluttered warehouse off Animoid Row, hidden from prying eyes.",
    "In a serene luxury penthouse hotel suite in the Financial District.",
    "You don't have a home, drifting around and spending every night in a different place.",
    "With your Key Relationship.",
]


def d(sides: int) -> int:
    return random.randint(1, sides)


def can_increase(letter: str) -> bool:
    return letter != "A"


def increase(letter: str) -> str:
    return RANK[min(RANK.index(letter) + 1, 3)]


def roll_nature() -> str:
    return "Human" if d(6) <= 3 else "Replicant"


def roll_years_label() -> str:
    n = d(12)
    for label, row in YEARS.items():
        lo, hi = row["roll"]
        if lo <= n <= hi:
            return label
    return "Rookie"


def pick_archetype(nature: str, wanted: str | None) -> str:
    if wanted in ARCHETYPES:
        row = ARCHETYPES[wanted]
        if nature == "Replicant" and not row["replicant"]:
            return random.choice(REPLICANT_ARCHETYPE)
        if nature == "Human" and not row["human"]:
            return random.choice(HUMAN_ARCHETYPE)
        return wanted
    table = HUMAN_ARCHETYPE if nature == "Human" else REPLICANT_ARCHETYPE
    return table[d(12) - 1]


def _normalize_mode(mode: str | None) -> str:
    raw = (mode or "random").strip().lower()
    if raw in ("allocate", "player", "pick", "choose"):
        return "allocate"
    return "random"


def _apply_increase_picks(
    levels: dict[str, str],
    picks: list[str | None] | None,
    *,
    allowed: list[str],
    n: int,
) -> int:
    """Apply up to n explicit increases; return remaining unspent increases."""
    remaining = n
    for raw in picks or []:
        if remaining <= 0:
            break
        if not raw or raw in ("", "__RANDOM__", "__NONE__"):
            continue
        if raw not in allowed or not can_increase(levels.get(raw, "A")):
            continue
        levels[raw] = increase(levels[raw])
        remaining -= 1
    return remaining


def spend_attributes(
    key: str,
    n: int,
    replicant: bool,
    dump: bool,
    *,
    mode: str = "random",
    attr_increases: list[str | None] | None = None,
    dump_target: str | None = None,
) -> dict[str, str]:
    attrs = {a: "C" for a in ATTRS}
    if dump:
        if dump_target in ATTRS and dump_target != key:
            attrs[dump_target] = "D"
        else:
            dump_from = [a for a in ATTRS if a != key]
            random.shuffle(dump_from)
            attrs[dump_from[0]] = "D"
        n += 1

    if _normalize_mode(mode) == "allocate":
        # Key must reach at least B when increases remain — honor player order after that.
        while RANK.index(attrs[key]) < 2 and n:
            attrs[key] = increase(attrs[key])
            n -= 1
        if replicant:
            # Replicant free bump: honor Strength/Agility pick if legal, else random.
            rep_pick = None
            for raw in attr_increases or []:
                if raw in ("Strength", "Agility") and can_increase(attrs.get(raw, "A")):
                    rep_pick = raw
                    break
            if not rep_pick:
                targets = [a for a in ("Strength", "Agility") if can_increase(attrs[a])]
                rep_pick = random.choice(targets or ["Strength", "Agility"])
            if can_increase(attrs[rep_pick]):
                attrs[rep_pick] = increase(attrs[rep_pick])
        n = _apply_increase_picks(attrs, attr_increases, allowed=list(ATTRS), n=n)
        while n:
            choices = [a for a in ATTRS if can_increase(attrs[a])]
            if not choices:
                break
            pick = random.choice(choices)
            attrs[pick] = increase(attrs[pick])
            n -= 1
        return attrs

    while RANK.index(attrs[key]) < 2 and n:
        attrs[key] = increase(attrs[key])
        n -= 1
    if replicant:
        targets = [a for a in ("Strength", "Agility") if can_increase(attrs[a])]
        pick = random.choice(targets or ["Strength", "Agility"])
        if can_increase(attrs[pick]):
            attrs[pick] = increase(attrs[pick])
    while n:
        choices = [a for a in ATTRS if can_increase(attrs[a])]
        if not choices:
            break
        weighted = []
        for a in choices:
            weighted.append(a)
            if a == key:
                weighted.append(a)
        pick = random.choice(weighted)
        attrs[pick] = increase(attrs[pick])
        n -= 1
    return attrs


def spend_skills(
    key_skills: list[str],
    n: int,
    *,
    mode: str = "random",
    skill_increases: list[str | None] | None = None,
) -> dict[str, str]:
    skills = {s: "D" for s in SKILLS}
    # Key skills must start at C+ — consume one increase each first when possible.
    for skill in key_skills:
        if n <= 0:
            break
        skills[skill] = increase(skills[skill])
        n -= 1

    if _normalize_mode(mode) == "allocate":
        n = _apply_increase_picks(skills, skill_increases, allowed=list(SKILLS), n=n)
        while n:
            keys_open = [s for s in key_skills if can_increase(skills[s])]
            others = [s for s in SKILLS if s not in key_skills and can_increase(skills[s])]
            pool = keys_open + others
            if not pool:
                break
            pick = random.choice(pool)
            skills[pick] = increase(skills[pick])
            n -= 1
        return skills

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


def health_resolve(attrs: dict[str, str], replicant: bool) -> tuple[int, int]:
    health = math.ceil((DIE_SIZE[attrs["Strength"]] + DIE_SIZE[attrs["Agility"]]) / 4)
    resolve = math.ceil((DIE_SIZE[attrs["Intelligence"]] + DIE_SIZE[attrs["Empathy"]]) / 4)
    if replicant:
        health += 2
        resolve -= 2
    return health, resolve


def replicant_code(name: str) -> str:
    letters = [c.upper() for c in name if c.isalpha()]
    a = letters[0] if letters else "J"
    b = letters[1] if len(letters) > 1 else "N"
    return f"{a}{b}{d(9)}-{d(9)}.{random.randint(10, 99)}"


def roll_home() -> str:
    while True:
        home = HOMES[d(12) - 1]
        if home != "With your Key Relationship.":
            return home
        nested = HOMES[d(12) - 1]
        if nested == "With your Key Relationship.":
            nested = HOMES[0]
        return f"With your Key Relationship, who lives in: {nested}"


REL_WHO = [
    "Parent",
    "Sibling",
    "Child",
    "Spouse",
    "Romantic partner",
    "Old friend",
    "Colleague",
    "Superior",
    "Suspect",
    "Neighbor",
    "Doxie",
    "DiJi",
]

REL_LIKE = [
    "Friendly",
    "Loving",
    "Passionate",
    "Trusting",
    "Protective",
    "Estranged",
    "Violent",
    "Deceitful",
    "One-sided",
    "Hateful",
    "Distant",
    "Only in your head",
]

REL_NOW = [
    "You're in a fight about something.",
    "They have gone missing.",
    "They want something from you.",
    "They want you to quit your job.",
    "You think they are hiding something.",
    "They constantly disappoint you.",
    "You constantly disappoint them.",
    "They need help with something.",
    "Their life is in danger.",
    "They are suspected of a crime.",
    "They know your deepest secret.",
    "They threaten you with something.",
]

REL_NAMES = [
    "Ray Okada",
    "Lian Chen",
    "Marta Ruiz",
    "Eddie Vogel",
    "Suki Nakamura",
    "Paul Tranh",
    "Helena Kade",
    "Josie Park",
    "Ibrahim Salim",
    "Nora Voss",
    "Cal Rourke",
    "Yuna Ishikawa",
]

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



def build_key_relationship(
    *,
    who_val: str | None = None,
    like_val: str | None = None,
    now_val: str | None = None,
    name_val: str | None = None,
) -> dict[str, str]:
    """Build a Love Interest / Key Relationship from optional dropdown picks."""
    who = _pick_rel(list(REL_WHO), who_val)
    like = _pick_rel(list(REL_LIKE), like_val)
    now = _pick_rel(list(REL_NOW), now_val)
    name = _pick_rel(list(REL_NAMES), name_val)
    summary = f"{name} ({who}; {like.lower()}). {now}"
    return {
        "name": name,
        "who": who,
        "like": like,
        "now": now,
        "summary": summary,
    }
SIGNATURE = [
    "A photograph",
    "A book",
    "A ring",
    "A necklace",
    "A musical instrument",
    "An old coat",
    "A dog tag",
    "An origami bird",
    "A cheap souvenir",
    "A second-hand animoid pet",
    "An open stool at your favorite bar",
    "A tombstone",
]
HOMES = [
    "A sparsely furnished LAPD housing apartment in Sector 5, small and claustrophobic.",
    "A sparsely furnished LAPD housing apartment in Sector 5, small and claustrophobic.",
    "A sparsely furnished LAPD housing apartment in Sector 5, small and claustrophobic.",
    "A sparsely furnished LAPD housing apartment in Sector 5, small and claustrophobic.",
    "A condo filled with old mementos and a balcony overlooking the neon-lit streets of Little Tokyo.",
    "A cheap run-down hotel room by Hawker's Circle, with flickering lights and dripping water pipes.",
    "A huge but dilapidated old apartment in an abandoned building on Retirement Row, with leaking ceilings and full of debris.",
    "In a dingy flat on top of a seedy bar off Nightclub Row.",
    "In a cluttered warehouse off Animoid Row, hidden from prying eyes.",
    "In a serene luxury penthouse hotel suite in the Financial District.",
    "You don't have a home, drifting around and spending every night in a different place.",
    "With your Key Relationship.",
]



def public_lists() -> dict[str, Any]:
    from generators.class_type_summaries import for_class

    return {
        "attributes": list(ATTRS),
        "skills": list(SKILLS),
        "years": {
            label: {
                "attrs": info["attrs"],
                "skills": info["skills"],
                "specialties": info["specialties"],
            }
            for label, info in YEARS.items()
        },
        "archetypes": {
            name: {
                "key": data["key"],
                "skills": list(data["skills"]),
                "specialties": list(data["specialties"]),
                "summary": for_class("blade_runner", name, data),
            }
            for name, data in ARCHETYPES.items()
        },
        "attr_modes": [
            {"id": "random", "label": "Random — auto-spend attribute increases"},
            {"id": "allocate", "label": "Player allocate — pick attribute increases"},
        ],
        "skill_modes": [
            {"id": "random", "label": "Random — auto-spend skill increases"},
            {"id": "allocate", "label": "Player allocate — pick skill increases"},
        ],
    }


def generate(
    *,
    nature: str | None = None,
    archetype_name: str | None = None,
    years_label: str | None = None,
    char_type: str = "PC",
    dump_attr: bool = False,
    attr_mode: str = "random",
    skill_mode: str = "random",
    attr_increases: list[str | None] | None = None,
    skill_increases: list[str | None] | None = None,
    dump_target: str | None = None,
    rel_who: str | None = None,
    rel_like: str | None = None,
    rel_now: str | None = None,
    rel_name: str | None = None,
    rel_knows: str | None = None,
) -> dict[str, Any]:
    if nature not in ("Human", "Replicant"):
        nature = roll_nature()
    replicant = nature == "Replicant"
    if replicant:
        years_label = "Rookie"
    elif years_label not in YEARS:
        years_label = roll_years_label()
    years = YEARS[years_label]
    years_on = random.randint(*years["range"])
    name_key = pick_archetype(nature, archetype_name)
    arch = ARCHETYPES[name_key]

    attrs = spend_attributes(
        arch["key"],
        years["attrs"],
        replicant,
        dump_attr,
        mode=attr_mode,
        attr_increases=attr_increases,
        dump_target=dump_target,
    )
    skills = spend_skills(
        arch["skills"],
        years["skills"],
        mode=skill_mode,
        skill_increases=skill_increases,
    )
    health, resolve = health_resolve(attrs, replicant)

    n_spec = years["specialties"]
    specialties = random.sample(arch["specialties"], k=min(n_spec, len(arch["specialties"])))
    appearance = arch["looks"][d(3) - 1]
    given = random.choice(arch["names"])
    if replicant:
        code = replicant_code(given)
        pc_name = f"{code} “{given}”"
    else:
        pc_name = given

    chinyen = d(arch["chinyen"]) + years["chinyen"]
    promo = d(years["promo"])
    if replicant:
        chinyen = max(0, chinyen - 1)
        promo = max(0, promo - 1)

    memory = (
        f"{MEMORY_WHEN[d(6) - 1]} {MEMORY_WHERE[d(12) - 1]} "
        f"Who was there: {MEMORY_WHO[d(12) - 1]}. {MEMORY_WHAT[d(12) - 1]} "
        f"It left you {MEMORY_FEEL[d(12) - 1].lower()}."
    )
    rel_name = random.choice(REL_NAMES)
    relationship = (
        f"{rel_name} ({REL_WHO[d(12) - 1]}; {REL_LIKE[d(12) - 1].lower()}). "
        f"{REL_NOW[d(12) - 1]}"
    )
    signature = SIGNATURE[d(12) - 1]
    home = roll_home()
    blaster = "PK-D Blaster" if d(2) == 1 else ".357 Subcompact"
    gear = [
        "Badge (LAPD RDU)",
        blaster,
        "Knowledge Integration Assistant (KIA)",
        "Detective Special Spinner",
        signature,
    ]

    extra = []
    if char_type == "NPC":
        extra.append("NPC: treat as a street/LAPD extra. Do not track Promotion or Humanity unless the scene needs it.")
    if replicant:
        extra.append(
            "Replicant: +2 Health, −2 Resolve; extra attribute increase on Strength or Agility; "
            "push twice; stress (not damage) when pushing; −1 starting Promotion and Chinyen (min 0)."
        )
    else:
        extra.append("Human: push once. Pushing Strength/Agility costs damage; Intelligence/Empathy costs stress.")

    inventory = "\n".join(f"{i + 1}. {item}" for i, item in enumerate(gear))
    skill_lines = ", ".join(f"{s} {skills[s]}" for s in SKILLS if skills[s] != "D")
    notes = (
        f"Nature: {nature}\n"
        f"Archetype: {name_key}\n"
        f"Years on the force: {years_label} ({years_on} year{'s' if years_on != 1 else ''})\n"
        f"Key attribute: {arch['key']} (must be B+)\n"
        f"Key skills: {', '.join(arch['skills'])} (must be C+)\n"
        f"Specialties: {', '.join(specialties) if specialties else 'none (rookie)'}\n"
        f"Appearance: {appearance}\n"
        f"Home: {home}\n"
        f"Promotion Points: {promo}\n"
        f"Chinyen Points: {chinyen}\n"
        f"Humanity Points: 0\n\n"
        f"KEY MEMORY\n{memory}\n\n"
        f"KEY RELATIONSHIP\n{relationship}\n\n"
        f"SIGNATURE ITEM\n{signature}\n\n"
        f"STANDARD ISSUE\n{inventory}\n\n"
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
        "path": "Blade Runner",
        "nature": nature,
        "archetype": name_key,
    }
    for skill, level in skills.items():
        sheet[f"skill_{skill}"] = level
        sheet[skill] = level

    if any((v or "").strip() not in ("", "__NONE__", "None", "none", "__RANDOM__") for v in (rel_who, rel_like, rel_now, rel_name)) or (rel_who or "").strip() == "__RANDOM__":
        try:
            _li = build_key_relationship(
                who_val=None if (rel_who or "").strip() in ("", "__NONE__") else rel_who,
                like_val=None if (rel_like or "").strip() in ("", "__NONE__") else rel_like,
                now_val=None if (rel_now or "").strip() in ("", "__NONE__") else rel_now,
                name_val=None if (rel_name or "").strip() in ("", "__NONE__") else rel_name,
            )
            notes = (notes + "\n\nKEY RELATIONSHIP\n" + _li["summary"]).strip() if notes else ("KEY RELATIONSHIP\n" + _li["summary"])
            sheet = dict(sheet) if isinstance(sheet, dict) else sheet
            if isinstance(sheet, dict):
                sheet["love_interest"] = _li
        except Exception:
            pass

    return {
        "name": pc_name,
        "game": "Blade Runner",
        "char_type": char_type if char_type in ("PC", "NPC") else "PC",
        "career": f"{name_key} ({nature}, {years_label})",
        "health": str(health),
        "stress": str(resolve),
        "notes": notes,
        "sheet": sheet,
    }
