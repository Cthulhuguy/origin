"""ALIEN RPG campaign character generator (core careers).

Dropdown catalogs are drawn from the core book chapter PDFs:
Your Character, Skills & Talents, Gear & Tech, and Systems & Planets.
"""

from __future__ import annotations

import math
import random
from typing import Any

from generators.pregen_portraits import portrait_relpath

ATTRS = ("Strength", "Agility", "Wits", "Empathy")
PORTRAIT_GAME = "alien"

SKILL_KEYS = {
    "Close Combat": "Close_Combat",
    "Heavy Machinery": "Heavy_Machinery",
    "Stamina": "Stamina",
    "Mobility": "Mobility",
    "Piloting": "Piloting",
    "Ranged Combat": "Ranged_Combat",
    "Observation": "Observation",
    "Comtech": "Comtech",
    "Survival": "Survival",
    "Command": "Command",
    "Manipulation": "Manipulation",
    "Medical Aid": "Medical_Aid",
}

SKILLS = list(SKILL_KEYS.keys())

# Your Character — campaign frameworks (Ch.2 / Ch.7).
FRAMEWORKS = (
    "Space Truckers",
    "Colonial Marines",
    "Frontier Colonists",
)

# Identity picks (Characters form). None / Random resolve like framework / homeworld.
SEX_OPTIONS = (
    "Male",
    "Female",
)

HUMAN_OR_SYNTHETIC_OPTIONS = (
    "Human",
    "Synthetic",
)

# Skills & Talents — general talents (anyone can learn).
GENERAL_TALENTS = (
    "Bodyguard",
    "Bonus Shares",
    "Calm Breather",
    "Combat Veteran",
    "Counselor",
    "EVA Specialist",
    "Fast Reflexes",
    "Gunner",
    "Hardened",
    "Haymaker",
    "Martial Arts",
    "Last One Standing",
    "Machinegunner",
    "Menacing",
    "Navigator",
    "Pack Mule",
    "Quick Shot",
    "Rapid Fire",
    "Second Wind",
    "Seen It All",
    "Sensor Operator",
    "Spaceship Commander",
    "Spaceship Mechanic",
    "Stealthy",
    "Stoic",
    "Survivor",
    "Tech Savvy",
    "Weapon Specialist",
    "Zero-G Training",
)

# Systems & Planets — homeworld / colony picks (Ch.9 territory table + named worlds).
HOMEWORLDS = (
    "Earth / Luna — Sea of Tranquility (Sol)",
    "Mars / Phobos — Valles Colony (Sol)",
    "Third Base (Sol Sector, Classified)",
    "AG-4550.02 — Alexandria Colony (New Eden)",
    "Volcus / Etna — Web Colony (Heske 337, New Eden)",
    "JPG-770.03 — Gorham's Folly (Outer Veil)",
    "POL-5362.01 — Aires Outpost (Neroid)",
    "Fiorina 161 (Fury) — Fiori 16",
    "17 Phei Phei E — Znoy Outpost (Bao Sau)",
    "DP-27 — The Sprawl (Requist, Outer Rim)",
    "Gliese 326-3827b — Bracken's World / Joliet",
    "8 Eta Boötis A III — Tientsin Colony",
    "Crestus Prime Cluster — Garrison Systems",
    "Torin Prime (GJ-229A, Tartarus)",
    "Linna 349 (GL-300, Tartarus)",
    "Gamma Leporis A3 — Steer City (Frontier)",
    "KJ-331b Lebanon II — The Wells (Khadaji)",
    "KG-348 — Sevastopol Station (Zeta¹ Reticuli)",
    "Calpamos (Zeta² Reticuli)",
    "LV-223 (Zeta² Reticuli / Calpamos)",
    'LV-426 "Acheron" — Hadley\'s Hope / Kathar Station',
    "Alpha Caeli V — The Solomons (Far Reach)",
    'LV-410 "Jackson\'s Star" (Alpheios)',
    "Thedus (Epsilon Reticuli)",
    "Tanaka 5 (Far Reach)",
    "Achilles G-435 — Xenomorph hives",
)

# Gear & Tech — weapons, suits, tools, pharma, vehicles (Ch.5).
GEAR_CATALOG = (
    # Handguns / tools-as-weapons
    "M4A3 Service Pistol",
    "VP-70MA6 Service Pistol",
    "Rexim RXF-M55 EVA Pistol",
    "Watsumi DV-303 Bolt Gun",
    "Weyland ES-4 Electrostatic Pistol",
    ".357 Magnum Revolver",
    # Rifles / heavy
    "Armat M41A Pulse Rifle",
    "F44AA Pulse Rifle",
    "AK-4047 Pulse Assault Rifle",
    "Armat M41AE2 Heavy Pulse Rifle",
    "M56 Smartgun",
    "M42A Scope Rifle",
    "Armat Model 37A2 12 Gauge Pump Action",
    "M240 Incinerator Unit",
    "Spacesub Asso-400 Harpoon Gun",
    "Armat XM99A Phased Plasma Pulse Rifle",
    "M5A3 RPG Launcher",
    "Armat U1 Grenade Launcher",
    "M40 HEDP Grenade",
    "G2 Electroshock Grenade",
    "Combat Knife",
    "Fire Axe",
    "UA 571-C Sentry Gun",
    "Seismic Survey Charge",
    "Stun Baton",
    "Cutting Torch",
    # Suits & armor
    "M3 Personnel Armor",
    "Kevlar Riot Vest",
    "IRC MK.35 Pressure Suit",
    "Weyland-Yutani Ape Suit",
    "ECO All-World Survival Suit",
    "IRC MK.50 Compression Suit",
    "P-5000 Powered Work Loader",
    # Computers / data
    "Computer Terminal",
    "Long-Data Discs",
    "Samani E-Series Watch",
    "Personal Data Transmitter",
    "Magnetic Tape",
    "IFF Transponder",
    "Seegson System Diagnostic Device",
    "Holotab",
    "Seegson P-DAT",
    "Modular Computing Device",
    "Data Transmitter Cards",
    "Magnetic Tape Recorder",
    "Comm Unit",
    "PR-PUT Uplink Terminal",
    # Vision / sensors
    "Flashlight",
    "Hi-beam Flashlight",
    "Optical Scope",
    "Binoculars",
    "M314 Motion Tracker",
    "M316 Motion Tracker",
    "Neuro Visor",
    "Spectograph Mapping Device",
    "Seegson Microview-2000SE",
    # Tools / medical
    "Electronic Tools",
    "Maintenance Jack",
    "Power Cell",
    "Personal Medkit",
    "Surgical Kit",
    "Pauling Medpod",
    "Autodoc",
    # Pharma / consumables
    "Neversleep Pills",
    "Naproleve",
    "Hydr8tion",
    "Recreational Drugs",
    "Prefab Meals",
    "Water Bottle",
    "Candy Bar",
    "Coffee",
    "Colony Specialty Meals",
    "Beer and Booze",
    # Vehicles
    "Daihotai Series 8×8 Tractor",
    "Weyland NR-9 Series All Terrain Vehicle",
    "M570 Series Armored Personnel Carrier",
    "Aerodyne Light VTOL Automotive Gyrocar",
    "UD-4 Cheyenne Series VTOL Tactical Dropship",
    "Weyland-Yutani WY-37B Cargo Lifter Transport Sled",
)

