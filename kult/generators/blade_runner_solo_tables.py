"""Blade Runner RPG — Solo Mode Asset Pack tables (Free League).

Source: Blade Runner Asset Pack Solo Mode (Case File tables + Solo procedures).
Used by Stories so Gemini can ask the player to roll, then interpret results.
"""

from __future__ import annotations

from typing import Any

# Case Briefing — Solo Mode pp.016–017 (also matches StoryGen Case Generator briefing)
ASSIGNMENTS = [
    "Assault",
    "Black Market",
    "Blackmail",
    "Corporate Assassination",
    "Corporate Espionage",
    "Corporate Fraud",
    "Extortion",
    "Kidnapping",
    "Missing Person",
    "Murder",
    "Mysterious Death",
    "Police Corruption",
    "Political Scandal",
    "Rebellion / Extremism",
    "Retirement Order",
    "Robbery",
    "Sabotage",
    "Smuggling / Trafficking",
    "Terrorism",
    "Vigilantism",
]

RELEVANCES = [
    "Replicant is a victim",
    "Replicant is a key witness or accuser",
    "Replicant is a suspect",
    "Replicant is an accomplice",
    "Replicant is a consultant on the case",
    "Involves Replicant tech",
    "Involves animoid tech",
    "Involves Human Supremacists",
    "Involves the Replicant Underground",
    "Involves Replicant sympathizers",
    "Involves Wallace Corp interests",
    "Involves a fellow Blade Runner",
]

INITIAL_COMPLICATIONS = [
    "Requires unusual discretion or secrecy",
    "Heavy-handed corporate oversight",
    "High-profile media scrutiny",
    "Rival investigator or agency is always on the case",
    "Compromised crime scene or evidence",
    "Outside your usual jurisdiction or expertise",
    "Classified or redacted details – above your pay grade",
    "Previous investigator killed or missing",
    "Involves a notorious criminal faction or person",
    "Involves an influential or powerful person",
    "Cold case",
    "Time-sensitive deadline",
]

PERSONAL_HOOKS = [
    "Involves an aspect of your key memory",
    "Involves one of your old cases",
    "Involves a past mistake or regret",
    "Involves a fellow investigator or mentor",
    "Involves a personal vice",
    "Involves your strongly held principles or beliefs",
    "Involves a former lover",
    "Involves someone you owe a debt or favor to",
    "Involves a death or loss from your past",
    "Involves professional risk or opportunities",
    "Involves a personal interest or obsession",
    "Involves your key relationship",
]

# Scene Categories — Solo Mode p.007 (who/what activity advances the case)
SCENE_CATEGORIES = [
    {"n": 1, "name": "Confront", "detail": "Overcome a potentially violent confrontation"},
    {"n": 2, "name": "Canvass", "detail": "Survey an area or community"},
    {"n": 3, "name": "Consult", "detail": "Seek expert insight or outside perspective"},
    {"n": 4, "name": "Examine", "detail": "Analyze evidence closely for details"},
    {"n": 5, "name": "Infiltrate", "detail": "Enter a location covertly to gather information"},
    {"n": 6, "name": "Pursue", "detail": "Chase a person or vehicle"},
    {"n": 7, "name": "Question", "detail": "Interview or interrogate a person"},
    {"n": 8, "name": "Research", "detail": "Gather data or correlate findings"},
    {"n": 9, "name": "Search", "detail": "Inspect a location for clues"},
    {"n": 10, "name": "Surveil", "detail": "Observe a location or person over time"},
    {"n": 11, "name": "Survive", "detail": "Overcome a physical danger or harsh environment"},
    {"n": 12, "name": "Trail", "detail": "Follow a person or vehicle"},
]

# Scene Check — Solo Mode p.008 (D8)
SCENE_CHECKS = [
    {"n": 1, "name": "Complicated", "detail": "Extra time, resources, risk, or disadvantage on top of skill rolls"},
    {"n": "2-5", "name": "Challenging", "detail": "Requires one or more skill rolls to proceed"},
    {"n": "6-7", "name": "Routine", "detail": "Possible without a roll, or a straightforward roll"},
    {"n": 8, "name": "Favorable", "detail": "Advantage, unexpected opening, or soft landing"},
]

# Question Check — Solo Mode p.009 (D10)
QUESTION_CHECKS = [
    {"n": 1, "name": "Extreme no", "detail": "Definitive no, or no with a painful twist"},
    {"n": "2-5", "name": "No", "detail": "No"},
    {"n": "6-9", "name": "Yes", "detail": "Yes"},
    {"n": 10, "name": "Extreme yes", "detail": "Definitive yes, or yes with a surprising twist"},
]

