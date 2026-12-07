"""Short "what type of class is this" lines for Character Creation.

Sources: class spreads already transcribed into the Borg / hub generators
(and the PDFs those generators cite). Do not invent a class that has no
generator entry — fall back to blurb / kind / occupations already on the dict.
"""

from __future__ import annotations

from typing import Any

# Type-of-class lines taken from generator extras, features, blurbs, and PDF cites.
# Mechanical dice live on the ability panel; these say what the class *is*.
MORK_BORG: dict[str, str] = {
    "Classless": (
        "No class — a doomed wretch with no special training. "
        "Two abilities use 4d6 drop lowest; d2 Omens."
    ),
    "Fanged Deserter": (
        "Brutal close-combat deserter. Bites, illiterate, cannot use scrolls. "
        "Strength-heavy; Agility and Presence suffer."
    ),
    "Gutterborn Scum": (
        "Stealthy street rat and thief from the gutters. Strength-weak; "
        "Presence and Agility tests are easier (Stealthy −2 DR)."
    ),
    "Esoteric Hermit": (
        "Isolated mystic and scroll-user. Presence-strong, Strength-weak; "
        "starts with one random scroll."
    ),
    "Wretched Royalty": (
        "Dispossessed noble. No ability adjustments; two heirloom features; "
        "no heavy armor."
    ),
    "Heretical Priest": (
        "Armored priest of a false faith. Presence-strong, Strength-weak; "
        "may use Powers in medium armor."
    ),
    "Occult Herbmaster": (
        "Alchemist with a portable laboratory. Toughness-strong, Strength-weak; "
        "brews two random decoctions daily."
    ),
    "Pale One": (
        "Alien outsider. Agility and Presence up, Toughness down. "
        "Literate only in dead languages; one random Power each dawn or dusk."
    ),
    "Dead God's Prophet": (
        "Cultist of a slain god. Presence-strong, Toughness-weak; two gifts. "
        "Literate; hostile to a false god's scrolls."
    ),
    "Forlorn Philosopher": (
        "Ruthless inquisitor-scholar. Presence-strong, Strength-weak; "
        "starts with a Tablet of Ochre Obscurity."
    ),
    "Sacrilegious Songbird": (
        "Cursed musician who twists Morale. Presence-strong, Toughness-weak; "
        "spend a Power use to swing a Morale check."
    ),
    "Shedding Vicar": (
        "Skin-peeling heretic. Presence-strong, Agility-weak; never wears armor; "
        "starts with unclean scrolls."
    ),
    "Cannibal Cook": (
        "Battlefield cook who eats the dead. No ability mods; Predatory Gaze "
        "and a femur as a weapon."
    ),
    "Cursed Skinwalker": (
        "Shapeshifter into a cursed animal form. Strength and Toughness up, "
        "Presence down. Shift takes one painful round."
    ),
    "Mushroom Eater": (
        "Drug-addled forager (Svampätare). Presence on 2d6; foraged doses warp "
        "reality for anyone who eats them."
    ),
    "Wasted Wizard": (
        "Blaze-of-glory caster with Anti Barbarian Robes (−d8 non-magical) and "
        "four fixed spells. Absolute HP 5d6; Morale 9."
    ),
    "Offspring of Pan": (
        "Goat-spawned charmer from Abyss of Hallucinations. Soft Toughness, "
        "charming Presence; animal features and an Aulos or Annihilation Song."
    ),
    "Mountaineer": (
        "Armorless high-altitude adept (Abyss of Hallucinations). Rolls 5d4 "
        "for abilities instead of 3d6; cannot wear armor."
    ),
    "Seeker of the Left Hand Path": (
        "Will-bending sorcerer who embodies a deity (Abyss of Hallucinations). "
        "Presence-strong, Strength-weak."
    ),
}

MORK_DOD: dict[str, str] = {
    "Kerosene Sorcerer": (
        "Oil-addict spellcaster. Toughness, Presence, and Knowledge up; Agility "
        "down. Drink oil once/day to replenish Powers."
    ),
    "Putrid Death Sorcerer": (
        "Necromancer of rotting flesh. Toughness-weak, Presence-strong; speaks "
        "with corpses and wakes cadavers."
    ),
    "Bonesaw Surgeon": (
        "Field surgeon, not a spellcaster. Knowledge and Presence up, Strength "
        "down; Bonesaw Surgery heals — or amputates on a 1."
    ),
    "Blood Fueled Voidgrinder": (
        "Engineer-sorcerer with a hand-mounted buzzsaw. Knowledge and Presence "
        "up, Agility down; drinks blood to boost Strength."
    ),
    "Reptilian Cutthroat": (
        "Scaled killer-climber. Toughness and Agility up, Knowledge down; "
        "devours Daemons to heal."
    ),
    "Gore Grinder": (
        "Huge melee brute. Toughness and Strength up, Agility and Presence down; "
        "headbutts after solid melee hits."
    ),
}