CAREERS: dict[str, dict[str, Any]] = {
    "Colonial Marine": {
        "key": "Strength",
        "skills": ["Close Combat", "Stamina", "Ranged Combat"],
        "cash": 100,
        "talents": ["Banter", "Overkill", "Precise Shooter"],
        "names": [
            "Marcus Mullaney",
            "Kimi Diem",
            "Nik Elson",
            "Tara Zanelli",
            "Vic Pasengrau",
            "Chrissy Lopez",
        ],
        "agendas": [
            "You are a decorated hero, you need to defend your reputation. At all costs.",
            "You once helped cover up a war crime – no-one must ever know.",
            "The death of your buddy has spooked you – now you secretly fear combat and confrontation. You need to overcome your fear.",
        ],
        "signature": ["Bullet that you survived", "Lost friend’s dog tags", "Trophy from a defeated enemy"],
        "looks": [
            "Crew cut",
            "Arm tattoo",
            "Scar",
            "Cold eyes",
            "Cocky grin",
            "Personalized body armor",
        ],
        "gear": [
            "M41A Pulse Rifle",
            "M56A2 Smart Gun",
            "M314 Motion Tracker",
            "Two G2 Electroshock Grenades",
            "IRC MK.35 Pressure Suit",
            "M3 Personnel Armor",
        ],
    },
    "Colonial Marshal": {
        "key": "Wits",
        "skills": ["Observation", "Ranged Combat", "Command"],
        "cash": 200,
        "talents": ["Authority", "Investigator", "Subdue"],
        "names": [
            "Jack Kitani",
            "Akira Kano",
            "Barrell Klein",
            "Angela Harris",
            "Ivan Mankov",
            "Lee-Ann Jenkins",
        ],
        "agendas": [
            "Your longtime partner betrayed you and defected to a crime syndicate. Get even.",
            "You dream of turning in the badge and settling down in peace. Work towards it.",
            "You did a bad thing in the past and it has come back to haunt you. You need to decide what you are made of.",
        ],
        "signature": ["Photo of a loved one", "Dented flask with an inscription", "Worn cap"],
        "looks": [
            "Cigarette in mouth",
            "Impressive mustache",
            "Haggard and unshaven",
            "Graying hair",
            "Inquisitive gaze",
            "Old leather jacket",
        ],
        "gear": [
            ".357 Magnum Revolver",
            "Armat Model 37A2 12-Gauge Pump-Action",
            "Hi-beam flashlight",
            "Personal medkit",
            "Stun baton",
            "D6 doses Neversleep pills",
        ],
    },
    "Company Agent": {
        "key": "Wits",
        "skills": ["Comtech", "Observation", "Manipulation"],
        "cash": 1000,
        "talents": ["Company Resources", "Cunning", "Personal Safety"],
        "names": [
            "Conrad Schmidt",
            "Michiko Nogumi",
            "Alexander Balconi",
            "Sheridan Lamara",
            "Ryan Middlebrook",
            "Mercedes Prince",
        ],
        "agendas": [
            "You are greedy for power and never miss an opportunity to get ahead.",
            "The Company is holding back information from you. What? And why?",
            "You are a nice guy, but the Company is blackmailing you to do its dirty work. Get even.",
        ],
        "signature": ["Personalized business card", "Rolex watch", "Gold-plated pen"],
        "looks": [
            "Icy glare",
            "Disarming smile",
            "Soft hands",
            "Expensive suit",
            "Elaborate hairstyle",
            "Monogrammed silk tie",
        ],
        "gear": [
            "Leather briefcase",
            "Comm unit",
            "Samani E-Series Watch",
            "Data transmitter card with corporate clearance level",
            "VP-70MA6 Service Pistol",
            "D6 doses Naproleve",
        ],
    },
    "Kid": {
        "key": "Agility",
        "skills": ["Mobility", "Survival", "Observation"],
        "cash": 10,
        "talents": ["Hard to Catch", "Lucky", "Nimble"],
        "names": [
            "Chip Harrington",
            "Meggie Wu",
            "Hugo Turner",
            "Maisie Kelly",
            "Jakey Myers",
            "Becca David",
        ],
        "agendas": [
            "You want to find an adult you can trust – really trust.",
            "You have no family left. Make sure you never end up alone again.",
            "No one gives you anything to do, so explore, try things out, make your own entertainment.",
        ],
        "signature": [
            "Lunchbox covered in stickers",
            "Favorite doll or action figure",
            "Bracelet made by older sibling",
        ],
        "looks": [
            "Grubby and unkempt",
            "Trendy sneakers that light up",
            "T-Shirt with band logo",
            "Ponytail",
            "Bored expression",
            "Baseball cap",
        ],
        "gear": [
            "Laser pointer",
            "Radio-controlled car",
            "Yo-yo",
            "Electronic handheld game",
            "Personal locator beacon",
            "Coloring pens",
        ],
    },
    "Medic": {
        "key": "Empathy",
        "skills": ["Mobility", "Observation", "Medical Aid"],
        "cash": 200,
        "talents": ["Field Medic", "Nurse", "Surgeon"],
        "names": [
            "Cho Hadfield",
            "Ana Kasnavik",
            "Ken Ibana",
            "Juno Blanchard",
            "Sullivan Ward",
            "Katie Aberly",
        ],
        "agendas": [
            "You are addicted to a strong painkiller. Protect your stash – and your secret.",
            "You have some unusual (but classified) medical reports that the Company is looking for. Find out why they are so important.",
            "You’ve sworn an oath never to take a life, and you mean it.",
        ],
        "signature": [
            "Framed medical certificate",
            "Letter from son or daughter",
            "Last psych evaluation: “All clear at last”",
        ],
        "looks": [
            "Sympathetic smile",
            "Dark bags under eyes",
            "Calm and gentle voice",
            "Cold, unsympathetic stare",
            "Spectacles",
            "White coat (clean or stained)",
        ],
        "gear": [
            "Surgical kit",
            "IRC MK.50 Compression Suit",
            "D6 doses Naproleve",
            "D6 doses Neversleep",
            "Personal medkit",
            "Samani E-Series Watch",
        ],
    },
    "Officer": {
        "key": "Empathy",
        "skills": ["Ranged Combat", "Command", "Manipulation"],
        "cash": 300,
        "talents": ["Field Commander", "Frontline Leader", "Pull Rank"],
        "names": [
            "Eugene Proctor",
            "Wendy Stern",
            "Oliver Bryant",
            "Julia Kwang",
            "Lloyd T. Darrington",
            "Camille Kirschner",
        ],
        "agendas": [
            "You come from an officer family. You need to gain a promotion or an award – soon.",
            "You messed up in the past. Avoid taking the blame for any more mission screw-ups.",
            "Mistakes are deadly, so don’t let anyone under your watch screw up. Make sure they understand why.",
        ],
        "signature": [
            "Ship’s cat",
            "Letter of recommendation",
            "ICC Commercial Flight Officer license",
        ],
        "looks": [
            "Hair in a crew cut, or tied-back",
            "Serious, intense expression",
            "Spotless uniform",
            "Stiff body posture",
            "Relaxed and soothing voice",
            "Impatiently taps a foot",
        ],
        "gear": [
            "M4A3 Service Pistol",
            "Rexim RXF-M5 EVA Pistol",
            "Samani E-Series Watch",
            "M314 motion tracker",
            "IRC MK.50 Compression Suit",
            "Seegson P-DAT",
        ],
    },
    "Pilot": {
        "key": "Agility",
        "skills": ["Piloting", "Ranged Combat", "Comtech"],
        "cash": 200,
        "talents": ["Full Throttle", "Like the Back of Your Hand", "Reckless"],
        "names": [
            "Casper Edmonton",
            "Fiona O’Neill",
            "Sven Stackman",
            "Constance Navona",
            "Kiel Avari",
            "Igraine Turner",
        ],
        "agendas": [
            "It’s about pushing the limit. Taking a chance. Taking risks – so take a risk.",
            "You’re stubborn and don’t like to back down, even if your friends might get hurt.",
            "You’re a loner, always happier when you can do a task without relying on others.",
        ],
        "signature": ["Dashboard dancer", "Pilot’s logbook", "Pilot shades"],
        "looks": [
            "Arrogant walk",
            "Steely blue eyes",
            "Multi-pocket flight suit",
            "Mirrored sunglasses",
            "Deadpan expression",
            "Chews gum",
        ],
        "gear": [
            "M4A3 Service Pistol",
            "PR-PUT Uplink Terminal",
            "Hand radio",
            "Maintenance jack",
            "Seegson System Diagnostic Device",
            "IRC MK.50 Compression Suit",
        ],
    },
    "Roughneck": {
        "key": "Strength",
        "skills": ["Heavy Machinery", "Stamina", "Close Combat"],
        "cash": 100,
        "talents": ["Resilient", "Steady Hands", "True Grit"],
        "names": [
            "Mac Masterton",
            "Sassy Diaz",
            "Kip Tranter",
            "Kat Longridge",
            "Charlie Stead",
            "Jayden Pace",
        ],
        "agendas": [
            "You are a compulsive thrill-seeker. If there is a risk to take, you’ll step up and try it.",
            "You once sacrificed your family for the job. Now you won’t let your friends down – ever.",
            "Downtime matters. If you can grab a can of Aspen beer and some time alone, you’re happy.",
        ],
        "signature": ["Tool belt", "Photo of partner", "Crucifix or other religious symbol"],
        "looks": [
            "Tattoos",
            "Loud laugh",
            "Bruised and calloused hands",
            "Eyes hidden behind safety goggles",
            "Filthy boots that clomp loudly when you walk",
            "Wild hair",
        ],
        "gear": [
            "Cutting torch",
            "Watsumi DV-303 Bolt Gun",
            "D6 doses Hydr8tion",
            "Maintenance jack",
            "IRC MK.50 Compression Suit",
            "Hi-beam flashlight",
        ],
    },
    "Scientist": {
        "key": "Wits",
        "skills": ["Observation", "Survival", "Comtech"],
        "cash": 300,
        "talents": ["Analysis", "Inquisitive", "Xenomorphology"],
        "names": [
            "Viggo Kowalski",
            "Elena Sanchez",
            "Drew Lancaster",
            "Louise Mallory",
            "Travis Torrence",
            "Karima Yusef",
        ],
        "agendas": [
            "Your last project was stolen from you. Now you keep many of your findings secret.",
            "You hate authority and go out of your way to be uncooperative if possible.",
            "You find it hard to delegate to others, even if it means taking on extra work.",
        ],
        "signature": ["Albert Einstein Award", "Unfinished scientific paper", "Blackmail letters"],
        "looks": [
            "Unkempt, untidy appearance",
            "Stained lab coat",
            "Nervous manner",
            "Thoughtful gaze",
            "Clears throat before speaking",
            "Bleary, overworked eyes",
        ],
        "gear": [
            "Digital video camera",
            "Seegson P-DAT",
            "Seegson System Diagnostic Device",
            "Personal Data Transmitter",
            "M314 Motion Tracker",
            "Personal medkit",
        ],
    },
}

