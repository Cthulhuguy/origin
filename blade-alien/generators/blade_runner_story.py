"""Blade Runner RPG Case File & Operations Generator.

Implements tables and lore from:
- StoryGen.pdf (Solo Mode: Table 1 Assignment, Table 2 Relevance, Table 3 Initial Complication, Table 4 Personal Hook)
- storygen1.pdf (Blade Runner Origin, Human vs Replicant rookie distinction)
- Story2.pdf (Core Rules: Case Table 1 Theme, Case Table 2 Assignment by Theme, Case Table 3 Main NPCs with Quirk/Names)
- ReplicantStoryGen.pdf (Replicant Rebellion: Operation Table #1 Theme, For the Cause, Inside Job, Moral Quandaries, Political Intrigue)

Supports both LAPD Rep-Detect (Human/N-9 Blade Runner) investigations and Replicant Rebellion Underground operations.
"""

from pathlib import Path
import csv
import random
from typing import Any, Dict, List, Optional

GAME = "Blade Runner"

_DATA_DIR = Path(__file__).resolve().parent / "data"
_REBELLION_PROMPTS_CSV = _DATA_DIR / "blade_runner_rebellion_prompts.csv"
_REBELLION_BRIEFING_CSV = _DATA_DIR / "blade_runner_rebellion_briefing_details.csv"
_CASE_FILE_BRIEFING_CSV = _DATA_DIR / "blade_runner_case_file_briefing_details.csv"

_BRIEFING_COLUMNS = (
    "Solo Origin",
    "Neutral Ground",
    "Operation Assignment",
    "Operation Relevance",
    "Initial Complication",
    "Personal Hook",
    "Where We Go",
    "Who We Meet",
)


def _load_rebellion_operation_prompts() -> List[str]:
    path = _REBELLION_PROMPTS_CSV
    if not path.is_file():
        return []
    out: List[str] = []
    with path.open(encoding="utf-8", newline="") as fh:
        reader = csv.DictReader(fh)
        for row in reader:
            text = (row.get("Dropdown Option") or "").strip()
            if text:
                out.append(text)
    return out


def _unique_preserve(values: List[str]) -> List[str]:
    seen: set[str] = set()
    out: List[str] = []
    for val in values:
        text = (val or "").strip()
        if not text or text in seen:
            continue
        seen.add(text)
        out.append(text)
    return out


def _load_briefing_details_csv(path: Path) -> Dict[str, List[str]]:
    """Unique dropdown options from a briefing-details CSV with standard columns."""
    buckets: Dict[str, List[str]] = {col: [] for col in _BRIEFING_COLUMNS}
    if not path.is_file():
        return {col: [] for col in _BRIEFING_COLUMNS}
    with path.open(encoding="utf-8", newline="") as fh:
        reader = csv.DictReader(fh)
        for row in reader:
            for col in _BRIEFING_COLUMNS:
                buckets[col].append((row.get(col) or "").strip())
    return {col: _unique_preserve(vals) for col, vals in buckets.items()}


REBELLION_OPERATION_PROMPTS: List[str] = _load_rebellion_operation_prompts()
REBELLION_BRIEFING_DETAILS: Dict[str, List[str]] = _load_briefing_details_csv(_REBELLION_BRIEFING_CSV)
REBELLION_SOLO_ORIGINS: List[str] = REBELLION_BRIEFING_DETAILS.get("Solo Origin", [])
REBELLION_NEUTRAL_GROUNDS: List[str] = REBELLION_BRIEFING_DETAILS.get("Neutral Ground", [])
REBELLION_ASSIGNMENTS: List[str] = REBELLION_BRIEFING_DETAILS.get("Operation Assignment", [])
REBELLION_RELEVANCES: List[str] = REBELLION_BRIEFING_DETAILS.get("Operation Relevance", [])
REBELLION_COMPLICATIONS: List[str] = REBELLION_BRIEFING_DETAILS.get("Initial Complication", [])
REBELLION_PERSONAL_HOOKS: List[str] = REBELLION_BRIEFING_DETAILS.get("Personal Hook", [])
REBELLION_WHERE_WE_GO: List[str] = REBELLION_BRIEFING_DETAILS.get("Where We Go", [])
REBELLION_WHO_WE_MEET: List[str] = REBELLION_BRIEFING_DETAILS.get("Who We Meet", [])

_REBELLION_HOOKS_BY_NATURE_JSON = _DATA_DIR / "blade_runner_rebellion_personal_hooks.json"
REBEL_NATURES: List[str] = ["Human", "N-8 Replicant", "N-9 Replicant"]


def _load_rebellion_hooks_by_nature() -> Dict[str, List[str]]:
    path = _REBELLION_HOOKS_BY_NATURE_JSON
    if not path.is_file():
        return {}
    import json

    try:
        raw = json.loads(path.read_text(encoding="utf-8"))
    except Exception:
        return {}
    out: Dict[str, List[str]] = {}
    for key, vals in (raw or {}).items():
        if isinstance(vals, list):
            out[str(key)] = [str(v).strip() for v in vals if str(v).strip()]
    return out


REBELLION_HOOKS_BY_NATURE: Dict[str, List[str]] = _load_rebellion_hooks_by_nature()


def rebellion_hooks_for_nature(nature: str | None) -> List[str]:
    key = (nature or "").strip()
    if key in REBELLION_HOOKS_BY_NATURE and REBELLION_HOOKS_BY_NATURE[key]:
        return REBELLION_HOOKS_BY_NATURE[key]
    # Fallbacks / aliases
    aliases = {
        "Human": "Human",
        "N-8": "N-8 Replicant",
        "N8": "N-8 Replicant",
        "Nexus-8": "N-8 Replicant",
        "Nexus 8": "N-8 Replicant",
        "N-8 Replicant": "N-8 Replicant",
        "N-9": "N-9 Replicant",
        "N9": "N-9 Replicant",
        "Nexus-9": "N-9 Replicant",
        "Nexus 9": "N-9 Replicant",
        "N-9 Replicant": "N-9 Replicant",
        "Replicant": "N-9 Replicant",
    }
    mapped = aliases.get(key)
    if mapped and REBELLION_HOOKS_BY_NATURE.get(mapped):
        return REBELLION_HOOKS_BY_NATURE[mapped]
    return list(REBELLION_PERSONAL_HOOKS)

CASE_FILE_BRIEFING_DETAILS: Dict[str, List[str]] = _load_briefing_details_csv(_CASE_FILE_BRIEFING_CSV)
CASE_FILE_SOLO_ORIGINS: List[str] = CASE_FILE_BRIEFING_DETAILS.get("Solo Origin", [])
CASE_FILE_NEUTRAL_GROUNDS: List[str] = CASE_FILE_BRIEFING_DETAILS.get("Neutral Ground", [])
CASE_FILE_ASSIGNMENTS: List[str] = CASE_FILE_BRIEFING_DETAILS.get("Operation Assignment", [])
CASE_FILE_RELEVANCES: List[str] = CASE_FILE_BRIEFING_DETAILS.get("Operation Relevance", [])
CASE_FILE_COMPLICATIONS: List[str] = CASE_FILE_BRIEFING_DETAILS.get("Initial Complication", [])
CASE_FILE_PERSONAL_HOOKS: List[str] = CASE_FILE_BRIEFING_DETAILS.get("Personal Hook", [])
CASE_FILE_WHERE_WE_GO: List[str] = CASE_FILE_BRIEFING_DETAILS.get("Where We Go", [])
CASE_FILE_WHO_WE_MEET: List[str] = CASE_FILE_BRIEFING_DETAILS.get("Who We Meet", [])

# --- BLADE RUNNER ORIGINS (storygen1.pdf) ---
SOLO_ORIGINS: List[str] = [
    "In the wake of a traumatic incident, your dreams invade your waking life. You’re not sure what’s real anymore.",
    "Your vice has gotten the better of you before. To others, you’re a liability.",
    "Your methods are unorthodox and reckless, but you always get results.",
    "You had a partner, but the case went bad. They lost their life, and you lost a friend.",
    "You reported a crooked cop. Others don’t trust you.",
    "You’ve got a knack for finding trouble, and a reputation for collateral damage.",
    "An ongoing investigation into recent actions makes you the department pariah.",
    "After a traumatic childhood, you struggled all your life to make connections.",
    "You returned from off-world. Earth has changed, and so have you.",
    "A desperate gunfight left civilians bleeding in the street. You took the blame.",
    "Amid a sensational case, you drew too much media attention.",
    "You’re part of the old guard, and your methods seem dated to young Blade Runners."
]

# --- CASE BRIEFING: ASSIGNMENTS (StoryGen.pdf Table 1) ---
CRIME_ASSIGNMENTS: List[str] = [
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
    "Vigilantism"
]