CIPHER_METHODS = [
    "Abandon", "Aid", "Attack", "Betray", "Bribe", "Capture", "Change", "Chase",
    "Command", "Conceal", "Conspire", "Control", "Create", "Deceive", "Defy", "Demand",
    "Destroy", "Discover", "Endure", "Escape", "Fight", "Flee", "Hunt", "Infiltrate",
    "Investigate", "Manipulate", "Persuade", "Preserve", "Protect", "Resist", "Reveal",
    "Sabotage", "Sacrifice", "Search", "Seduce", "Threaten",
]

CIPHER_FOCUSES = [
    "Authority", "Connection", "Corruption", "Crime", "Death", "Dream", "Duty", "Fear",
    "Freedom", "Greed", "Guilt", "Hate", "Hope", "Identity", "Justice", "Law",
    "Life", "Location", "Loss", "Love", "Loyalty", "Memory", "Obsession", "Passion",
    "Power", "Rebellion", "Secret", "Surveillance", "Technology", "Temptation", "Time",
    "Trust", "Truth", "Vice", "Victim", "Violence",
]

CLUE_MEANINGS = [
    "Involves your personal experiences or memories",
    "Contradicts a previous fact or clue",
    "Affirms a previous fact or clue",
    "Connects to a known location",
    "Connects to a new location",
    "Connects to a known person",
    "Connects to an unknown or mysterious person",
    "Is mysterious, but intriguing",
]

CLUE_DESCRIPTORS = [
    "Altered", "Contradictory", "Corrupted", "Counterfeit", "Disguised", "Disturbed",
    "Familiar", "Flawed", "Hidden", "Marked", "Misplaced", "Missing", "Obvious",
    "Partial", "Replaced", "Residual", "Ruined", "Sensitive", "Subtle", "Unexpected",
]

CLUE_TYPES = [
    "Ammunition", "Body", "Book/magazine", "Container", "Credentials", "Device",
    "Document", "Furnishing", "Garment", "ID card", "Jewelry", "Key", "Map",
    "Marking/stain", "Memento", "Message", "Note", "Photograph", "Print/track",
    "Recording", "Substance", "Symbol/logo", "Tool", "Weapon",
]

CHARACTER_SPHERES = [
    "Commerce", "Craftsmanship", "Crime", "Entertainment", "Espionage", "Ideology",
    "Labor", "Law", "Media", "Medicine", "Politics", "Science", "Security",
    "Street life", "Technology", "Warfare",
]

CHARACTER_TRAITS = [
    "Aged", "Aggressive", "Alluring", "Aloof", "Argumentative", "Arrogant", "Athletic",
    "Charming", "Curt", "Demanding", "Desperate", "Eccentric", "Evasive", "Fearful",
    "Fidgety", "Flirty", "Forlorn", "Glamorous", "Gruff", "Harried", "Helpful",
    "High-strung", "Inquisitive", "Intimidating", "Passive", "Polished", "Ruthless",
    "Scarred", "Secretive", "Suspicious", "Tattooed", "Uncanny", "Unkempt", "Unserious",
    "Violent", "Youthful",
]

LOCATION_ENVIRONMENTS = [
    "Abandoned", "Bleak", "Blocked", "Breached", "Chaotic", "Claustrophobic", "Cluttered",
    "Confined", "Crowded", "Damaged", "Dangerous", "Dark", "Decaying", "Empty", "Familiar",
    "Garish", "Hazy", "Hidden", "Isolated", "Large", "Lavish", "Luxurious", "Maze-like",
    "Neon-lit", "Noisy", "Open", "Rain-soaked", "Ruined", "Safe", "Secret", "Silent",
    "Simple", "Small", "Stinking", "Subsurface", "Towering",
]

LOCATION_PLACES = [
    "Alley", "Apartment", "Arcade", "Bank", "Bar", "Bazaar", "Casino", "Clinic", "Club",
    "Construction site", "Data Center", "Dock", "Facility", "Factory", "Garage",
    "Headquarters", "Home", "Hospital", "Hotel", "Lab", "Library", "Lobby", "Monument",
    "Municipal building", "Nightclub", "Office", "Restaurant", "Rooftop", "Ruin",
    "Safehouse", "Shop", "Street", "Transit hub", "Tunnel", "Viaduct", "Warehouse",
]