WEAPONISH = (
    "rifle",
    "gun",
    "pistol",
    "revolver",
    "shotgun",
    "grenade",
    "baton",
    "bolt gun",
)

# ---------------------------------------------------------------------------
# Pregenerated cinematic PCs (Starter Set / Rapture Protocol booklets)
# Story group titles match generators.alien_story.PREGEN_STORIES.
# ---------------------------------------------------------------------------

STORY_HOPES_LAST_DAY = "Hope's Last Day"
STORY_RAPTURE_PROTOCOL = "Rapture Protocol"


def _story_group_title(story_id: str) -> str:
    """Keep Characters optgroups aligned with Alien Stories pregen titles."""
    try:
        from generators.alien_story import PREGEN_BY_ID

        story = PREGEN_BY_ID.get(story_id)
        if story and story.get("title"):
            return str(story["title"])
    except Exception:
        pass
    return {
        "hopes_last_day": STORY_HOPES_LAST_DAY,
        "rapture_protocol": STORY_RAPTURE_PROTOCOL,
    }.get(story_id, story_id)


PREGEN_PCS: list[dict[str, Any]] = [
    # --- Hope's Last Day (Starter Set) ---
    {
        "id": "hld_macwhirr",
        "story_id": "hopes_last_day",
        "name": "Janice MacWhirr",
        "role": "Survey Team Leader",
        "career": "Officer",
        "talent": "Field Commander",
        "talent_text": (
            "Field Commander — You can use COMMAND to give orders in combat as a "
            "quick action instead of a full action."
        ),
        "personality": "Impatient",
        "age": "42",
        "sex": "Female",
        "android": False,
        "buddy": "Singleton",
        "rival": "Hirsch",
        "attrs": {"Strength": 3, "Agility": 2, "Wits": 4, "Empathy": 5},
        "skills": {
            "Observation": 2,
            "Ranged Combat": 2,
            "Command": 3,
            "Manipulation": 2,
            "Medical Aid": 1,
        },
        "health": 3,
        "resolve": 5,
        "signature": "Company ID Badge",
        "tiny_items": ["Comm Unit", "Personal Data Transmitter (implanted)"],
        "gear": [
            "M314 Motion Tracker (Air/Power 5, Weight 1)",
            "Seegson P-DAT (COMMAND +1, Weight ½)",
        ],
        "weapons": [],
        "agenda": (
            "You are a survey team leader and union organizer at Hadley's Hope, and "
            "you take your responsibilities very seriously. You expect your workers "
            "to do the same. It's hard enough with the Weyland-Yutani bastards "
            "breathing down your neck, but if you don't get help from the workers, "
            "what hope is there? At least some, like Singleton, are supportive, but "
            "Hirsch just can't seem to do what he's told."
        ),
        "source": "ALIEN Evolved Edition Starter Set — Player Characters",
    },
    {
        "id": "hld_hirsch",
        "story_id": "hopes_last_day",
        "name": "Morgan Hirsch",
        "role": "Security Officer",
        "career": "Colonial Marine",
        "career_note": "discharged",
        "talent": "Overkill",
        "talent_text": (
            "Overkill — When you roll 9 or higher on a panic roll, you can ignore "
            "the result and instead go into overkill. All other PCs in the same zone "
            "must make an immediate panic roll. While in overkill, you must attack "
            "your enemies on every turn and you cannot take cover, dodge, or defend "
            "yourself against attacks. The effect stops when you or all enemies in "
            "sight are broken."
        ),
        "personality": "Religious",
        "age": "49",
        "sex": "Male",
        "android": False,
        "buddy": "Sigg",
        "rival": "MacWhirr",
        "attrs": {"Strength": 5, "Agility": 4, "Wits": 3, "Empathy": 2},
        "skills": {
            "Close Combat": 3,
            "Heavy Machinery": 2,
            "Stamina": 2,
            "Ranged Combat": 3,
        },
        "health": 5,
        "resolve": 3,
        "signature": "Cross necklace",
        "tiny_items": ["Comm Unit", "Personal Data Transmitter (implanted)"],
        "gear": ["M4A3 Service Pistol Reload"],
        "weapons": [
            "M4A3 Service Pistol | Mod +2 | Dmg 2 | Range A | Ammo M (2) | Wt ½",
        ],
        "agenda": (
            "God has forsaken you, and you probably deserve it. When you went AWOL "
            "from the Colonial Marines and into hiding here ages ago, you knew "
            "Hadley's Hope would be your home for the rest of your life. The only "
            "downside is MacWhirr. She's your boss and never lets you forget it, "
            "although the young Singleton doesn't like you much either."
        ),
        "source": "ALIEN Evolved Edition Starter Set — Player Characters",
    },
    {
        "id": "hld_singleton",
        "story_id": "hopes_last_day",
        "name": "Hannah Singleton",
        "role": "Tractor Driver",
        "career": "Pilot",
        "talent": "Reckless",
        "talent_text": (
            "Reckless — You may take +1 stress level before making a skill roll, "
            "before pushing. You can push the roll normally, gaining another +1 "
            "stress level."
        ),
        "personality": "Self-sufficient",
        "age": "32",
        "sex": "Female",
        "android": False,
        "buddy": "MacWhirr",
        "rival": "Hirsch",
        "attrs": {"Strength": 4, "Agility": 5, "Wits": 2, "Empathy": 3},
        "skills": {
            "Close Combat": 2,
            "Mobility": 2,
            "Piloting": 2,
            "Ranged Combat": 1,
            "Observation": 3,
        },
        "health": 5,
        "resolve": 3,
        "signature": "Toy Dinosaur",
        "tiny_items": ["Comm Unit", "Personal Data Transmitter (implanted)"],
        "gear": [],
        "weapons": ["Knife | Mod +1 | Dmg 2 | Range A | Ammo A | Wt ½"],
        "agenda": (
            "You've stood on your own two feet for as long as you can remember. The "
            "only lesson your useless parents taught you was that life is hard, and "
            "you have to be harder. You want to advance by any means possible, and "
            "if that includes ignoring a few principles on the way, then so what? "
            "You have your Company orders, so pretend to like MacWhirr and pretend "
            "to dislike Hirsch."
        ),
        "source": "ALIEN Evolved Edition Starter Set — Player Characters",
    },
    {
        "id": "hld_sigg",
        "story_id": "hopes_last_day",
        "name": "Sonny Sigg",
        "role": "Science Officer",
        "career": "Scientist",
        "talent": "Xenomorphology",
        "talent_text": (
            "Xenomorphology — When facing an extraterrestrial creature of any kind, "
            "you may make an OBSERVATION roll (quick action). If successful, you "
            "realize a potential weakness of the creature, if it has any. If you "
            "fail, gain stress level +1. Only one attempt per xenomorph is allowed."
        ),
        "personality": "Curious",
        "age": "29",
        "sex": "Male",
        "android": False,
        "buddy": "Hirsch",
        "rival": "MacWhirr",
        "attrs": {"Strength": 2, "Agility": 4, "Wits": 4, "Empathy": 4},
        "skills": {
            "Comtech": 3,
            "Observation": 3,
            "Survival": 1,
            "Manipulation": 1,
            "Medical Aid": 2,
        },
        "health": 3,
        "resolve": 4,
        "signature": "Lab Coat",
        "tiny_items": ["Comm Unit", "Personal Data Transmitter (implanted)"],
        "gear": ["Personal Medkit (Weight ¼)"],
        "weapons": [
            "Seismic Survey Charge | Mod – | Dmg 3E | Range S | Ammo M (Single use) | Wt 1",
        ],
        "agenda": (
            "You love your job as a science officer, then those Weyland-Yutani "
            "inspection team scientists show up and treat you with thinly disguised "
            "contempt. Hadley's Hope is just a way station for you before moving on "
            "to bigger and better things. You like Hirsch as he has an open mind, "
            "but MacWhirr acts as if she owns the place, and you."
        ),
        "source": "ALIEN Evolved Edition Starter Set — Player Characters",
    },
    {
        "id": "hld_holroyd",
        "story_id": "hopes_last_day",
        "name": "Holroyd",
        "role": "Mechanic",
        "career": "Roughneck",
        "talent": "Resilient",
        "talent_text": (
            "Resilient — Roll for Strength (attribute only) any time you suffer "
            "damage. The roll does not count as an action. For every success you "
            "roll, one point of damage is eliminated."
        ),
        "personality": "Loyal",
        "age": "Looks to be in his 30s",
        "android": True,
        "buddy": "Hirsch",
        "rival": "Sigg",
        "attrs": {"Strength": 7, "Agility": 6, "Wits": 4, "Empathy": 3},
        "skills": {
            "Close Combat": 2,
            "Heavy Machinery": 1,
            "Stamina": 1,
            "Ranged Combat": 1,
            "Comtech": 2,
            "Observation": 2,
            "Medical Aid": 1,
        },
        "health": 7,
        "resolve": "",
        "signature": "",
        "tiny_items": ["Comm Unit", "Personal Data Transmitter (implanted)"],
        "gear": [],
        "weapons": ["Cutting Torch | Mod −1 | Dmg 3 | Range A | Ammo M (3) | Wt 1"],
        "agenda": (
            "You are a Weyland-Yutani android. You've been on LV-426 for two years "
            "now, and you're a technician known for getting on with things without "
            "complaining. You try to get along with everybody and overall that works "
            "fine. However, you think Sigg spends too much time griping and not "
            "enough working, and for some reason MacWhirr seems to dislike you."
        ),
        "source": "ALIEN Evolved Edition Starter Set — Player Characters",
    },
    # --- Rapture Protocol ---
    {
        "id": "rp_york",
        "story_id": "rapture_protocol",
        "name": "Benjamin York",
        "role": "Executive Officer",
        "career": "Officer",
        "talent": "Frontline Leader",
        "talent_text": (
            "Frontline Leader — You get +2 dice to COMMAND rolls to rally a broken "
            "character."
        ),
        "personality": "Lazy",
        "age": "43",
        "sex": "Male",
        "android": False,
        "buddy": "Weiss",
        "rival": "Martinez",
        "attrs": {"Strength": 3, "Agility": 3, "Wits": 4, "Empathy": 4},
        "skills": {
            "Close Combat": 1,
            "Heavy Machinery": 1,
            "Stamina": 1,
            "Piloting": 1,
            "Ranged Combat": 1,
            "Comtech": 1,
            "Observation": 1,
            "Command": 2,
            "Manipulation": 1,
        },
        "health": 3,
        "resolve": 4,
        "signature": "The ship's cat Mazarin",
        "tiny_items": ["Samani E-series Watch (SURVIVAL +1)"],
        "gear": ["Seegson P-DAT (COMMAND +1, Weight ½)"],
        "weapons": [],
        "agenda": (
            "You are the captain of the Fidanza. You didn't ask for the job but "
            "you've been thrust into the situation by the company, who needed a "
            "ranked flight officer at a moment's notice. You were waiting for the "
            "next ship to Earth where you were hoping to find a desk job but now "
            "you're in command of a mission. You just want to get the job done as "
            "quickly and painlessly as possible."
        ),
        "source": "ALIEN Evolved Edition — Rapture Protocol Player Characters",
    },
    {
        "id": "rp_witt",
        "story_id": "rapture_protocol",
        "name": "Isla Witt",
        "role": "Navigation Officer",
        "career": "Pilot",
        "talent": "Reckless",
        "talent_text": (
            "Reckless — You may take +1 stress level before making a skill roll, "
            "before pushing. You can push the roll normally, gaining another +1 "
            "stress level."
        ),
        "personality": "Nervous",
        "age": "33",
        "sex": "Female",
        "android": False,
        "buddy": "Jeffers",
        "rival": "Weiss",
        "attrs": {"Strength": 4, "Agility": 5, "Wits": 3, "Empathy": 2},
        "skills": {
            "Close Combat": 1,
            "Mobility": 1,
            "Piloting": 3,
            "Ranged Combat": 3,
            "Observation": 2,
        },
        "health": 5,
        "resolve": 3,
        "signature": "Last psych evaluation",
        "tiny_items": [],
        "gear": [],
        "weapons": ["Combat Knife | Mod +1 | Dmg 2 | Range A | Ammo A | Wt ½"],
        "agenda": (
            "Being a spacecraft pilot was your dream. You're skilled and reliable, "
            "and while a little hyper, you have a passion for the job. But your last "
            "psyche evaluation wasn't good. You are showing early signs of "
            "astrophobia, a fear of deep space, and if this is ever fully discovered "
            "you will lose flight status, so you've \"forgotten\" to attend the "
            "follow-up evaluations. It's no big deal, surely."
        ),
        "source": "ALIEN Evolved Edition — Rapture Protocol Player Characters",
    },
    {
        "id": "rp_martinez",
        "story_id": "rapture_protocol",
        "name": "Martina Martinez",
        "role": "Science Officer",
        "career": "Scientist",
        "talent": "Analysis",
        "talent_text": (
            "Analysis — You can roll for OBSERVATION to gain insight into alien "
            "artifacts or creatures that you examine. Success reduces the stress "
            "level of all other PCs in the same zone by 1, while failure increases "
            "their stress levels by 1."
        ),
        "personality": "Excitable",
        "age": "28",
        "sex": "Female",
        "android": False,
        "buddy": "Witt",
        "rival": "York",
        "attrs": {"Strength": 3, "Agility": 3, "Wits": 5, "Empathy": 3},
        "skills": {
            "Mobility": 2,
            "Comtech": 3,
            "Observation": 3,
            "Manipulation": 1,
            "Medical Aid": 1,
        },
        "health": 3,
        "resolve": 4,
        "signature": "Personal notebook",
        "tiny_items": [],
        "gear": ["Seegson System Diagnostic Device (COMTECH +2, Weight 1)"],
        "weapons": [],
        "agenda": (
            "You are a company woman through and through and you will always view a "
            "situation through its value to Weyland-Yutani. You are always pushing "
            "for that amazing find that will benefit your bank account and you are "
            "only aboard the USCSS Fidanza because no other ship was heading back "
            "to Earth. You are looking for that big breakthrough, the scientific "
            "find of the century that will make your name and set you up for life. "
            "You will step over – or on – anyone to get what you want."
        ),
        "source": "ALIEN Evolved Edition — Rapture Protocol Player Characters",
    },
    {
        "id": "rp_weiss",
        "story_id": "rapture_protocol",
        "name": "Eve Weiss",
        "role": "Medical Officer",
        "career": "Medic",
        "talent": "Field Medic",
        "talent_text": (
            "Field Medic — You get +2 dice when rolling for MEDICAL AID to give "
            "first aid."
        ),
        "personality": "Friendly",
        "age": "27",
        "sex": "Female",
        "android": False,
        "buddy": "York",
        "rival": "Jeffers",
        "attrs": {"Strength": 2, "Agility": 3, "Wits": 4, "Empathy": 5},
        "skills": {
            "Close Combat": 1,
            "Mobility": 2,
            "Stamina": 1,
            "Ranged Combat": 1,
            "Observation": 2,
            "Medical Aid": 3,
        },
        "health": 3,
        "resolve": 5,
        "signature": "Pendant in shape of a DNA string",
        "tiny_items": [],
        "gear": ["Surgical Kit (base damage 2, Weight 1)"],
        "weapons": ["Surgical Kit | Mod – | Dmg 2 | Range A | Ammo A | Wt 1"],
        "agenda": (
            "You are the medical officer on the Fidanza, and you're considered a "
            "friendly and understanding person who is well liked. Your glowing "
            "service record speaks for itself. You're always ready to offer a "
            "helping hand. There is good in everything and you're determined to "
            "bring a little light into the darkness by leading by example."
        ),
        "source": "ALIEN Evolved Edition — Rapture Protocol Player Characters",
    },
    {
        "id": "rp_jeffers",
        "story_id": "rapture_protocol",
        "name": "Dominic Jeffers",
        "role": "Engineer",
        "career": "Roughneck",
        "talent": "True Grit",
        "talent_text": (
            "True Grit — You can push a skill roll based on Strength twice. Stress "
            "level +1 for each push."
        ),
        "personality": "Boastful",
        "age": "51",
        "sex": "Male",
        "android": False,
        "buddy": "Martinez",
        "rival": "Witt",
        "attrs": {"Strength": 5, "Agility": 4, "Wits": 3, "Empathy": 2},
        "skills": {
            "Close Combat": 3,
            "Heavy Machinery": 3,
            "Stamina": 2,
            "Survival": 2,
        },
        "health": 5,
        "resolve": 3,
        "signature": "USS Fidanza cap",
        "tiny_items": [],
        "gear": [
            "Maintenance Jack (HEAVY MACHINERY +1, CLOSE COMBAT +1, Weight 1)",
        ],
        "weapons": ["Maintenance Jack | Mod +1 | Dmg 1 | Range A | Ammo A | Wt 1"],
        "agenda": (
            "Being the engineer means a heap of responsibility. You are highly "
            "competent at your job and a much sought-after engineer on many vessels, "
            "and you know it. Arrogance? It's not arrogance when you really are this "
            "good and it's not condescending to say so. You know how skilled you are "
            "and your tiny drinking problem isn't a flaw, it's just something that "
            "keeps you on your toes. This sudden order to get on the USCSS Fidanza "
            "may have left you no time to get enough booze for the trip but you'll "
            "be fine, you're sure. You'll have to do whatever you can to find some."
        ),
        "source": "ALIEN Evolved Edition — Rapture Protocol Player Characters",
    },
]