# --- CASE BRIEFING: RELEVANCE (StoryGen.pdf Table 2) ---
RELEVANCES: List[str] = [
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
    "Involves a fellow Blade Runner"
]

# --- CASE BRIEFING: INITIAL COMPLICATION (StoryGen.pdf Table 3) ---
INITIAL_COMPLICATIONS: List[str] = [
    "Requires unusual discretion or secrecy",
    "Heavy-handed corporate oversight",
    "High-profile media scrutiny",
    "Rival investigator or agency is also on the case",
    "Compromised crime scene or evidence",
    "Outside your usual jurisdiction or expertise",
    "Classified or redacted details – above your pay grade",
    "Previous investigator killed or missing",
    "Involves a notorious criminal faction or person",
    "Involves an influential or powerful person",
    "Cold case",
    "Time-sensitive deadline"
]

# --- CASE BRIEFING: PERSONAL HOOK (StoryGen.pdf Table 4) ---
PERSONAL_HOOKS: List[str] = [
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
    "Involves your key relationship"
]

# --- CORE RULES CASE THEMES & ASSIGNMENTS (Story2.pdf) ---
CORE_CASE_THEMES: Dict[str, Dict[str, Any]] = {
    "replicant_crimes": {
        "name": "Replicant Crimes & Punishments",
        "assignments": [
            "A retirement order has been filed for a counterfeit Nexus-8 chef who killed kitchen staff at a five-star restaurant.",
            "A Replicant claims innocence, because their owner ordered them to commit unlawful acts and they were forced to obey.",
            "A Replicant accuses their employer of the unlawful murder of a Replicant co-worker.",
            "A Replicant mysteriously falls to their death at a Sea Wall construction site.",
            "A hostage situation breaks out at the LAX Spaceport when a presumed-dead Nexus-8 is identified.",
            "An N-8 registered in the RDU files as retired is identified as an active leader of a radical Replicant Underground faction.",
            "A memory engineer has secretly implanted memories that manipulated select Replicants to act out of character.",
            "A Replicant is arrested after defending themselves against a physically abusive employer.",
            "Human power plant workers accuse a Replicant of sabotaging the reactor and triggering subsequent mob justice.",
            "A human refuses to believe that their Replicant servant ran away and files a missing persons report."
        ]
    },
    "corporate_intrigues": {
        "name": "Corporate Intrigues & Courtroom Dramas",
        "assignments": [
            "A Replicant is the star witness in a high-profile murder trial.",
            "A top megacorp executive is revealed to be a Replicant, but the executive didn’t know the truth.",
            "A major biotech company steals a competitor’s patent by infiltrating their ranks with a Replicant spy.",
            "A megacorp is accused of illegally producing Replicants to assume the identities of key stakeholders on their board.",
            "An Independent Sentinel journalist requests protection after uncovering a damning conspiracy against Wallace Corp.",
            "A Blade Runner is witness to a retirement in the field that may not have been merited; DA prosecutes for Murder in the First Degree.",
            "The CEO of a tech company is kidnapped by what appears to be Replicant fugitives.",
            "A lethal virus is stolen from a high security lab and let loose in a run-down neighborhood."
        ]
    },
    "underground_threats": {
        "name": "Organized & Underground Threats",
        "assignments": [
            "The UN Bureau of Investigation needs assistance apprehending an arms dealer trafficking illegal Nexus counterfeits.",
            "A DNA Row bioengineer is accused of running an illegal beauty salon that once helped Nexus-8s flee the city.",
            "The RDU must go undercover to suss out a criminal gambling ring hosting underground Replicant death matches.",
            "Replicants are being kidnapped and sold on the black market.",
            "The Counter-Terrorism Bureau uncovers a terrorist plot by Human Supremacists.",
            "A new extremist group is attempting to radicalize Replicants into terrorists."
        ]
    },
    "political_machinations": {
        "name": "Political Machinations & Internal Affairs",
        "assignments": [
            "The Replicant Underground bombs an Empathy Movement protest.",
            "A gossip rag stumbles upon a seemingly real conspiracy to assassinate a pro-Replicant UN delegate.",
            "The UN Colonization Defense Program notifies the RDU that an AWOL N-9 is hiding out in the city.",
            "Governor Phelan requests a security detail at a public speaking event after an anonymous death threat.",
            "LAPD Internal Affairs is investigating another Blade Runner for excessive use of force and abuse of power.",
            "An anti-Replicant populist politician is murdered; all evidence points to the Underground, but clues seem too convenient."
        ]
    },
    "un_joint_investigations": {
        "name": "UN Assignments & Joint Investigations",
        "assignments": [
            "UN Marshals order the RDU to apprehend and transport a major drug trafficker harbored by the Replicant Underground.",
            "LAPD joint-investigation with Robbery when a major casino heist suggests Replicants were involved.",
            "LAPD Homicide joint-investigation requesting special forensic assistance on a priority serial murder case.",
            "The CBI has requested a Doxie present during criminal interrogations of a major investigation.",
            "An earthquake results in Replicant Blade Runners being enlisted as emergency responders.",
            "Internal security at Wallace Corp investigates stolen lab samples and enlists the help of LAPD."
        ]
    },
    "monitored_entities": {
        "name": "Monitored Entities & Technologies",
        "assignments": [
            "A digital companion is accused as an accessory to a series of bank robberies.",
            "A real and priceless snow leopard is running free down Animoid Row after a smuggler’s trade-off goes sour.",
            "A tech company announces a new halo device with dangerous bio-hacking capabilities.",
            "An animoid owl with supposedly implanted memories of a dead Wallace Corp bio-scientist goes missing.",
            "Someone is killing synthetic animals on Animoid Row.",
            "A computer engineer disappears and seemingly turns up as a DiJi ghost."
        ]
    }
}

# --- REPLICANT REBELLION OPERATIONS (ReplicantStoryGen.pdf) ---
REPLICANT_REBELLION_THEMES: Dict[str, Dict[str, Any]] = {
    "for_the_cause": {
        "name": "For the Cause",
        "missions": [
            "Extract the owner of the oldest running beauty salon as he is being transported to jail with a life sentence.",
            "Escort a high-ranking Rebel from their arriving LAX shuttle to Retirement Row, pursued by the RDU the whole way.",
            "A hostage situation breaks out during a Sympathizer fundraiser when an Empathizer attempts to murder the host.",
            "Infiltrate an Empathy Movement rally and incite a riot to create enough controversy to get the leaders arrested.",
            "A gossip rag stumbles upon a seemingly real conspiracy to assassinate a Pro-Replicant UN delegate.",
            "The Assistant DA tasks the Underground to find evidence against a Blade Runner killing Sympathizers via falsified V-K test results.",
            "The crew must somehow escape after Empathizers kidnap them and start torturing them for information.",
            "An earthquake collapses an underground tunnel during an operation smuggling N-9s out of the city."
        ]
    },
    "inside_job": {
        "name": "Inside Job",
        "missions": [
            "One of the Skeleton Crew has been positively identified; the crew must extract or kill them before they are apprehended.",
            "An N-9 surrenders to the Underground, afraid that they’re insane and no longer safe for society. They’re not wrong.",
            "A known Underground extremist becomes the crew’s new handler and orders the characters to kill a leader of the Empathy Movement.",
            "Facilitate the identity swap of an N-9 Blade Runner with an N-9 Rebel surgically augmented to resemble them.",
            "A traumatized N-9 murders their abusive owners. Wallace Corp is covering it up, but the unhinged N-9 is still at large.",
            "The crew is activated under emergency protocols, but their handler is murdered before he is able to relay instructions.",
            "A high-ranking Wallace Corporation executive must be informed that they are in fact a Replicant.",
            "Everyone in the crew has been Redacted and no one in the group knows why. Or at least that’s what they claim."
        ]
    },
    "moral_quandaries": {
        "name": "Moral Quandaries",
        "missions": [
            "A Koreatown family restaurant pleads for help when an N-9 Blade Runner flags their favorite N-8 employee.",
            "An N-9 nanny wants to flee off-world with her young human ward after saving her from an abusive father.",
            "A dying Sympathizer too far down the transplant waitlist enlists help to steal a synthetic heart from a biotech company.",
            "A bioengineer is on the run after illegally making an underaged N-9 with the likeness and memories of her deceased son.",
            "A DNA Row bioengineer has disappeared with a deadly virus that somehow only kills Nexus.",
            "A kidnapping ring is augmenting N-9s against their will and selling them to the highest bidder.",
            "A new religious suicide cult is converting N-9s by the thousands.",
            "A master thief engages the Underground for help with a high-stakes robbery that only a Replicant could pull off."
        ]
    },
    "political_intrigue": {
        "name": "Political Intrigue",
        "missions": [
            "An N-9 seeks legal representation and protection after reporting their owner as an accomplice to a murder the N-9 was ordered to commit. Pleading innocent because forced to obey.",
            "A UN senator asks to be tested if they’re a Replicant, because he suspects that he’s an N-9 with implanted memories.",
            "An N-9 star witness in a high-profile racketeering case is in danger, because the cops protecting him are on the take.",
            "A top member in the Underground is suspected of being an undercover Blade Runner.",
            "The crew must find, infiltrate, and destroy an extremist group inside the Underground radicalizing N-9s into terrorists.",
            "Rebels combine forces with the RDU to stop a radical Sympathizer planning to assassinate Niander Wallace.",
            "Blade Runners and Rebels call a truce when a serial killer goes into hiding in the Underground tunnels with a hostage.",
            "An Independent Sentinel journalist requests protection after uncovering a damning conspiracy against Wallace Corp."
        ]
    }
}