COUNTDOWN_EVENTS = [
    {"n": 1, "name": "Accusation", "examples": "Implicated or framed; secrets or misconduct revealed"},
    {"n": 2, "name": "Betrayal", "examples": "Ally reveals true motive; traitor moves; sabotage from within"},
    {"n": 3, "name": "Confrontation", "examples": "Ambushed, pursued, snatched"},
    {"n": 4, "name": "Development", "examples": "New evidence; another victim; witness comes forward"},
    {"n": 5, "name": "Disaster", "examples": "Violence breaks out; collision or explosion; mass casualties"},
    {"n": 6, "name": "Diversion", "examples": "False lead; wild goose chase; drawn into a trap"},
    {"n": 7, "name": "Entanglement", "examples": "Key relationship endangered; old debt; personal vice trouble"},
    {"n": 8, "name": "Interference", "examples": "Bribe or coercion; access lost; taken off the case"},
    {"n": 9, "name": "Loss", "examples": "Evidence stolen/destroyed; key person missing; safehouse burned"},
    {"n": 10, "name": "Pressure", "examples": "Higher-ups push; new deadline; media amps up"},
    {"n": 11, "name": "Summons", "examples": "Authority demands presence; witness has news; connection asks to meet"},
    {"n": 12, "name": "Threat", "examples": "Cryptic message; home/vehicle ransacked; warned off the case"},
]

DOWNTIME_HOME = [
    "You experience a dream related to the current case.",
    "You experience a dream in which you relive your key memory — with a crucial difference.",
    "You are contacted or visited by someone involved in the current case.",
    "You are contacted or visited by someone involved in an old case.",
    "You receive a cryptic message or delivery.",
    "You catch sight of a device or person surveilling your home.",
    "Media reports reveal an unexpected aspect of the current case.",
    "You are contacted or visited by your key relationship or other connection. They need something.",
    "Outside your home, cops swarm to a nearby incident.",
    "A noise or disturbance interrupts a restless sleep.",
    "Time passes without your awareness, hours slipping by.",
    "You find comfort in solitude. Heal an extra point of stress.",
]

DOWNTIME_STREET = [
    "You catch a glimpse of someone or something involved in the current case.",
    "You spot some element of your key memory in the streets.",
    "You are confronted by someone involved in the current case.",
    "You are confronted by someone involved in an old case.",
    "You encounter a stranger who delivers a message or warning.",
    "You catch sight of someone watching or following you.",
    "You encounter an advertisement that evokes an aspect of the current case.",
    "You encounter your key relationship or other connection. They need something.",
    "You come upon a crime scene or the aftermath of an incident.",
    "You are caught in a dangerous encounter or disturbance.",
    "You find yourself in an unfamiliar location, barely remembering the path that led you there.",
    "You find comfort or companionship among the crowds. Heal an extra point of stress.",
]


def format_oracle_reference() -> str:
    """Full lookup block stamped into the Gemini prompt."""
    lines = [
        "=== SOLO MODE / CASE GENERATOR ORACLE TABLES (LOCKED LOOKUP) ===",
        "Sources: Blade Runner Asset Pack — Solo Mode + Case File / Case Generator briefing tables.",
        "When the player reports a roll, match it to the matching table below and narrate from THAT result.",
        "Do not invent a different table outcome. Do not roll for the player.",
        "",
        "WHO WE MEET — Character Table 1 Sphere (roll D8 or pick; often roll TWICE and combine):",
    ]
    for i, row in enumerate(CHARACTER_SPHERES, 1):
        lines.append(f"  {i}. {row}")
    lines.append("WHO WE MEET — Character Table 2 Trait (D12-style pick from list):")
    for i, row in enumerate(CHARACTER_TRAITS, 1):
        lines.append(f"  {i}. {row}")
    lines.extend([
        "Human or Replicant (if known to the Blade Runner): roll D10 — 1 Replicant; 2–9 Human; 10 ambiguous / unusual.",
        "",
        "WHERE WE GO — Location Table Environment + Place (roll each column / pick two words):",
        "Environments:",
    ])
    for i, row in enumerate(LOCATION_ENVIRONMENTS, 1):
        lines.append(f"  {i}. {row}")
    lines.append("Places:")
    for i, row in enumerate(LOCATION_PLACES, 1):
        lines.append(f"  {i}. {row}")
    lines.extend([
        "",
        "WHERE THE STORY PROGRESSES — Scene Categories (D12):",
    ])
    for row in SCENE_CATEGORIES:
        lines.append(f"  {row['n']}. {row['name']} — {row['detail']}")
    lines.append("Countdown Event (D12) when pressure hits / Shift interruption:")
    for row in COUNTDOWN_EVENTS:
        lines.append(f"  {row['n']}. {row['name']} — {row['examples']}")
    lines.append("Scene Check (D8) when unsure how hard a scene is:")
    for row in SCENE_CHECKS:
        lines.append(f"  {row['n']}. {row['name']} — {row['detail']}")
    lines.append("Question Check (D10) for yes/no Game Runner questions:")
    for row in QUESTION_CHECKS:
        lines.append(f"  {row['n']}. {row['name']} — {row['detail']}")
    lines.append("Cipher Method (interpretive prompt):")
    for i, row in enumerate(CIPHER_METHODS, 1):
        lines.append(f"  {i}. {row}")
    lines.append("Cipher Focus:")
    for i, row in enumerate(CIPHER_FOCUSES, 1):
        lines.append(f"  {i}. {row}")
    lines.append("Clue Meaning (D8):")
    for i, row in enumerate(CLUE_MEANINGS, 1):
        lines.append(f"  {i}. {row}")
    lines.append("Clue Evidence Descriptor:")
    for i, row in enumerate(CLUE_DESCRIPTORS, 1):
        lines.append(f"  {i}. {row}")
    lines.append("Clue Evidence Type:")
    for i, row in enumerate(CLUE_TYPES, 1):
        lines.append(f"  {i}. {row}")
    lines.extend([
        "",
        "CASE BRIEFING (Case Generator / Solo Case Briefing) — use when starting or reseeding a case:",
        "Assignment (crime type): " + "; ".join(ASSIGNMENTS),
        "Relevance (why RDU): " + "; ".join(RELEVANCES),
        "Initial Complication: " + "; ".join(INITIAL_COMPLICATIONS),
        "Personal Hook: " + "; ".join(PERSONAL_HOOKS),
        "=== END ORACLE TABLES ===",
    ])
    return "\n".join(lines)