PREGEN_BY_ID = {pc["id"]: pc for pc in PREGEN_PCS}


def pregen_groups() -> list[dict[str, Any]]:
    """Optgroups for Characters: story title → PCs (order matches Stories)."""
    order = ("hopes_last_day", "rapture_protocol")
    grouped: dict[str, list[dict[str, str]]] = {sid: [] for sid in order}
    for pc in PREGEN_PCS:
        sid = pc["story_id"]
        entry: dict[str, str] = {
            "id": pc["id"],
            "name": pc["name"],
            "role": pc.get("role") or "",
            "career": pc["career"],
        }
        portrait = pc.get("portrait") or portrait_relpath(PORTRAIT_GAME, pc["id"])
        if portrait:
            entry["portrait"] = portrait
        grouped.setdefault(sid, []).append(entry)
    return [
        {
            "story_id": sid,
            "label": _story_group_title(sid),
            "pcs": grouped.get(sid, []),
        }
        for sid in order
        if grouped.get(sid)
    ]


def resolve_pregen_pc(pregen_id: str | None) -> dict[str, Any] | None:
    if pregen_id is None or pregen_id in ("", "__NONE__", "None"):
        return None
    raw = str(pregen_id).strip()
    if raw.startswith("pregen:"):
        raw = raw.split(":", 1)[1].strip()
    if raw in ("__RANDOM__", "Random"):
        return random.choice(PREGEN_PCS) if PREGEN_PCS else None
    return PREGEN_BY_ID.get(raw)