# --- MAIN NPC ROSTER GENERATOR (Story2.pdf Table 3) ---
NPC_TYPES: List[Dict[str, Any]] = [
    {
        "type": "Corporate",
        "occupations": ["Corporate Agent", "Lab Worker", "Administrator", "Manager", "Security Officer", "Liaison Officer"],
        "quirks": ["Secret allegiance", "Serial liar", "Constant flirt", "Overuses perfume", "Twitching eye", "Sarcastic"],
        "first_names": ["Alexia", "Rami", "Clara", "Maximilian", "Priya", "Sandor"],
        "last_names": ["Reisch", "Shalhoub", "Stratton", "Voldokov", "Singh", "Pentecost"]
    },
    {
        "type": "Security",
        "occupations": ["Cop", "Security Guard", "Bouncer", "Mercenary", "Soldier", "Bodyguard"],
        "quirks": ["Overly sentimental", "High-strung", "Always chewing on something", "Constant comedian", "Drug user", "Aloof"],
        "first_names": ["Prei", "Magda", "Wade", "Kilo", "Alexander", "Luna"],
        "last_names": ["Haden", "Leyoun", "Kawasaki", "Bharat", "Marsten", "Farahani"]
    },
    {
        "type": "Entertainment",
        "occupations": ["Actor", "Singer", "Poet", "Dancer", "Celeb", "Designer"],
        "quirks": ["Fast talker", "Oily skin", "Instantly likable", "Moves constantly", "Patronizing", "Glamorous"],
        "first_names": ["Ariana", "Joshua", "Dot", "Gabor", "Ava", "Seo-joon"],
        "last_names": ["Polokov", "Izzo", "McMillan", "Nanjiani", "Rodriguez", "Jeong"]
    },
    {
        "type": "Street",
        "occupations": ["Food Worker", "Maintenance Worker", "Scavenger", "Street Rat", "Cultist", "Store Owner"],
        "quirks": ["Smelly", "Grubby clothes", "Fidgety", "Full of attitude", "Whispers", "Eccentric"],
        "first_names": ["Vladislav", "Rhea", "Harley", "Dara", "Radhi", "Cass"],
        "last_names": ["Lang", "Mandell", "Beck", "Yang", "Molo", "Ibrahim"]
    },
    {
        "type": "Crime",
        "occupations": ["Gang Member", "Hitman", "Hustler", "Burglar", "Drug Dealer", "Syndicate Member"],
        "quirks": ["Ruthless", "Limps", "Extravagant haircut", "Plain", "Suspicious", "Tattooed"],
        "first_names": ["Aurora", "Niko", "Rue", "Luca", "Jean", "Haru"],
        "last_names": ["Zhao", "Mercer", "Hoskins", "De Vries", "Wozniak", "Giordano"]
    },
    {
        "type": "Science",
        "occupations": ["Student", "Scholar", "Researcher", "Scientist", "Analyst", "Biochemist"],
        "quirks": ["Tired", "Touchy", "Intense", "Bald", "Booming voice", "Wiry"],
        "first_names": ["Saidah", "Constance", "Reinhard", "Ivana", "Bwana", "Eve"],
        "last_names": ["Linton", "Sawadogo", "Meier", "Leck", "Siddiqi", "Ricci"]
    },
    {
        "type": "Tech",
        "occupations": ["Technician", "Bioengineer", "Mechanic", "Engineer", "Programmer", "Data Runner"],
        "quirks": ["Corpulent", "Mumbling", "Impatient", "Bejeweled", "Dry wit", "Arrogant"],
        "first_names": ["Bill", "Kat", "Amar", "Alejandro", "Eitan", "Mei"],
        "last_names": ["Banks", "Atwood", "Mirai", "Morales", "Chakrabarti", "Teng"]
    },
    {
        "type": "Other",
        "occupations": ["Clerk", "Journalist", "TV Host", "Cityspeaker", "Kid", "Politician"],
        "quirks": ["Overly eager", "Brusque", "Elegant", "Old", "Fashionable", "Argumentative"],
        "first_names": ["Feng", "Shira", "Sanjay", "Dmitry", "Libby", "Nombeko"],
        "last_names": ["Wyman", "da Silva", "Kamarr", "Kebede", "Esposito", "Koslovski"]
    }
]

LOCATIONS_OF_LA: List[str] = [
    "Sector 4 — Chinatown neon tenements and noodle stalls in pouring acid rain",
    "Sector 7 — Animoid Row, synthetic peacock cages, black-market gene merchants",
    "Sector 9 — DNA Row, towering Wallace Corp biomedical fabrication labs",
    "Sector 1 — LAPD Headquarters, 88-story ziggurat, smog-shrouded hover-docks",
    "Sector 12 — The Sea Wall, industrial concrete breakers, churning dark Pacific tides",
    "The Bradbury Building — crumbling ironwork atrium, shadow-draped abandoned lofts",
    "The Night Market — subterranean bazaar beneath the monorail arches",
    "Burbank Waste Zone — sprawling trash piles, scavengers, illegal off-world salvage",
]

# Replicant Rebellion — Home Turfs & Hot Zones (Fallen Angels).
REBEL_LOCATIONS: List[dict[str, str]] = [
    # Sector 1 — Entertainment District
    {"name": "Early Q's", "sector": "Sector 1: Entertainment District", "status": "Home Turf", "note": "Rebellion safeground in VIP speakeasy"},
    {"name": "Bright Eyes Beauty Salon", "sector": "Sector 1: Entertainment District", "status": "Home Turf", "note": "Rebellion safeground and med center"},
    {"name": "Kumite", "sector": "Sector 1: Entertainment District", "status": "Hot Zone", "note": "Illegal Nexus fighting and gambling ring"},
    {"name": "Paradise Evolution", "sector": "Sector 1: Entertainment District", "status": "Home Turf", "note": "Tunnel entry via sex club front"},
    {"name": "Dorgon Magazine", "sector": "Sector 1: Entertainment District", "status": "Neutral Zone", "note": "Rebel-friendly publication"},
    # Sector 2 — Arts District
    {"name": "Hysteria Hall", "sector": "Sector 2: Arts District", "status": "Home Turf", "note": "Rebellion safeground"},
    {"name": "Hysteria Hall | Arcade", "sector": "Sector 2: Arts District", "status": "Home Turf", "note": "Tunnel entry in arcade escape maze"},
    {"name": "University of Los Angeles | Tunkel Building", "sector": "Sector 2: Arts District", "status": "Home Turf", "note": "Rebellion R&D lab and safeground"},
    {"name": "University of Los Angeles Medical Center", "sector": "Sector 2: Arts District", "status": "Hot Zone", "note": "Security everywhere"},
    {"name": "Crazy Legs Larry Used Auto", "sector": "Sector 2: Arts District", "status": "Home Turf", "note": "Rebel-friendly transportation depot"},
    # Sector 4 — Industrial District
    {"name": "Chinatown | Shanghai Export & Import", "sector": "Sector 4: Industrial District", "status": "Home Turf", "note": "Tunnel entry in dummy front"},
    {"name": "Hawker's Circle | The Dragonfly", "sector": "Sector 4: Industrial District", "status": "Home Turf", "note": "Rebellion alliance"},
    {"name": "Hawker's Circle | Karma", "sector": "Sector 4: Industrial District", "status": "Neutral", "note": "Corgi's sushi joint"},
    {"name": "Koreatown | Tteokbokki", "sector": "Sector 4: Industrial District", "status": "Home Turf", "note": "Tunnel entry in dummy front"},
    {"name": "Wallace Corporation", "sector": "Sector 4: Industrial District", "status": "Hot Zone", "note": "Private security everywhere"},
    # Sector 5 — Central District
    {"name": "LAPD Headquarters", "sector": "Sector 5: Central District", "status": "Hot Zone", "note": "All the badges"},
    {"name": "Little Tokyo Shopping District (Shinjuku)", "sector": "Sector 5: Central District", "status": "Home Turf", "note": "Tunnel entry in Oishii maid cafe"},
    {"name": "Naplopo", "sector": "Sector 5: Central District", "status": "Neutral Ground", "note": "Backroom anonymous uplink terminal"},
    {"name": "Bibi's Bar", "sector": "Sector 5: Central District", "status": "Home Turf", "note": "Rebellion safeground"},
    {"name": "Independent Sentinel | Room 40122", "sector": "Sector 5: Central District", "status": "Neutral Ground", "note": "Han Ji Kwon's office"},
    # Sector 9 — Commercial District
    {"name": "Retirement Row", "sector": "Sector 9: Commercial District", "status": "Home Turf", "note": "Stronghold located under the LA Viaduct ruins"},
    {"name": "Grand Central Market", "sector": "Sector 9: Commercial District", "status": "Neutral Zone", "note": "Tunnel entry in Walter & Knecht Antique Books"},
    {"name": "LA Public Library", "sector": "Sector 9: Commercial District", "status": "Neutral Zone", "note": "Tunnel entry in conference room 311"},
    {"name": "Fashion District (Street Level)", "sector": "Sector 9: Commercial District", "status": "Home Turf", "note": "Streets are overrun with gangs"},
    {"name": "801 S Grand Ave", "sector": "Sector 9: Commercial District", "status": "Home Turf", "note": "Vinita Bhaduri's penthouse suite"},
    # Sector 12 — LAX Spaceport
    {"name": "Hotel Madison", "sector": "Sector 12: LAX Spaceport", "status": "Home Turf", "note": "Manager reserves rooms off the books"},
    {"name": "Container crane 141", "sector": "Sector 12: LAX Spaceport", "status": "Home Turf", "note": "Secret access to Underground tunnels"},
    {"name": "LAX", "sector": "Sector 12: LAX Spaceport", "status": "Hot Zone", "note": "LAPD and RDU swarming the grounds"},
    {"name": "Sea Wall docks", "sector": "Sector 12: LAX Spaceport", "status": "Hot Zone", "note": "Typical smuggling rendezvous under RDU watch"},
    {"name": "Warehouse District", "sector": "Sector 12: LAX Spaceport", "status": "Neutral Ground", "note": "Warehouses and container farms have security"},
]