CY_BORG: dict[str, str] = {
    "Amateur Pro Wrestler": (
        "Kayfabe athlete (P!LLS FVLL of GODS). Special moves 3/day and a "
        "gimmick; Agility and Strength up, Knowledge down."
    ),
    "Classless Punk": (
        "Untrained street punk — no class package. 4d6 drop lowest on two "
        "abilities; d4 Glitches."
    ),
    "Burned Hacker": (
        "Hacker who runs Apps instead of Nano/cybertech. Knowledge up; "
        "Strength and Toughness down."
    ),
    "Corp Killer": (
        "Corporate assassin built for autofire (−1 DR). Toughness up; "
        "Knowledge and Presence down."
    ),
    "Forsaken Gang-Goon": (
        "Stealthy gang fighter with specialty street gear. Strength down; "
        "Stealthy (−2 DR Presence/Agility)."
    ),
    "Hunted Doppelganger": (
        "JKW shapeshifting killer wearing a last-victim's face. Strength and "
        "Toughness up; Knowledge and Presence down."
    ),
    "MoonPunk": (
        "Night-only Nano-gifted punk. Presence 3d6+3; HP = Presence + d2; "
        "Moon Gift inactive by day."
    ),
    "Orphaned Gearhead": (
        "Mechanic/pilot who repairs and drives machines. Knowledge up, "
        "Presence down; starts with a pilot machine."
    ),
    "Private Detective": (
        "Investigator with analog tools and last-case fallout. Presence up; "
        "Investigation Presence DR10 (fail → Knowledge DR14, 3/day)."
    ),
    "Renegade Cyberslasher": (
        "Cyber-bladed street fighter. Strength and Presence up, Knowledge down; "
        "cybertech replaces Apps/Nano."
    ),
    "Rōnin": (
        "Dishonored sword-punk with katana quirks. Presence up, Knowledge down."
    ),
    "Shunned Nanonancer": (
        "Nano-marked caster who starts with Nano. Presence up, Toughness down; "
        "Apps/cybertech become Nano."
    ),
    "Void-Warped Freefaller": (
        "Yaksha/chalkdown orbital-return survivor. Knowledge and Agility down, "
        "Presence up; Apps/Cybertech become Nano; Alien Syndrome."
    ),
}

TORQUE_BORG: dict[str, str] = {
    "Roaming Waster": (
        "Classless waster. 4d6 drop lowest on abilities; HP Toughness+d10; "
        "armor d10, headware d8."
    ),
    "Bloodied Butcher": (
        "Blade-studied melee bruiser. Strength up, Cognition down; Bloodsoaked "
        "Rage after two deaths."
    ),
    "Unbridled Esper": (
        "Psychic with throbbing migraines. Cognition up, Presence down; "
        "Augs/day with a d100 backlash table."
    ),
    "Unstable Cultist": (
        "Bleed-channeling cultist. Cognition up, Strength down; starts with "
        "Bloodbolt and Channel The Bleed."
    ),
    "Wretched Headhunter": (
        "Crack-shot bounty hunter. Presence up; Toughness and Strength down; "
        "mastered custom gun plus a derringer contingency."
    ),
    "Doomed Acolyte": (
        "Irridia hunter whose vigil is over. Cognition and Toughness up, "
        "Strength down; edicts/day, no test."
    ),
    "Insidious Artificer": (
        "Scrap jury-rigger. No flat ability mods; scrap weapons, Cognition DR12 "
        "to jury-rig, carry 4+Toughness scrap."
    ),
    "Mutated BioPunk": (
        "Gland-swollen mutant. Toughness up; Presence and Agility down; "
        "mutations/day from Toughness."
    ),
    "Savage Beastmaster": (
        "Beast-bonded waster. Presence up, Toughness down; you and the beast "
        "act separately."
    ),
}

HELLSPAWN: dict[str, str] = {
    "Hellspawn": (
        "Infernal hunter of the Ledger (Create Character). 4d6 drop lowest → "
        "−3…+3; HP = Resilience + d8; Form, Binding, Relics, Torment."
    ),
    "Hellslayer": (
        "Slayer variant (HELLSLAYER.pdf). 3d6 with Slayer bonuses → −3…+3; "
        "HP = Resilience + 2d6; Slayer armor/weapons, third arm, Leech Vitality "
        "— no Hellspawn Form / Relics / Binding."
    ),
}