def format_pregen_pc_for_prompt(pc: dict[str, Any]) -> str:
    """GM-facing stamp for a cinematic booklet PC selected in Stories."""
    story_title = _story_group_title(pc.get("story_id") or "")
    attrs = pc.get("attrs") or {}
    skills = pc.get("skills") or {}
    skill_bits = ", ".join(f"{k} {v}" for k, v in skills.items()) or "—"
    gear = list(pc.get("tiny_items") or []) + list(pc.get("gear") or [])
    weapons = list(pc.get("weapons") or [])
    nature = "Synthetic" if pc.get("android") else "Human"
    return "\n".join([
        "- FROM CINEMATIC PREGEN PC (official player-characters booklet; "
        "do not invent a different career, agenda, or gear loadout):",
        f"- Name: {pc.get('name') or '—'} — {pc.get('role') or '—'} "
        f"({pc.get('career') or 'Career TBD'}"
        f"{f'; / {pc.get('career_note')}' if pc.get('career_note') else ''})",
        f"  * Story booklet: {story_title}",
        "  * "
        + nature
        + (f" · {pc.get('sex')}" if pc.get("sex") else "")
        + (f" · Age {pc.get('age')}" if pc.get("age") else "")
        + (f" · Personality: {pc.get('personality')}" if pc.get("personality") else ""),
        f"  * Attributes: STR {attrs.get('Strength', '—')} · AGL {attrs.get('Agility', '—')} · "
        f"WIT {attrs.get('Wits', '—')} · EMP {attrs.get('Empathy', '—')}",
        f"  * Health: {pc.get('health', '—')} | Resolve: {pc.get('resolve', '—')}",
        f"  * Skills: {skill_bits}",
        f"  * Talent: {(pc.get('talent_text') or pc.get('talent') or '—')[:400]}",
        f"  * Buddy: {pc.get('buddy') or '—'} | Rival: {pc.get('rival') or '—'}",
        f"  * Signature: {pc.get('signature') or '—'}",
        f"  * Gear: {', '.join(gear)[:500] if gear else '—'}",
        f"  * Weapons: {'; '.join(weapons)[:400] if weapons else '—'}",
        f"  * Agenda: {(pc.get('agenda') or '—')[:600]}",
        f"  * Source: {pc.get('source') or 'official player characters booklet'}",
    ])