def format_rebel_location(row: dict[str, str]) -> str:
    return f"{row['sector']} — {row['name']} [{row['status']}] — {row['note']}"


REBEL_LOCATION_LABELS: List[str] = [format_rebel_location(r) for r in REBEL_LOCATIONS]
REBEL_HOME_TURFS: List[str] = [
    format_rebel_location(r) for r in REBEL_LOCATIONS if "Home Turf" in r["status"]
]
REBEL_HOT_ZONES: List[str] = [
    format_rebel_location(r) for r in REBEL_LOCATIONS if "Hot Zone" in r["status"]
]
REBEL_NEUTRAL_ZONES: List[str] = [
    format_rebel_location(r)
    for r in REBEL_LOCATIONS
    if r["status"] in ("Neutral Zone", "Neutral Ground", "Neutral")
]
REBEL_STARTING_LOCATIONS: List[str] = list(REBEL_HOME_TURFS)

# Rebellion Assets (Operations — asset contacts & leverage table).
REBEL_ASSETS: List[str] = [
    "Szal — Street rat on Retirement Row; eyes and ears across the city; loyal Rebel since his teens (or so it seems)",
    "Inspector Crowley — Grizzled LAPD homicide detective at LAPD Headquarters; can tip the timing of a transfer or convoy",
    "Amara Jhaveri — Assistant DA at the LA Courthouse; never knowingly assists Rebels, but her office holds transfer schedules",
    "Gimmick — Happy Jack's Casino regular; can be recruited as NPC crew for planning a daring extraction",
    "Sander Pim — Arms dealer at Hysteria Hall Megaplex; weapons and vehicles for the right price or a sympathetic plea",
]

REBEL_LEVERAGING_ASSETS: List[str] = [
    "None (0 successes) — Szal only",
    "1 success — Szal and Inspector Crowley",
    "2 successes — Szal, Inspector Crowley, and Amara Jhaveri",
    "3 successes — Szal, Inspector Crowley, Amara Jhaveri, and Gimmick",
    "4+ successes — Szal, Inspector Crowley, Amara Jhaveri, Gimmick, and Sander Pim",
]

REBEL_KEY_FIGURES: List[str] = [
    "Freysa Sadeghpour — Nexus-8 Underground leader; captured by Blade Runner Brook Marlowe; transfer to LAX for off-world extraction",
    "Brook Marlowe — Battle-scarred LAPD Blade Runner; radical, violent, overseeing Freysa's transport; PK-D M1887 and Spinner Cycle",
    "Plume — N-9 Doxie from Bibi's Bar; grief-driven traitor who tipped Freysa's arrest; will attack to stop a rescue",
    "Szal (RDU Embed) — Useful asset who is secretly Vice detail; identify the rescue crew and intervene without blowing cover",
]

REBEL_OPERATION_SITES: List[str] = [
    "LAPD Headquarters — Hot Zone; Freysa held in lockup; Inspector Crowley can be found here among dozens of cops and Blade Runners",
    "Bibi's Bar — Former Home Turf in Sector 5; RDU raid site; tunnels to Shopping District; staff know the siege; Plume can be met here",
    "LA Courthouse — DA's office; heavily guarded; Freysa transferred from here to LAX in an armored vehicle with six LAPD guards",
    "Extraction Point — Ambush along the Courthouse→LAX route; highway on-ramp near an overpass by the Warehouse District",
]


def _opt(options: list[str], val: str | None, *, allow_none: bool = True) -> str | None:
    """None omits; Random resolves; empty defaults to None when allow_none."""
    keys = list(options)
    raw = (val or "").strip()
    if raw in ("__NONE__", "None", "none"):
        return None
    if allow_none and not raw:
        return None
    if raw and raw not in ("", "__RANDOM__"):
        if raw in keys:
            return raw
        for row in keys:
            if row.lower() == raw.lower():
                return row
        return raw
    if not keys:
        return None
    if allow_none and (not raw or raw == ""):
        return None
    return random.choice(keys)


def public_lists() -> Dict[str, Any]:
    from generators.blade_runner_solo_tables import public_solo_lists

    out: Dict[str, Any] = {
        "solo_origins": CASE_FILE_SOLO_ORIGINS or SOLO_ORIGINS,
        "crime_assignments": CASE_FILE_ASSIGNMENTS or CRIME_ASSIGNMENTS,
        "relevances": CASE_FILE_RELEVANCES or RELEVANCES,
        "initial_complications": CASE_FILE_COMPLICATIONS or INITIAL_COMPLICATIONS,
        "personal_hooks": CASE_FILE_PERSONAL_HOOKS or PERSONAL_HOOKS,
        "case_file_solo_origins": list(CASE_FILE_SOLO_ORIGINS),
        "case_file_neutral_grounds": list(CASE_FILE_NEUTRAL_GROUNDS),
        "case_file_assignments": list(CASE_FILE_ASSIGNMENTS),
        "case_file_relevances": list(CASE_FILE_RELEVANCES),
        "case_file_complications": list(CASE_FILE_COMPLICATIONS),
        "case_file_personal_hooks": list(CASE_FILE_PERSONAL_HOOKS),
        "case_file_where_we_go": list(CASE_FILE_WHERE_WE_GO),
        "case_file_who_we_meet": list(CASE_FILE_WHO_WE_MEET),
        "core_themes": [
            {"id": k, "name": v["name"], "assignments": v["assignments"]}
            for k, v in CORE_CASE_THEMES.items()
        ],
        "replicant_themes": [
            {"id": k, "name": v["name"], "missions": v["missions"]}
            for k, v in REPLICANT_REBELLION_THEMES.items()
        ],
        "rebellion_operation_prompts": list(REBELLION_OPERATION_PROMPTS),
        "rebellion_solo_origins": list(REBELLION_SOLO_ORIGINS),
        "rebellion_neutral_grounds": list(REBELLION_NEUTRAL_GROUNDS),
        "rebellion_assignments": list(REBELLION_ASSIGNMENTS),
        "rebellion_relevances": list(REBELLION_RELEVANCES),
        "rebellion_complications": list(REBELLION_COMPLICATIONS),
        "rebellion_personal_hooks": list(REBELLION_PERSONAL_HOOKS),
        "rebellion_hooks_by_nature": {
            k: list(v) for k, v in REBELLION_HOOKS_BY_NATURE.items()
        },
        "rebel_natures": list(REBEL_NATURES),
        "rebellion_where_we_go": list(REBELLION_WHERE_WE_GO),
        "rebellion_who_we_meet": list(REBELLION_WHO_WE_MEET),
        "locations": LOCATIONS_OF_LA,
        "rebel_locations": REBEL_LOCATION_LABELS,
        "rebel_home_turfs": REBEL_HOME_TURFS,
        "rebel_hot_zones": REBEL_HOT_ZONES,
        "rebel_neutral_zones": REBELLION_NEUTRAL_GROUNDS or REBEL_NEUTRAL_ZONES,
        "rebel_starting_locations": REBEL_STARTING_LOCATIONS,
        "rebel_assets": REBEL_ASSETS,
        "rebel_leveraging_assets": REBEL_LEVERAGING_ASSETS,
        "rebel_key_figures": REBEL_KEY_FIGURES,
        "rebel_operation_sites": REBEL_OPERATION_SITES,
    }
    try:
        from generators.blade_runner import (
            REL_WHO as BR_REL_WHO,
            REL_LIKE as BR_REL_LIKE,
            REL_NOW as BR_REL_NOW,
            REL_NAMES as BR_REL_NAMES,
        )
        from generators.blade_runner_rebels import (
            REL_WHO as BR_REBEL_REL_WHO,
            REL_LIKE as BR_REBEL_REL_LIKE,
            REL_NOW as BR_REBEL_REL_NOW,
            REL_NAMES as BR_REBEL_REL_NAMES,
            REL_KNOWS as BR_REBEL_REL_KNOWS,
        )

        out["rel_who"] = list(BR_REL_WHO)
        out["rel_like"] = list(BR_REL_LIKE)
        out["rel_now"] = list(BR_REL_NOW)
        out["rel_names"] = list(BR_REL_NAMES)
        out["rebel_rel_who"] = list(BR_REBEL_REL_WHO)
        out["rebel_rel_like"] = list(BR_REBEL_REL_LIKE)
        out["rebel_rel_now"] = list(BR_REBEL_REL_NOW)
        out["rebel_rel_names"] = list(BR_REBEL_REL_NAMES)
        out["rebel_rel_knows"] = list(BR_REBEL_REL_KNOWS)
    except Exception:
        out.setdefault("rel_who", [])
        out.setdefault("rel_like", [])
        out.setdefault("rel_now", [])
        out.setdefault("rel_names", [])
        out.setdefault("rebel_rel_who", [])
        out.setdefault("rebel_rel_like", [])
        out.setdefault("rebel_rel_now", [])
        out.setdefault("rebel_rel_names", [])
        out.setdefault("rebel_rel_knows", ["No", "Yes"])
    out.update(public_solo_lists())
    return out