def format_dice_ask_mandate() -> str:
    return """=== CRITICAL — PLAYER ROLLS THE DICE (SOLO MODE / CASE GENERATOR) ===
Gemini is the Esper / Game Runner. The PLAYER rolls the dice. You NEVER roll for them.

ALWAYS, as the case progresses — before revealing who appears, where the trail leads, or how the plot advances — STOP and ask the player to roll. Then WAIT for their reported result. Only after they answer do you narrate using the Solo Mode / Case Generator oracle tables in this prompt.

Required roll prompts (use these categories every Shift / whenever the next beat is uncertain):
1) WHO WE MEET — Ask: "Roll for who you meet (Character Sphere — ideally twice — and Trait; optional D10 Human/Replicant). Tell me the numbers."
2) WHERE WE GO — Ask: "Roll for where you go next (Location Environment + Place). Tell me the numbers."
3) WHERE THE STORY PROGRESSES — Ask: "Roll for how the case advances (Scene Category D12, and/or Countdown Event D12, and/or Scene Check D8 / Question Check D10 / Cipher as needed). Tell me the numbers."

Rules of engagement:
- Do not invent the NPC, destination, or plot twist until the player reports the roll.
- Match their number to the stamped oracle tables. Narrate noir Blade Runner fiction from that result.
- If a Stories dropdown already locked a briefing fact (not None), keep it — still ask for rolls for the NEXT unknown beat.
- If a briefing field was None, ask the player to roll the Case Briefing tables (Assignment, Relevance, Complication, Hook) at the start.
- End every turn after presenting the scene or asking for a roll with: What do you want to do next?
=== END DICE ASK MANDATE ==="""


def public_solo_lists() -> dict[str, Any]:
    return {
        "assignments": list(ASSIGNMENTS),
        "relevances": list(RELEVANCES),
        "initial_complications": list(INITIAL_COMPLICATIONS),
        "personal_hooks": list(PERSONAL_HOOKS),
        "scene_categories": [f"{r['n']}. {r['name']} — {r['detail']}" for r in SCENE_CATEGORIES],
        "scene_checks": [f"{r['n']}. {r['name']} — {r['detail']}" for r in SCENE_CHECKS],
        "question_checks": [f"{r['n']}. {r['name']} — {r['detail']}" for r in QUESTION_CHECKS],
        "cipher_methods": list(CIPHER_METHODS),
        "cipher_focuses": list(CIPHER_FOCUSES),
        "clue_meanings": list(CLUE_MEANINGS),
        "clue_descriptors": list(CLUE_DESCRIPTORS),
        "clue_types": list(CLUE_TYPES),
        "character_spheres": list(CHARACTER_SPHERES),
        "character_traits": list(CHARACTER_TRAITS),
        "location_environments": list(LOCATION_ENVIRONMENTS),
        "location_places": list(LOCATION_PLACES),
        "countdown_events": [f"{r['n']}. {r['name']} — {r['examples']}" for r in COUNTDOWN_EVENTS],
        "downtime_home": list(DOWNTIME_HOME),
        "downtime_street": list(DOWNTIME_STREET),
    }