def public_character_pregens() -> list[dict[str, Any]]:
    """Flat list for Stories character selects (value = pregen:<id>)."""
    out: list[dict[str, Any]] = []
    for pc in PREGEN_PCS:
        out.append({
            "id": pc["id"],
            "value": f"pregen:{pc['id']}",
            "name": pc["name"],
            "label": pc["name"],
            "role": pc.get("role") or "",
            "career": pc.get("career") or "",
            "story_id": pc.get("story_id") or "",
            "story_title": _story_group_title(pc.get("story_id") or ""),
        })
    return out


def generate_from_pregen(
    pregen_id: str | None,
    *,
    char_type: str = "PC",
) -> dict[str, Any] | None:
    """Build a full Alien character dict from a cinematic pregen PC sheet."""
    pc = resolve_pregen_pc(pregen_id)
    if not pc:
        return None

    attrs = dict(pc["attrs"])
    skills = {k: int(v) for k, v in (pc.get("skills") or {}).items() if v}
    health = pc.get("health")
    if health is None:
        health = math.ceil((attrs["Strength"] + attrs["Agility"]) / 2)
    resolve = pc.get("resolve")
    if resolve is None or resolve == "":
        resolve_str = ""
        if not pc.get("android"):
            resolve_str = str(math.ceil((attrs["Wits"] + attrs["Empathy"]) / 2))
    else:
        resolve_str = str(resolve)

    career = pc["career"]
    career_display = career
    if pc.get("career_note"):
        career_display = f"{career} ({pc['career_note']})"

    story_title = _story_group_title(pc["story_id"])
    inventory_items: list[str] = []
    inventory_items.extend(pc.get("tiny_items") or [])
    inventory_items.extend(pc.get("gear") or [])
    inventory_items.extend(pc.get("weapons") or [])
    inventory = "\n".join(f"{i + 1}. {item}" for i, item in enumerate(inventory_items))

    extra_notes = [
        f"Pregenerated PC — {story_title}",
        f"Source: {pc.get('source') or 'official player characters booklet'}",
        f"Role: {pc.get('role') or '—'}",
        f"Age: {pc.get('age') or '—'}",
        f"Personality: {pc.get('personality') or '—'}",
    ]
    if pc.get("career_note"):
        extra_notes.append(f"Career note: {pc['career_note']}")
    if pc.get("talent_text"):
        extra_notes.append(f"Talent: {pc['talent_text']}")

    android = bool(pc.get("android"))
    sex_text = pc.get("sex") if pc.get("sex") in SEX_OPTIONS else ""
    nature_text = "Synthetic" if android else "Human"
    stress = "0"
    if android:
        stress = "0 — android / no stress / never push"
        extra_notes.append(
            "Android: cannot push skill rolls; no stress or panic; damage is handled as a synthetic."
        )
    if sex_text:
        extra_notes.append(f"Sex: {sex_text}")
    extra_notes.append(f"Human or Synthetic: {nature_text}")
    if char_type == "NPC":
        stress = "NPC — no stress / never push" if not android else stress
        extra_notes.append("NPC: GM does not track stress unless the scene needs a roll.")

    talent_name = pc.get("talent") or ""
    notes = (
        f"Career: {career_display}\n"
        f"Role: {pc.get('role') or '—'}\n"
        f"Story: {story_title}\n"
        f"Encumbrance limit: Strength × 2 = {attrs['Strength'] * 2}\n\n"
        f"INVENTORY\n{inventory or '(none listed)'}\n"
    )
    if extra_notes:
        notes += "\n" + "\n".join(extra_notes)

    weapons_text = "\n".join(pc.get("weapons") or [])
    tiny = ", ".join(pc.get("tiny_items") or [])
    talent_line = talent_name
    if pc.get("talent_text"):
        talent_line = pc["talent_text"]
    if tiny:
        talent_line = f"{talent_line}\nTiny items: {tiny}" if talent_line else f"Tiny items: {tiny}"

    sheet: dict[str, Any] = {
        "Appearance": pc.get("personality") or "",
        "Age": pc.get("age") or "",
        "Personality": pc.get("personality") or "",
        "Role": pc.get("role") or "",
        "Sex": sex_text or "",
        "Human_Or_Synthetic": nature_text,
        "Buddy": pc.get("buddy") or "",
        "Rival": pc.get("rival") or "",
        "Signature_Item": pc.get("signature") or "",
        "Personal_Agenda": pc.get("agenda") or "",
        "Framework": "",
        "Homeworld": "",
        "Career_Talent": talent_name,
        "General_Talent": "",
        "Resolve": resolve_str,
        "XP": "0",
        "Story_Points": "0",
        "Cash": "",
        "Air": "",
        "Power": "",
        "Pregen_Id": pc["id"],
        "Pregen_Story": story_title,
        "attr_Strength": str(attrs["Strength"]),
        "attr_Agility": str(attrs["Agility"]),
        "attr_Wits": str(attrs["Wits"]),
        "attr_Empathy": str(attrs["Empathy"]),
        "talents": talent_line,
        "weapons": weapons_text,
        "Strength": str(attrs["Strength"]),
        "Agility": str(attrs["Agility"]),
        "Wits": str(attrs["Wits"]),
        "Empathy": str(attrs["Empathy"]),
    }
    for skill_name, level in skills.items():
        form = SKILL_KEYS.get(skill_name)
        if not form:
            continue
        sheet[f"skill_{form}"] = str(level)
        sheet[form] = str(level)

    portrait = pc.get("portrait") or portrait_relpath(PORTRAIT_GAME, pc["id"])
    if portrait:
        sheet["Portrait"] = portrait
        notes = (
            notes.rstrip()
            + f"\nPortrait art (app static path): /static/{portrait}\n"
        )

    built: dict[str, Any] = {
        "name": pc["name"],
        "game": "Alien",
        "char_type": char_type if char_type in ("PC", "NPC") else "PC",
        "career": career_display,
        "health": str(health),
        "stress": stress,
        "notes": notes,
        "sheet": sheet,
    }
    if portrait:
        built["portrait"] = portrait
    return built