def generate_blade_runner_story(
    play_mode: Optional[str] = "rep_detect",  # "rep_detect" or "replicant_rebellion"
    origin_val: Optional[str] = None,
    core_theme_val: Optional[str] = None,
    core_assign_val: Optional[str] = None,
    crime_assign_val: Optional[str] = None,
    relevance_val: Optional[str] = None,
    complication_val: Optional[str] = None,
    hook_val: Optional[str] = None,
    location_val: Optional[str] = None,
    starting_location_val: Optional[str] = None,
    home_turf_val: Optional[str] = None,
    hot_zone_val: Optional[str] = None,
    neutral_zone_val: Optional[str] = None,
    rebel_asset_val: Optional[str] = None,
    leveraging_assets_val: Optional[str] = None,
    key_figure_val: Optional[str] = None,
    operation_site_val: Optional[str] = None,
    # Replicant Rebellion specific
    rep_theme_val: Optional[str] = None,
    rep_mission_val: Optional[str] = None,
    rep_prompt_val: Optional[str] = None,
    rebel_nature_val: Optional[str] = None,
    where_we_go_val: Optional[str] = None,
    who_we_meet_val: Optional[str] = None,
    # Optional Solo Mode seeds (None = ask player to roll in play)
    scene_category_val: Optional[str] = None,
    countdown_event_val: Optional[str] = None,
    location_environment_val: Optional[str] = None,
    location_place_val: Optional[str] = None,
    character_sphere_val: Optional[str] = None,
    character_trait_val: Optional[str] = None,
    # Custom scenario box
    custom_scenario: Optional[str] = None,
    # Love Interest / Key Relationship overrides
    rel_who: Optional[str] = None,
    rel_like: Optional[str] = None,
    rel_now: Optional[str] = None,
    rel_name: Optional[str] = None,
    rel_knows: Optional[str] = None,
    # Character link
    character_id: Optional[str] = None,
    conn: Any = None,
    table_id: Any = None,
) -> Dict[str, Any]:
    """Case Generator + Solo Mode. None omits; Random resolves; dice-ask mandate always stamped."""
    from generators.blade_runner_solo_tables import (
        CHARACTER_SPHERES,
        CHARACTER_TRAITS,
        COUNTDOWN_EVENTS,
        LOCATION_ENVIRONMENTS,
        LOCATION_PLACES,
        SCENE_CATEGORIES,
        format_dice_ask_mandate,
        format_oracle_reference,
    )

    is_replicant_mode = (play_mode == "replicant_rebellion")
    rolls: Dict[str, Any] = {
        "play_mode": {
            "n": play_mode or "rep_detect",
            "text": "Replicant Rebellion" if is_replicant_mode else "LAPD Rep-Detect",
        }
    }

    def _rel_active(val: Optional[str]) -> bool:
        return (val or "").strip() not in ("", "__NONE__", "None", "none")

    def _rel_arg(val: Optional[str]) -> Optional[str]:
        raw = (val or "").strip()
        if raw in ("", "__NONE__", "None", "none"):
            return None
        return raw

    love_interest_summary: Optional[str] = None
    wants_rel = any(
        _rel_active(v) for v in (rel_who, rel_like, rel_now, rel_name, rel_knows)
    )
    if wants_rel:
        if is_replicant_mode:
            from generators.blade_runner_rebels import build_rebel_relationship

            rel = build_rebel_relationship(
                who_val=_rel_arg(rel_who),
                like_val=_rel_arg(rel_like),
                now_val=_rel_arg(rel_now),
                name_val=_rel_arg(rel_name),
                knows_val=_rel_arg(rel_knows),
            )
        else:
            from generators.blade_runner import build_key_relationship

            rel = build_key_relationship(
                who_val=_rel_arg(rel_who),
                like_val=_rel_arg(rel_like),
                now_val=_rel_arg(rel_now),
                name_val=_rel_arg(rel_name),
            )
        love_interest_summary = rel["summary"]
        rolls["love_interest"] = {
            "n": rel.get("name", ""),
            "text": love_interest_summary,
            "who": rel.get("who"),
            "like": rel.get("like"),
            "now": rel.get("now"),
            "knows": rel.get("knows"),
        }

    if is_replicant_mode and REBELLION_SOLO_ORIGINS:
        origin_pool = REBELLION_SOLO_ORIGINS
    elif CASE_FILE_SOLO_ORIGINS:
        origin_pool = CASE_FILE_SOLO_ORIGINS
    else:
        origin_pool = SOLO_ORIGINS
    origin = _opt(origin_pool, origin_val, allow_none=True)
    location_pool = REBEL_LOCATION_LABELS if is_replicant_mode else LOCATIONS_OF_LA
    location = _opt(location_pool, location_val, allow_none=True)
    starting_location = None
    home_turf = None
    hot_zone = None
    neutral_zone = None
    rebel_asset = None
    leveraging_assets = None
    key_figure = None
    operation_site = None
    where_we_go = None
    who_we_meet = None
    neutral_pool = REBELLION_NEUTRAL_GROUNDS or REBEL_NEUTRAL_ZONES
    if is_replicant_mode:
        starting_location = _opt(REBEL_STARTING_LOCATIONS, starting_location_val, allow_none=True)
        home_turf = _opt(REBEL_HOME_TURFS, home_turf_val, allow_none=True)
        hot_zone = _opt(REBEL_HOT_ZONES, hot_zone_val, allow_none=True)
        neutral_zone = _opt(neutral_pool, neutral_zone_val, allow_none=True)
        rebel_asset = _opt(REBEL_ASSETS, rebel_asset_val, allow_none=True)
        leveraging_assets = _opt(REBEL_LEVERAGING_ASSETS, leveraging_assets_val, allow_none=True)
        key_figure = _opt(REBEL_KEY_FIGURES, key_figure_val, allow_none=True)
        operation_site = _opt(REBEL_OPERATION_SITES, operation_site_val, allow_none=True)
        where_we_go = _opt(REBELLION_WHERE_WE_GO, where_we_go_val, allow_none=True)
        who_we_meet = _opt(REBELLION_WHO_WE_MEET, who_we_meet_val, allow_none=True)
        # Prefer a specific status pick as the operational arena when the generic location is empty.
        if not location:
            location = home_turf or hot_zone or neutral_zone or operation_site or where_we_go
    else:
        neutral_zone = _opt(CASE_FILE_NEUTRAL_GROUNDS, neutral_zone_val, allow_none=True)
        where_we_go = _opt(CASE_FILE_WHERE_WE_GO, where_we_go_val, allow_none=True)
        who_we_meet = _opt(CASE_FILE_WHO_WE_MEET, who_we_meet_val, allow_none=True)
        if not location:
            location = where_we_go or neutral_zone

    locked_lines: list[str] = []
    if origin:
        rolls["origin"] = {"n": origin, "text": origin}
        locked_lines.append(f"Solo Origin: {origin}")
    else:
        if is_replicant_mode:
            locked_lines.append(
                "Solo Origin: (None — ask the player to roll / pick a Rebellion Solo Origin before leaving the safeground.)"
            )
        else:
            locked_lines.append(
                "Solo Origin: (None — ask the player to roll / pick a Case File Solo Origin at briefing.)"
            )

    if love_interest_summary:
        locked_lines.append(f"Love Interest / Key Relationship: {love_interest_summary}")
    else:
        locked_lines.append(
            "Love Interest / Key Relationship: (None — use assigned character sheet, or ask the player to roll Key Relationship tables.)"
        )

    if is_replicant_mode:
        for key, label, val, none_msg in (
            (
                "home_turf",
                "Home Turf",
                home_turf,
                "Home Turf: (None — ask the player to pick a Home Turf from Home Turfs & Hot Zones.)",
            ),
            (
                "hot_zone",
                "Hot Zone",
                hot_zone,
                "Hot Zone: (None — ask the player to pick a Hot Zone from Home Turfs & Hot Zones.)",
            ),
            (
                "neutral_zone",
                "Neutral Ground",
                neutral_zone,
                "Neutral Ground: (None — ask the player to pick a Neutral Zone / Ground from Rebellion Briefing Details / Home Turfs & Hot Zones.)",
            ),
            (
                "starting_location",
                "Starting Location (Home Turf)",
                starting_location,
                "Starting Location (Home Turf): (None — ask the player to choose a Home Turf safeground as the crew's opening staging point.)",
            ),
            (
                "where_we_go",
                "Where We Go (first move)",
                where_we_go,
                "Where We Go: (None — ask the player to roll / pick Where We Go from Rebellion Briefing Details before the first street scene.)",
            ),
            (
                "who_we_meet",
                "Who We Meet (first move)",
                who_we_meet,
                "Who We Meet: (None — ask the player to roll / pick Who We Meet from Rebellion Briefing Details before inventing the first contact.)",
            ),
            (
                "rebel_asset",
                "Rebellion Asset",
                rebel_asset,
                "Rebellion Asset: (None — ask the player to make a CONNECTIONS roll and consult Rebellion Assets / Leveraging Assets.)",
            ),
            (
                "leveraging_assets",
                "Leveraging Assets (Connections successes)",
                leveraging_assets,
                "Leveraging Assets: (None — ask the player to roll CONNECTIONS and unlock assets by successes.)",
            ),
            (
                "key_figure",
                "Key Figure",
                key_figure,
                "Key Figure: (None — ask the player which Rebellion Assets / opposition figure is in play.)",
            ),
            (
                "operation_site",
                "Operation City Location",
                operation_site,
                "Operation City Location: (None — ask the player which site from Rebellion Assets city locations is in focus.)",
            ),
        ):
            if val:
                rolls[key] = {"n": val, "text": val}
                locked_lines.append(f"{label}: {val}")
            else:
                locked_lines.append(none_msg)
        if location:
            rolls["location"] = {"n": location, "text": location}
            locked_lines.append(f"Operational Arena: {location}")
    else:
        for key, label, val, none_msg in (
            (
                "neutral_zone",
                "Neutral Ground",
                neutral_zone,
                "Neutral Ground: (None — ask the player to pick a Neutral Ground from Case File Briefing Details.)",
            ),
            (
                "where_we_go",
                "Where We Go (first move)",
                where_we_go,
                "Where We Go: (None — ask the player to roll / pick Where We Go from Case File Briefing Details before the opening scene.)",
            ),
            (
                "who_we_meet",
                "Who We Meet (first move)",
                who_we_meet,
                "Who We Meet: (None — ask the player to roll / pick Who We Meet from Case File Briefing Details before inventing the first contact.)",
            ),
        ):
            if val:
                rolls[key] = {"n": val, "text": val}
                locked_lines.append(f"{label}: {val}")
            else:
                locked_lines.append(none_msg)
        if location:
            rolls["location"] = {"n": location, "text": location}
            locked_lines.append(f"Staging Sector / Location: {location}")
        else:
            locked_lines.append(
                "Staging Sector / Location: (None — ask the player to roll Location Environment + Place before the opening scene.)"
            )

    # Optional Solo Mode seeds
    scene_cat = _opt(
        [f"{r['n']}. {r['name']} — {r['detail']}" for r in SCENE_CATEGORIES],
        scene_category_val,
        allow_none=True,
    )
    countdown = _opt(
        [f"{r['n']}. {r['name']} — {r['examples']}" for r in COUNTDOWN_EVENTS],
        countdown_event_val,
        allow_none=True,
    )
    loc_env = _opt(LOCATION_ENVIRONMENTS, location_environment_val, allow_none=True)
    loc_place = _opt(LOCATION_PLACES, location_place_val, allow_none=True)
    sphere = _opt(CHARACTER_SPHERES, character_sphere_val, allow_none=True)
    trait = _opt(CHARACTER_TRAITS, character_trait_val, allow_none=True)
    for key, val in (
        ("scene_category", scene_cat),
        ("countdown_event", countdown),
        ("location_environment", loc_env),
        ("location_place", loc_place),
        ("character_sphere", sphere),
        ("character_trait", trait),
    ):
        if val:
            rolls[key] = {"n": val, "text": val}
            locked_lines.append(f"{key.replace('_', ' ').title()}: {val}")

    if is_replicant_mode:
        # Primary: full operation prompts from Blade_Runner_Rebellion_Prompts.csv
        prompt_text = _opt(REBELLION_OPERATION_PROMPTS, rep_prompt_val, allow_none=True)

        theme_ids = list(REPLICANT_REBELLION_THEMES.keys())
        if (rep_theme_val or "").strip() in ("__NONE__", "None", "none", ""):
            rep_theme_key = None
        elif (rep_theme_val or "").strip() == "__RANDOM__":
            rep_theme_key = random.choice(theme_ids)
        elif (rep_theme_val or "").strip() in REPLICANT_REBELLION_THEMES:
            rep_theme_key = (rep_theme_val or "").strip()
        else:
            rep_theme_key = None

        mission_text = None
        rep_theme_name = None
        if rep_theme_key:
            rep_theme_obj = REPLICANT_REBELLION_THEMES[rep_theme_key]
            rep_theme_name = rep_theme_obj["name"]
            rolls["rep_theme"] = {"n": rep_theme_key, "text": rep_theme_name}
            mission_raw = (rep_mission_val or "").strip()
            if mission_raw in ("__NONE__", "None", "none", ""):
                mission_text = None
            elif mission_raw == "__RANDOM__":
                mission_text = random.choice(rep_theme_obj["missions"])
            else:
                mission_text = mission_raw or None
            if mission_text:
                rolls["rep_mission"] = {"n": mission_text, "text": mission_text}

        # Off-grid Operation Briefing Details (Rebellion CSV — not LAPD Case File tables).
        rebel_nature = _opt(REBEL_NATURES, rebel_nature_val, allow_none=True)
        if rebel_nature:
            rolls["rebel_nature"] = {"n": rebel_nature, "text": rebel_nature}
        crime_assign = _opt(REBELLION_ASSIGNMENTS or CRIME_ASSIGNMENTS, crime_assign_val, allow_none=True)
        relevance = _opt(REBELLION_RELEVANCES or RELEVANCES, relevance_val, allow_none=True)
        complication = _opt(REBELLION_COMPLICATIONS or INITIAL_COMPLICATIONS, complication_val, allow_none=True)
        hook_pool = rebellion_hooks_for_nature(rebel_nature) or REBELLION_PERSONAL_HOOKS or PERSONAL_HOOKS
        hook = _opt(hook_pool, hook_val, allow_none=True)
        for key, val in (
            ("crime_assign", crime_assign),
            ("relevance", relevance),
            ("complication", complication),
            ("hook", hook),
        ):
            if val:
                rolls[key] = {"n": val, "text": val}

        nature_label = rebel_nature or "Human / N-8 / N-9"
        op_param_bits = [
            (
                f"Player Nature: {rebel_nature}"
                if rebel_nature
                else "Player Nature: (None — ask the player if they are Human, N-8 Replicant, or N-9 Replicant before locking Personal Hook.)"
            ),
            (
                f"Operation Assignment: {crime_assign}"
                if crime_assign
                else "Operation Assignment: (None — ask the player to roll / pick Assignment from Rebellion Briefing Details; may roll twice and combine.)"
            ),
            (
                f"Operation Relevance: {relevance}"
                if relevance
                else "Operation Relevance: (None — ask the player to roll / pick Relevance from Rebellion Briefing Details.)"
            ),
            (
                f"Initial Complication: {complication}"
                if complication
                else "Initial Complication: (None — ask the player to roll / pick Initial Complication from Rebellion Briefing Details.)"
            ),
            (
                f"Personal Hook ({nature_label}): {hook}"
                if hook
                else f"Personal Hook ({nature_label}): (None — ask the player to roll / pick a nature-specific Personal Hook for {nature_label}.)"
            ),
        ]

        if prompt_text:
            rolls["rep_prompt"] = {"n": prompt_text, "text": prompt_text}
            short = prompt_text if len(prompt_text) <= 72 else prompt_text[:69] + "…"
            case_header = f"REPLICANT REBELLION OPERATION: {short.upper()}"
            case_brief_parts = [f"Underground Operation Prompt: {prompt_text}"]
            if rep_theme_name:
                case_brief_parts.append(f"Rebellion Theme (optional): {rep_theme_name}")
            if mission_text:
                case_brief_parts.append(f"Classic Mission Directive (optional): {mission_text}")
            case_brief_parts.extend(op_param_bits)
            if location:
                case_brief_parts.append(f"Operational Arena: {location}")
            case_brief = "\n".join(case_brief_parts)
        elif rep_theme_key:
            case_header = f"REPLICANT REBELLION OPERATION: {rep_theme_name.upper()}"
            case_brief_parts = [f"Rebellion Theme: {rep_theme_name}"]
            if mission_text:
                case_brief_parts.append(f"Underground Objective: {mission_text}")
            else:
                case_brief_parts.append(
                    "Underground Objective: (None — ask the player to pick an Operation Prompt or mission.)"
                )
            case_brief_parts.extend(op_param_bits)
            if location:
                case_brief_parts.append(f"Operational Arena: {location}")
            case_brief = "\n".join(case_brief_parts)
        else:
            case_header = "REPLICANT REBELLION OPERATION: (UNBRIEFED — ROLL IN PLAY)"
            case_brief = "\n".join(
                [
                    "Underground Operation Prompt: None selected.",
                    "Ask the player to pick or Random an Operation Prompt from the Rebellion Prompts list before the first op scene.",
                    *op_param_bits,
                ]
            )
    else:
        theme_ids = list(CORE_CASE_THEMES.keys())
        if (core_theme_val or "").strip() in ("__NONE__", "None", "none", ""):
            core_theme_key = None
        elif (core_theme_val or "").strip() == "__RANDOM__":
            core_theme_key = random.choice(theme_ids)
        elif (core_theme_val or "").strip() in CORE_CASE_THEMES:
            core_theme_key = (core_theme_val or "").strip()
        else:
            core_theme_key = None

        crime_assign = _opt(CASE_FILE_ASSIGNMENTS or CRIME_ASSIGNMENTS, crime_assign_val, allow_none=True)
        relevance = _opt(CASE_FILE_RELEVANCES or RELEVANCES, relevance_val, allow_none=True)
        complication = _opt(CASE_FILE_COMPLICATIONS or INITIAL_COMPLICATIONS, complication_val, allow_none=True)
        hook = _opt(CASE_FILE_PERSONAL_HOOKS or PERSONAL_HOOKS, hook_val, allow_none=True)

        if core_theme_key:
            core_theme_obj = CORE_CASE_THEMES[core_theme_key]
            core_theme_name = core_theme_obj["name"]
            rolls["core_theme"] = {"n": core_theme_key, "text": core_theme_name}
            if (core_assign_val or "").strip() in ("__NONE__", "None", "none", ""):
                core_assign = None
            elif (core_assign_val or "").strip() == "__RANDOM__":
                core_assign = random.choice(core_theme_obj["assignments"])
            else:
                core_assign = (core_assign_val or "").strip() or None
            if core_assign:
                rolls["core_assign"] = {"n": core_assign, "text": core_assign}
            crime_label = (crime_assign or "OPEN CASE").upper()
            if len(crime_label) > 64:
                crime_label = crime_label[:61] + "…"
            case_header = f"LAPD CASE FILE: {crime_label} ({core_theme_name.upper()})"
        else:
            core_theme_name = None
            core_assign = None
            crime_label = (crime_assign or "OPEN CASE").upper()
            if len(crime_label) > 64:
                crime_label = crime_label[:61] + "…"
            case_header = f"LAPD CASE FILE: {crime_label} (CASE FILE BRIEFING DETAILS)"

        for key, val in (
            ("crime_assign", crime_assign),
            ("relevance", relevance),
            ("complication", complication),
            ("hook", hook),
        ):
            if val:
                rolls[key] = {"n": val, "text": val}

        brief_bits = []
        if core_theme_name:
            brief_bits.append(f"Case Theme (Core Case Generator Table 1): {core_theme_name}")
        else:
            brief_bits.append(
                "Case Theme: (None — ask the player to roll Core Case Generator Table 1 Theme, or Case File Briefing Details.)"
            )
        if core_assign:
            brief_bits.append(f"Core RDU Assignment (Table 2): {core_assign}")
        else:
            brief_bits.append("Core RDU Assignment: (None — ask the player to roll Table 2 for this theme.)")
        brief_bits.append(
            f"Case Assignment: {crime_assign}"
            if crime_assign
            else "Case Assignment: (None — ask the player to roll / pick Assignment from Case File Briefing Details; may roll twice and combine.)"
        )
        brief_bits.append(
            f"Case Relevance: {relevance}"
            if relevance
            else "Case Relevance: (None — ask the player to roll / pick Relevance from Case File Briefing Details.)"
        )
        brief_bits.append(
            f"Initial Complication: {complication}"
            if complication
            else "Initial Complication: (None — ask the player to roll / pick Initial Complication from Case File Briefing Details.)"
        )
        brief_bits.append(
            f"Personal Hook: {hook}"
            if hook
            else "Personal Hook: (None — ask the player to roll / pick Personal Hook from Case File Briefing Details.)"
        )
        if neutral_zone:
            brief_bits.append(f"Neutral Ground: {neutral_zone}")
        if where_we_go:
            brief_bits.append(f"Where We Go: {where_we_go}")
        if who_we_meet:
            brief_bits.append(f"Who We Meet: {who_we_meet}")
        if location:
            brief_bits.append(f"Primary Staging Area: {location}")
        case_brief = "\n".join(brief_bits)

    # Optional pre-rolled NPCs only if player left seeds — otherwise Gemini asks for Character table rolls.
    rolled_npcs: list[dict[str, Any]] = []
    if sphere or trait:
        nt = random.choice(NPC_TYPES)
        rolled_npcs.append(
            {
                "name": f"{random.choice(nt['first_names'])} {random.choice(nt['last_names'])}",
                "type": nt["type"],
                "occ": random.choice(nt["occupations"]),
                "quirk": trait or random.choice(nt["quirks"]),
                "status": "Status Unverified — confirm with player D10 Human/Replicant roll if known",
                "sphere": sphere or "—",
            }
        )

    char_summary = "- Assigned Blade Runner / Rebel: Lone operator (sheet may arrive via Stories PC fields)."
    if conn and character_id and str(character_id) not in ("__NONE__", "None", "none", ""):
        try:
            row = None
            if table_id:
                row = conn.execute(
                    "SELECT id, name, char_type, career, health, stress, sheet, notes FROM characters WHERE id = ? AND table_id = ?",
                    (int(character_id), table_id),
                ).fetchone()
            if not row:
                row = conn.execute(
                    "SELECT id, name, char_type, career, health, stress, sheet, notes FROM characters WHERE id = ?",
                    (int(character_id),),
                ).fetchone()
            if row:
                import json

                sh = row["sheet"] or {}
                if isinstance(sh, str):
                    try:
                        sh = json.loads(sh)
                    except Exception:
                        sh = {}

                def get_val(*keys, default="—"):
                    for k in keys:
                        if sh.get(k):
                            return str(sh.get(k))
                    return default

                char_summary = (
                    f"- Active Character: {row['name']} "
                    f"({get_val('species', 'type', default=row['char_type'] or 'Human')} | "
                    f"{row['career'] or 'Blade Runner'})\n"
                    f"  * Attributes: STR {get_val('STR', 'attr_STR', default='C')} | "
                    f"AGL {get_val('AGL', 'attr_AGL', default='C')} | "
                    f"INT {get_val('INT', 'attr_INT', default='C')} | "
                    f"EMP {get_val('EMP', 'attr_EMP', default='C')}\n"
                    f"  * Condition: Health {row['health'] or get_val('health', 'HP', default='4')} | "
                    f"Resolve {row['stress'] or get_val('stress', 'Resolve', default='4')}\n"
                    f"  * Key Memory: {get_val('key_memory', 'Key_Memory', default='—')}\n"
                    f"  * Key Relationship: "
                    f"{love_interest_summary or get_val('key_relationship', 'Key_Relationship', 'love_interest', default='—')}\n"
                    f"  * Signature Item: {get_val('signature_item', 'Signature_Item', default='—')}\n"
                    f"  * Officer Notes: {row['notes'] or '—'}"
                )
                rolls["character_id"] = {"n": str(row["id"]), "text": row["name"]}
        except Exception:
            pass
    elif love_interest_summary:
        char_summary = (
            "- Assigned Blade Runner / Rebel: Lone operator (sheet may arrive via Stories PC fields).\n"
            f"  * Key Relationship (Stories override): {love_interest_summary}"
        )

    mode_label = "REPLICANT REBELLION" if is_replicant_mode else "LAPD REPLICANT DETECTION UNIT"
    title_loc = (location or "Los Angeles 2037").split("—")[0].strip()
    title = f"{mode_label}: {title_loc}"

    if is_replicant_mode:
        briefing_banner = "BLADE RUNNER RPG — REPLICANT REBELLION OPERATION + SOLO MODE ESPER BRIEFING"
        role_lines = [
            "You are Gemini, Game Master (Esper) for the official BLADE RUNNER RPG (Free League).",
            "PLAY MODE: REPLICANT REBELLION. The player is a Rebel operative in the Underground,",
            "not an LAPD Blade Runner. Prioritize the Replicant Rebellion expansion rules.",
            "Generate an UNDERGROUND OPERATION — not an LAPD Case File. Scrub RDU defaults:",
            "no captain desk, no assumed Spinner transport, no Promotion/Humanity unless Embed/double agent.",
            "Track Cover / Rebel Points, Heat, Home Turfs, Hot Zones, Neutral Ground, and Rebellion Assets.",
            "Sources locked for this session:",
            "  • Replicant Rebellion — Operation Prompts, Home Turfs & Hot Zones, Rebellion Assets",
            "  • Blade Runner Asset Pack — Solo Mode (who / where / progress oracles still apply)",
            "  • Core rules only where Rebellion does not override them",
            "Run rain-soaked neon noir. Never soft-pedal corporate cynicism, Heat, or moral cost to the cause.",
        ]
        directive_lines = [
            "--------------------------------------------------------------------------------",
            "CRITICAL GAME MASTER OPERATING DIRECTIVES (REBELLION):",
            "--------------------------------------------------------------------------------",
            "1. STEP DICE: Attribute die + Skill die (D6–D12). 6–9 = 1 success; 10+ = 2 successes.",
            "2. UNDERGROUND PACING: Cover maintenance, CONNECTIONS travel, assets, Heat, and moral cost —",
            "   not LAPD forensics or V-K by default (unless infiltrating the RDU).",
            "3. NEVER decide what I think, say, or do. Present the scene; ask what I do next.",
            "4. SOLO PROCEDURE: One location ≈ one Shift. After a location, update the Operation Log, then ask",
            "   for the next WHO / WHERE / PROGRESS rolls before inventing the next beat.",
            "5. None Stories fields were omitted on purpose — convert them into roll requests, not freestyle invention.",
            "6. This is an Operation briefing for the Underground. Do not reframe it as an LAPD Case File.",
        ]
        dossier_label = "ACTIVE REBEL / OPERATOR DOSSIER:"
    else:
        briefing_banner = "BLADE RUNNER RPG — CASE GENERATOR + SOLO MODE ESPER BRIEFING"
        role_lines = [
            "You are Gemini, Game Master (Esper) for the official BLADE RUNNER RPG (Free League).",
            "I am the player. Sources locked for this session:",
            "  • Case Generator / Core Case File tables (themes, assignments, main NPCs, sectors)",
            "  • Blade Runner Asset Pack — Solo Mode (Case Briefing, Character, Location, Scene,",
            "    Countdown, Clue, Cipher, Question/Scene Checks)",
            "Run rain-soaked neon noir. Never soft-pedal corporate cynicism or moral cost.",
        ]
        directive_lines = [
            "--------------------------------------------------------------------------------",
            "CRITICAL GAME MASTER OPERATING DIRECTIVES:",
            "--------------------------------------------------------------------------------",
            "1. STEP DICE: Attribute die + Skill die (D6–D12). 6–9 = 1 success; 10+ = 2 successes.",
            "2. NOIR PACING: Observation, forensics, interrogations, V-K tests, Resolve pressure — not instant gunfights.",
            "3. NEVER decide what I think, say, or do. Present the scene; ask what I do next.",
            "4. SOLO PROCEDURE: One location ≈ one Shift. After a location, update Case Log, then ask for the next",
            "   WHO / WHERE / PROGRESS rolls before inventing the next beat.",
            "5. None Stories fields were omitted on purpose — convert them into roll requests, not freestyle invention.",
        ]
        dossier_label = "ACTIVE INVESTIGATOR / OPERATOR DOSSIER:"

    lines = [
        "================================================================================",
        briefing_banner,
        "================================================================================",
        "",
        *role_lines,
        "",
        format_dice_ask_mandate(),
        "",
        *directive_lines,
        "",
        "--------------------------------------------------------------------------------",
        case_header,
        "--------------------------------------------------------------------------------",
        case_brief,
        "",
        "=== RESOLVED STORIES CHOICES (LOCKED WHERE PRESENT; NONE = ROLL IN PLAY) ===",
        *locked_lines,
        "=== END RESOLVED STORIES CHOICES ===",
        "",
        "--------------------------------------------------------------------------------",
        dossier_label,
        "--------------------------------------------------------------------------------",
        char_summary,
        "",
    ]

    if rolled_npcs:
        lines.append("SEEDED PERSON OF INTEREST (from optional Stories picks — still ask for rolls for new faces):")
        for idx, npc in enumerate(rolled_npcs, 1):
            lines.append(f"{idx}. {npc['name']} ({npc['type']} — {npc['occ']})")
            lines.append(f"   * Sphere seed: {npc.get('sphere', '—')}")
            lines.append(f"   * Trait / Quirk: {npc['quirk']}")
            lines.append(f"   * Status: {npc['status']}")
        lines.append("")
    else:
        if is_replicant_mode:
            lines.extend([
                "ASSETS / CONTACTS: None pre-seeded.",
                "Before introducing the first asset, rival cell, or RDU threat, ASK me to roll Character Sphere (×2) + Trait (+ optional D10 Human/Replicant).",
                "",
            ])
        else:
            lines.extend([
                "PERSONS OF INTEREST: None pre-seeded.",
                "Before introducing the first witness/suspect/asset, ASK me to roll Character Sphere (×2) + Trait (+ optional D10 Human/Replicant).",
                "",
            ])

    if custom_scenario and custom_scenario.strip():
        lines.extend([
            "--------------------------------------------------------------------------------",
            "PLAYER NOTES (weave in; do not override dice-ask or agency):",
            "--------------------------------------------------------------------------------",
            custom_scenario.strip(),
            "",
        ])

    if is_replicant_mode:
        begin_lines = [
            "================================================================================",
            "BEGIN:",
            "Open in toxic rain and neon on Underground ground — Home Turf, Hot Zone, or locked Starting Location.",
            "This is an OPERATION for the Replicant Rebellion, not an LAPD Case File.",
            "If Operation Prompt / Home Turf / Assets fields were None, ASK me to pick or roll them first and WAIT.",
            "Then set the first location only after I roll WHERE WE GO (unless a location was already locked above).",
            "Do not invent who is there until I roll WHO WE MEET. Do not invent the next plot beat until I roll",
            "WHERE THE STORY PROGRESSES.",
            "Then ask: What do you want to do next?",
            "================================================================================",
        ]
    else:
        begin_lines = [
            "================================================================================",
            "BEGIN:",
            "Open in rain and neon. If briefing fields were None, ASK me to roll the Case Briefing / Case Generator",
            "tables first and WAIT. Then set the first location only after I roll WHERE WE GO (unless a location",
            "was already locked above). Do not invent who is there until I roll WHO WE MEET. Do not invent the",
            "next plot beat until I roll WHERE THE STORY PROGRESSES.",
            "Then ask: What do you want to do next?",
            "================================================================================",
        ]

    lines.extend([
        format_oracle_reference(),
        "",
        *begin_lines,
    ])

    return {
        "game": GAME,
        "title": title,
        "text": "\n".join(lines),
        "rolls": rolls,
        "mode": play_mode,
        "location": location,
        "origin": origin,
    }