DRAGONBANE: dict[str, str] = {
    "Artisan": (
        "Crafts-person (blacksmith, carpenter, tanner). Key STR. Starting "
        "Heroic Ability: Master Blacksmith / Carpenter / Tanner (Stats.pdf / "
        "Heroic Abilities.pdf)."
    ),
    "Bard": (
        "Performer and speaker. Key CHA. Starting Heroic Ability: Musician "
        "(or Harmonism from the Harmonism PDF)."
    ),
    "Fighter": (
        "Weapon specialist. Key STR. Starting Heroic Ability: Veteran."
    ),
    "Hunter": (
        "Tracker and wilderness fighter. Key AGL. Starting Heroic Ability: "
        "Companion."
    ),
    "Knight": (
        "Mounted/armored warrior. Key STR. Starting Heroic Ability: Guardian."
    ),
    "Mage": (
        "Spellcaster. Key WIL. Picks a Magic Class (Animism / Elementalism / "
        "Mentalism, plus expansion schools) instead of a profession Heroic Ability."
    ),
    "Mariner": (
        "Sailor. Key AGL. Starting Heroic Ability: Sea Legs."
    ),
    "Merchant": (
        "Trader. Key CHA. Starting Heroic Ability: Treasure Hunter."
    ),
    "Scholar": (
        "Learned adventurer. Key INT. Starting Heroic Ability: Intuition."
    ),
    "Thief": (
        "Sneak and cutpurse. Key AGL. Starting Heroic Ability: Backstabbing."
    ),
}

ROTLD: dict[str, str] = {
    "Final Girl": (
        "Agile Hero (living). Improvised-weapon survivor who helps allies and "
        "gets away from creeps — Everyday Heroes class pages."
    ),
    "Postmortem Technician": (
        "Wise Hero (living). Darrow Chemical tech with a deceased-unit "
        "companion, paretic infusion rifle, and Trioxin handling."
    ),
    "Rageful Dead": (
        "Strong Hero (Living Dead only). Unliving weapon with lacerating "
        "spikes, bite, and the Pain of Being Dead."
    ),
}

BY_GAME: dict[str, dict[str, str]] = {
    "mork_borg": MORK_BORG,
    "mork_dod": MORK_DOD,
    "cy_borg": CY_BORG,
    "torque_borg": TORQUE_BORG,
    "hellspawn": HELLSPAWN,
    "dragonbane": DRAGONBANE,
    "living_dead": ROTLD,
    "rotld": ROTLD,
}


def _from_data(data: dict[str, Any] | None) -> str:
    data = data or {}
    for key in ("summary", "blurb", "description"):
        val = str(data.get(key) or "").strip()
        if val:
            return val
    kind = str(data.get("kind") or "").strip()
    if kind:
        text = kind[0].upper() + kind[1:]
        special = str(data.get("special") or "").strip()
        if special:
            first = special.split("—", 1)[0].strip().rstrip(".")
            return f"{text}. {first}."
        return f"{text}."
    occ = data.get("occupations") or []
    if occ:
        sample = ", ".join(str(o) for o in list(occ)[:6])
        more = "…" if len(list(occ)) > 6 else ""
        return f"Occupations include {sample}{more}."
    item_label = str(data.get("item_label") or "").strip()
    name = str(data.get("name") or "").strip()
    if item_label and name:
        return f"Outlaw background (BackGround_Class.pdf): {name} — {item_label}."
    if item_label:
        return f"Outlaw background (BackGround_Class.pdf): {item_label}."
    edu = str(data.get("edu") or "").strip()
    employer = str(data.get("employer") or "").strip()
    rec = [str(r) for r in (data.get("rec") or []) if str(r).strip()]
    if edu or employer:
        bits = []
        if edu:
            bits.append(edu.rstrip(".") + ".")
        if employer:
            bits.append(f"Employer: {employer}.")
        if rec:
            bits.append("Recommended stats: " + ", ".join(rec) + ".")
        return " ".join(bits)
    key_attr = data.get("key_attribute") or data.get("key")
    key_skill = data.get("key_skill")
    skills = data.get("skills")
    skill_names = (
        [str(s) for s in skills if str(s).strip()]
        if isinstance(skills, (list, tuple))
        else []
    )
    if key_attr and key_skill:
        return f"Key Attribute {key_attr}; Key Skill {key_skill}."
    if key_attr:
        bits = [f"Key {key_attr}."]
        if skill_names:
            bits.append("Skills: " + ", ".join(skill_names[:8]) + ".")
        who = []
        if data.get("human") is True:
            who.append("human")
        if data.get("replicant") is True:
            who.append("replicant")
        if who:
            bits.append("Open to " + " and ".join(who) + ".")
        return " ".join(bits)
    traits = str(data.get("traits") or "").strip()
    if traits:
        return traits
    source = str(data.get("source") or "").strip()
    if source:
        return source
    return ""


def for_class(game: str, name: str, data: dict[str, Any] | None = None) -> str:
    """Return a one- or two-sentence type summary, or '' if nothing known."""
    game_key = (game or "").strip().lower().replace(" ", "_").replace("-", "_")
    label = (name or "").strip()
    table = BY_GAME.get(game_key) or {}
    if label in table:
        return table[label]
    # Frontier Scum option values are d66 codes; the row still has a name.
    row_name = str((data or {}).get("name") or "").strip()
    if row_name and row_name in table:
        return table[row_name]
    return _from_data(data)