def d6() -> int:
    return random.randint(1, 6)


def d3() -> int:
    return random.randint(1, 3)


def roll_attr_die() -> int:
    while True:
        n = random.randint(1, 6)
        if 2 <= n <= 5:
            return n


def pick_two(options: list[str]) -> list[str]:
    a = random.choice(options)
    b = random.choice(options)
    if a == b:
        return [a]
    return [a, b]


def random_attributes(key: str) -> dict[str, int]:
    scores = [roll_attr_die() for _ in range(4)]
    fives = [s for s in scores if s == 5]
    if len(fives) > 1:
        scores.remove(5)
        assigned = {key: 5}
        others = [a for a in ATTRS if a != key]
        random.shuffle(scores)
        for attr, val in zip(others, scores):
            assigned[attr] = val
        return assigned
    scores.sort(reverse=True)
    assigned = {key: scores[0]}
    rest = scores[1:]
    others = [a for a in ATTRS if a != key]
    random.shuffle(others)
    for attr, val in zip(others, rest):
        assigned[attr] = val
    return assigned


def _parse_int_map(
    raw: dict[str, Any] | None,
    *,
    keys: tuple[str, ...] | list[str],
    lo: int,
    hi: int,
) -> dict[str, int] | None:
    """Return parsed scores when every key is a legal int in [lo, hi]; else None."""
    if not raw:
        return None
    out: dict[str, int] = {}
    for key in keys:
        val = raw.get(key)
        if val in (None, "", "__RANDOM__", "__NONE__"):
            return None
        try:
            n = int(val)
        except (TypeError, ValueError):
            return None
        if n < lo or n > hi:
            return None
        out[key] = n
    return out


def point_buy_attributes(
    key: str,
    *,
    attr_scores: dict[str, Any] | None = None,
) -> dict[str, int]:
    """14-point buy: key up to 5, others 2–4, total 14. Invalid player picks → random legal."""
    parsed = _parse_int_map(attr_scores, keys=ATTRS, lo=2, hi=5)
    if parsed is not None:
        total = sum(parsed.values())
        key_ok = parsed.get(key, 0) <= 5
        others_ok = all(
            (a == key and 2 <= v <= 5) or (a != key and 2 <= v <= 4)
            for a, v in parsed.items()
        )
        if total == 14 and key_ok and others_ok and key in parsed:
            return {a: parsed[a] for a in ATTRS}
    combos = [
        (a, b, c)
        for a in range(2, 5)
        for b in range(2, 5)
        for c in range(2, 5)
        if a + b + c == 9
    ]
    extra = random.choice(combos)
    assigned = {key: 5}
    others = [a for a in ATTRS if a != key]
    random.shuffle(others)
    for attr, val in zip(others, extra):
        assigned[attr] = val
    return assigned


def apply_android(attrs: dict[str, int], method: str, key: str) -> dict[str, int]:
    out = dict(attrs)
    if method == "random":
        out["Strength"] = out.get("Strength", 2) + 2
        out["Wits"] = out.get("Wits", 2) + 2
        out["Empathy"] = max(1, out.get("Empathy", 2) - 1)
        return out
    boost = [a for a in ATTRS]
    random.shuffle(boost)
    for attr in boost[:2]:
        cap = 8 if attr == key else 7
        out[attr] = min(cap, out[attr] + 3)
    return out


def spend_skills(
    career_skills: list[str],
    *,
    key_skill: str | None = None,
    skill_mode: str = "random",
    level2_skills: list[str | None] | None = None,
    level1_skills: list[str | None] | None = None,
) -> dict[str, int]:
    """10 skill points: career 3/2/2 + three non-career at 1. Allocate honors legal picks."""
    levels = {name: 0 for name in SKILL_KEYS}
    career = [s for s in career_skills if s in SKILL_KEYS]
    if not career:
        career = list(SKILL_KEYS.keys())[:3]

    mode = (skill_mode or "random").strip().lower()
    if mode in ("allocate", "player", "pick", "choose"):
        chosen_key = key_skill if key_skill in career else None
        if not chosen_key:
            chosen_key = random.choice(career)
        levels[chosen_key] = 3

        lvl2: list[str] = []
        for raw in level2_skills or []:
            if not raw or raw in ("", "__RANDOM__", "__NONE__"):
                continue
            if raw in career and raw != chosen_key and raw not in lvl2:
                lvl2.append(raw)
            if len(lvl2) >= 2:
                break
        remain_career = [s for s in career if s != chosen_key and s not in lvl2]
        need = max(0, 2 - len(lvl2))
        if need and remain_career:
            lvl2.extend(random.sample(remain_career, k=min(need, len(remain_career))))
        for s in lvl2[:2]:
            levels[s] = 2

        lvl1: list[str] = []
        non_career = [s for s in SKILL_KEYS if s not in career]
        for raw in level1_skills or []:
            if not raw or raw in ("", "__RANDOM__", "__NONE__"):
                continue
            if raw in non_career and raw not in lvl1:
                lvl1.append(raw)
            if len(lvl1) >= 3:
                break
        remain_gen = [s for s in non_career if s not in lvl1]
        need_g = max(0, 3 - len(lvl1))
        if need_g and remain_gen:
            lvl1.extend(random.sample(remain_gen, k=min(need_g, len(remain_gen))))
        for s in lvl1[:3]:
            levels[s] = 1
        return {k: v for k, v in levels.items() if v}

    keys = list(career)
    if key_skill in keys:
        keys.remove(key_skill)
        keys = [key_skill] + keys
    else:
        random.shuffle(keys)
    pattern = [3, 2, 2]
    for skill, pts in zip(keys, pattern):
        levels[skill] = pts
    remaining = 10 - sum(pattern)
    others = [s for s in SKILL_KEYS if s not in career]
    random.shuffle(others)
    for skill in others[:remaining]:
        levels[skill] = 1
    return {k: v for k, v in levels.items() if v}


def _pick_or_random(value: str | None, options: list[str]) -> str:
    if value and value in options:
        return value
    return random.choice(options)


def _resolve_optional(value: str | None, options: list[str]) -> str | None:
    """None / blank / __NONE__ → None; __RANDOM__ → random; else exact if valid."""
    if value is None or value in ("", "__NONE__", "None"):
        return None
    if value in ("__RANDOM__", "Random"):
        return random.choice(options) if options else None
    if value in options:
        return value
    return None


def form_catalog() -> dict[str, Any]:
    """Lists for Characters form + sheet pickers."""
    from generators.class_type_summaries import for_class

    return {
        "careers": list(CAREERS.keys()),
        "frameworks": list(FRAMEWORKS),
        "sexes": list(SEX_OPTIONS),
        "human_or_synthetic": list(HUMAN_OR_SYNTHETIC_OPTIONS),
        "skills": list(SKILLS),
        "general_talents": list(GENERAL_TALENTS),
        "homeworlds": list(HOMEWORLDS),
        "gear": list(GEAR_CATALOG),
        "pregen_groups": pregen_groups(),
        "attributes": list(ATTRS),
        "skill_modes": [
            {"id": "random", "label": "Random — auto-spend 10 skill points"},
            {"id": "allocate", "label": "Player allocate — pick career / general skills"},
        ],
        "career_data": {
            name: {
                "talents": list(data["talents"]),
                "names": list(data["names"]),
                "looks": list(data["looks"]),
                "agendas": list(data["agendas"]),
                "signature": list(data["signature"]),
                "gear": list(data["gear"]),
                "skills": list(data["skills"]),
                "key": data["key"],
                "summary": for_class("alien", name, data),
            }
            for name, data in CAREERS.items()
        },
    }


def generate(
    *,
    career_name: str | None = None,
    char_type: str = "PC",
    android: bool = False,
    method: str = "random",
    framework: str | None = None,
    talent: str | None = None,
    general_talent: str | None = None,
    homeworld: str | None = None,
    pc_name: str | None = None,
    name: str | None = None,
    sex: str | None = None,
    human_or_synthetic: str | None = None,
    appearance: str | None = None,
    agenda: str | None = None,
    signature: str | None = None,
    gear1: str | None = None,
    gear2: str | None = None,
    extra_gear: str | None = None,
    key_skill: str | None = None,
    pregen_id: str | None = None,
    attr_scores: dict[str, Any] | None = None,
    skill_mode: str = "random",
    level2_skills: list[str | None] | None = None,
    level1_skills: list[str | None] | None = None,
) -> dict[str, Any]:
    if pregen_id and pregen_id not in ("", "__NONE__", "None"):
        built = generate_from_pregen(pregen_id, char_type=char_type)
        if built:
            return built

    name_key = career_name if career_name in CAREERS else random.choice(list(CAREERS))
    career = CAREERS[name_key]
    key = career["key"]

    nature_text = _resolve_optional(human_or_synthetic, list(HUMAN_OR_SYNTHETIC_OPTIONS))
    if nature_text is None and android:
        # Legacy checkbox / callers that only pass android=True.
        nature_text = "Synthetic"
    android = nature_text == "Synthetic"

    sex_text = _resolve_optional(sex, list(SEX_OPTIONS))

    if method == "random":
        attrs = random_attributes(key)
    else:
        attrs = point_buy_attributes(key, attr_scores=attr_scores)
    if android:
        attrs = apply_android(attrs, method, key)

    chosen_key_skill = key_skill if key_skill in career["skills"] else None
    skills = spend_skills(
        career["skills"],
        key_skill=chosen_key_skill,
        skill_mode=skill_mode,
        level2_skills=level2_skills,
        level1_skills=level1_skills,
    )
    health = math.ceil((attrs["Strength"] + attrs["Agility"]) / 2)
    resolve = math.ceil((attrs["Wits"] + attrs["Empathy"]) / 2)
    cash = d6() * career["cash"]

    talent_name = _pick_or_random(talent, list(career["talents"]))
    general = _resolve_optional(general_talent, list(GENERAL_TALENTS))
    talent_line = talent_name
    if general:
        talent_line = f"{talent_name}; {general}"

    typed_name = (name or "").strip()
    if typed_name:
        chosen_name = typed_name
    elif pc_name and pc_name not in ("", "__RANDOM__"):
        chosen_name = pc_name.strip()
    else:
        chosen_name = random.choice(career["names"])
    if android and "(synthetic)" not in chosen_name.lower():
        chosen_name = chosen_name + " (synthetic)"

    if appearance and appearance not in ("", "__RANDOM__"):
        appearance_text = appearance
    else:
        appearance_text = ", ".join(pick_two(career["looks"]))

    agenda_text = _pick_or_random(agenda, list(career["agendas"]))
    signature_text = _pick_or_random(signature, list(career["signature"]))

    career_gear = list(career["gear"])
    g1 = _pick_or_random(gear1, career_gear)
    remaining_gear = [g for g in career_gear if g != g1] or career_gear
    g2 = _pick_or_random(gear2, remaining_gear)
    gear = [g1] if g1 == g2 else [g1, g2]
    extra = _resolve_optional(extra_gear, list(GEAR_CATALOG))
    if extra and extra not in gear:
        gear = list(gear) + [extra]
    if any(any(w in g.lower() for w in WEAPONISH) for g in gear):
        gear = list(gear) + ["Two full reloads for starting weapon"]
    gear.append("Uniform or civilian clothing")

    framework_text = _resolve_optional(framework, list(FRAMEWORKS))
    homeworld_text = _resolve_optional(homeworld, list(HOMEWORLDS))

    stress = "0"
    extra_notes = []
    if framework_text:
        extra_notes.append(f"Campaign framework: {framework_text}")
    if homeworld_text:
        extra_notes.append(f"Homeworld / colony: {homeworld_text}")
    if sex_text:
        extra_notes.append(f"Sex: {sex_text}")
    if nature_text:
        extra_notes.append(f"Human or Synthetic: {nature_text}")
    if general:
        extra_notes.append(f"General talent: {general}")
    if char_type == "NPC":
        stress = "NPC — no stress / never push"
        extra_notes.append("NPC: GM does not track stress unless the scene needs a roll.")
    if android:
        extra_notes.append(
            "Android: cannot push skill rolls; no stress or panic; damage is handled as a synthetic."
        )

    inventory = "\n".join(f"{i+1}. {item}" for i, item in enumerate(gear))
    notes = (
        f"Career: {name_key}\n"
        f"Key attribute: {key}\n"
        f"Key skills: {', '.join(career['skills'])}\n"
        f"Career talent: {talent_name}\n"
        f"Encumbrance limit: Strength × 2 = {attrs['Strength'] * 2}\n"
        f"W-Y dollars: ${cash}\n\n"
        f"INVENTORY\n{inventory}\n"
    )
    if extra_notes:
        notes += "\n" + "\n".join(extra_notes)

    sheet: dict[str, Any] = {
        "Appearance": appearance_text,
        "Sex": sex_text or "",
        "Human_Or_Synthetic": nature_text or "",
        "Buddy": "Assign at the table",
        "Rival": "Assign at the table",
        "Signature_Item": signature_text,
        "Personal_Agenda": agenda_text,
        "Framework": framework_text or "",
        "Homeworld": homeworld_text or "",
        "Career_Talent": talent_name,
        "General_Talent": general or "",
        "Resolve": str(resolve),
        "XP": "0",
        "Story_Points": "0",
        "Cash": f"${cash}",
        "Air": "",
        "Power": "",
        "attr_Strength": str(attrs["Strength"]),
        "attr_Agility": str(attrs["Agility"]),
        "attr_Wits": str(attrs["Wits"]),
        "attr_Empathy": str(attrs["Empathy"]),
        "talents": talent_line,
        "weapons": "\n".join(
            g
            for g in gear
            if any(w in g.lower() for w in WEAPONISH)
            or "armor" in g.lower()
            or "suit" in g.lower()
        ),
        "Strength": str(attrs["Strength"]),
        "Agility": str(attrs["Agility"]),
        "Wits": str(attrs["Wits"]),
        "Empathy": str(attrs["Empathy"]),
    }
    for skill_name, level in skills.items():
        form = SKILL_KEYS[skill_name]
        sheet[f"skill_{form}"] = str(level)
        sheet[form] = str(level)

    return {
        "name": chosen_name,
        "game": "Alien",
        "char_type": char_type if char_type in ("PC", "NPC") else "PC",
        "career": name_key,
        "health": str(health),
        "stress": stress,
        "notes": notes,
        "sheet": sheet,
    }
