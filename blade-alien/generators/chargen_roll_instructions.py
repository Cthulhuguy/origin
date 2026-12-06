"""Manual chargen roll instructions for Character Generators.

Text is drawn from methods already encoded in generators (and matching UI/
PDF notes). Do not invent dice systems here — if a game has no documented
attribute dice in code, say so briefly.
"""

from __future__ import annotations

from typing import Any

# Keys match templates/characters.html how_to_roll(...) calls.
INSTRUCTIONS: dict[str, dict[str, Any]] = {
    "alien": {
        "title": "How to roll (Alien RPG)",
        "source": "generators/alien.py — campaign careers",
        "lines": [
            "Attributes (Strength, Agility, Wits, Empathy): Random = roll 4× d6, reroll any 1 or 6 (keep 2–5). Assign the highest to your career’s key attribute (at most one 5). Or use 14-point buy: key up to 5, others 2–4, total 14.",
            "Skills (10 points): key career skill at 3; two other career skills at 2; three non-career skills at 1. Career skills may go to 3; general skills max 1 at creation.",
            "Synthetic: android attribute rules apply when Human or Synthetic = Synthetic.",
            "Allocate mode + Auto generate fill legal picks without reinventing the pools; Random auto-spends the same rules.",
        ],
    },
    "blade_runner": {
        "title": "How to roll (Blade Runner RPG)",
        "source": "generators/blade_runner.py — YEARS / archetypes",
        "lines": [
            "No classic attribute dice. Attributes start at C; skills at D. Years on the force grant increases (Rookie 4 attr / 8 skill; Seasoned 3/10; Veteran 2/12; Old-Timer 1/14). Key attribute must reach B+; key skills C+.",
            "Optional: drop one non-key attribute C→D for one extra attribute increase. Replicants are always Rookie, get +1 Strength or Agility increase, +2 Health, −2 Resolve, −1 Promotion/Chinyen.",
            "Nature D6 (Human/Replicant), Archetype D12, Years D12 — or pick. Allocate spends the year pools via increase dropdowns; Auto generate fills legal targets.",
        ],
    },
    "cthulhu": {
        "title": "How to roll (Call of Cthulhu 7e)",
        "source": "generators/call_of_cthulhu.py — Investigator creation + 1920s sheet",
        "lines": [
            "Characteristics: STR, CON, DEX, APP, POW = 3d6×5 each. SIZ, INT, EDU = (2d6+6)×5 each. Then half/fifth values.",
            "Age band next (15–19: −5 STR/SIZ and EDU, roll Luck twice keep higher; 20s–30s: 1 EDU check; 40s+: EDU checks + STR/CON/DEX and APP losses). Luck = 3d6×5.",
            "Derived: HP = (CON+SIZ)÷10 down; SAN = POW; MP = POW÷5; MOV 7/8/9 from STR·DEX vs SIZ then age −1…−5; DB/Build from STR+SIZ table; Dodge = ½ DEX; Own Language = EDU.",
            "Occupation skill points = occupation formula (often EDU×4; some EDU×2 + DEX/STR/APP/POW×2). Spend among occupation skills + Credit Rating in range. Personal interests = INT×2 (any skills except Mythos).",
            "Backstory (My Story): Personal Description, Ideology/Beliefs, Significant People, Meaningful Locations, Treasured Possessions, Traits — star one key connection. Estimate stats on the form for live pools and skill %; Allocate prefers occupation + personal skills, or Random auto-spends.",
        ],
    },
    "cy_borg": {
        "title": "How to roll (CY_BORG)",
        "source": "generators/cy_borg.py",
        "lines": [
            "Abilities Agility, Knowledge, Presence, Strength, Toughness: roll 3d6 each (or choose 4d6 drop lowest), then map the total to −3…+3 (same Mörk Borg table).",
            "Classless punks: 4d6 drop lowest on two abilities (the rest stay 3d6). Classes apply their own ± dice mods (e.g. Cutting Edge Knowledge 3d6+2).",
            "Debt often 3d6×1,000¤ (or the class’s own debt). Names d66; style/feature/obsession/etc. from creation tables. Glitches = class die or listed count.",
        ],
    },
    "corp_borg": {
        "title": "How to roll (CORP-BORG — Your Resume)",
        "source": "generators/corp_borg.py — Traits.pdf + Create Yo + class PDFs",
        "lines": [
            "Traits.pdf: Soft Skills, Hard Skills, Flexibility, Integrity, Knowledge — roll 3d6 (or whatever your position states) for each Trait, apply class ± mods, then map the total onto sticky-note scores: 1–4 → −3 · 5–6 → −2 · 7–8 → −1 · 9–12 → 0 · 13–14 → +1 · 15–16 → +2 · 17–20 → +3.",
            "Classless Corporat: add d2 to each Trait roll before that table. Position examples still stand (Engineer Hard/Knowledge 3d6+2 & Soft 3d6−4; Nepo-Baby Integrity 2d6−1; etc.).",
            "Savings, Undos, and HP come from the class (HP = Integrity sticky-note + class die). Create Yo: deadly office tool, suit, then Welcome Pack — d6 bag, d12 essential, d12 special.",
            "Office Supplies: roll a few d10s on Useless Office Stuff (potted plant, monitor, thermos, Berf gun…), or use that table in place of Deadly Office Tools.",
            "Equipment.pdf shop prices (bags, cantina, lodging, services) are stamped into the Stories Gemini GM prompt — not picked on this form.",
            "Pick or roll class tables (project, stress quirks, favors, nostalgia artifact, etc.). Designer/Bootlicker start with a random Incantation (Knowledge DR12).",
        ],
    },
    "delta_green": {
        "title": "How to roll (Delta Green)",
        "source": "generators/delta_green.py — Agent’s Handbook",
        "lines": [
            "Statistics STR, CON, DEX, INT, POW, CHA: roll 4d6 drop lowest six times (scores 3–18), or use an array — Well-rounded 13/13/12/12/11/11, Focused 15/14/12/11/10/10, Highly focused 17/14/12/10/10/9.",
            "Place recommended profession stats high (Random) or assign your six scores yourself (Allocate). Profession skills: fixed ratings + optional or-skill + pick-N choices; bonus package +20 to eight skills.",
            "Derived: HP = (STR+CON)/2 rounded down, WP = POW, SAN = POW×5, BP = SAN−POW.",
        ],
    },
    "dragonbane": {
        "title": "How to roll (Dragonbane)",
        "source": "generators/dragonbane.py — Stats.pdf",
        "lines": [
            "Attributes STR, CON, AGL, INT, WIL, CHA: roll 4d6 drop lowest six times (3–18). Random favors the profession key attribute (one swap) or forces it highest. Player allocate: enter/distribute the six scores (pool/shared table allowed).",
            "Age after rolls (cap 18): Young AGL/CON +1 and 6+2 trained; Adult 6+4; Old STR/AGL/CON −2, INT/WIL +1 and 6+6 trained.",
            "Kin package (always applied): movement base from Stats.pdf + AGL mod, plus that kin’s innate ability (rare/nightkin blurbs from uploaded kin sheets; core six names/WP from in-repo tables).",
            "Profession package (always applied): key attribute, six trained skills from the profession (or Magic Class) list, one of three Gear.pdf kits, food/silver dice, and one starting Heroic Ability — profession default when Random (Fighter→Veteran, Hunter→Companion, …). Mage skips Heroic for Magic Class.",
            "Skills: Profession skills pool cards show linked attribute · base → trained (2×). Train six from that pool plus age free skills (Young +2 / Adult +4 / Old +6). Allocate splits profession picks vs free-by-age with slots remaining; Mage casting/required skills stay locked. Random auto-spends. HP = CON, WP = WIL.",
            "Heroic Abilities.pdf: non-Mages choose one starting Heroic Ability (dropdown lists the PDF catalog filtered by profession skill requirements; Random uses the profession default). Mage skips starting Heroic and trains a Magic Class instead.",
            "Mage (DB_magic1): skip starting Heroic; train one Magic Class, then three rank-1 spells and three magic tricks from that school or general magic. Alchemy/Enchanting have no school tricks (use general tricks). Harmonism starts as Bard (replaces Musician). Dracomancy is not a starting school.",
            "Equipment (Gear.pdf p.27): pick or roll one of the three profession gear kits; optional D20 memento. Simple clothes free. Starting silver (profession die) may buy more from Items.pdf — not free picks.",
            "Auto generate: lock Kin and Profession first, then the button rolls age, attributes, skills, heroic/magic, gear, appearance, and memento and opens the sheet.",
        ],
    },
    "frontier_scum": {
        "title": "How to roll (Frontier Scum)",
        "source": "generators/frontier_scum.py",
        "lines": [
            "Abilities Grit, Slick, Wits, Luck: each is 3d6 mapped to −3…+3 (Mörk Borg table).",
            "Backgrounds d66; bonus skill prompts d66; gun hand 2d6; Get Your Gun and other Weapon.pdf tables as marked. Silver: d10 per ability under +0.",
            "HP and bounty come from the Character Gen tables in code — leave dropdowns on Random to roll, or pick rows.",
        ],
    },
    "islands_of_weirdhope": {
        "title": "How to roll (Island of WeirdHope / Eco-Mofos)",
        "source": "generators/islands_of_weirdhope.py — Your PUnk / Adaptation Class / Burdens / Punk Stuff",
        "lines": [
            "Track every natural 1 you roll; each 1 → an extra roll on the d666 Punk Stuff table.",
            "HP = d6 (Hurt Protection). Adaptation = d6 (Summoner / Windwaker / Mermon / Aquanaut / Seadog / Freebooter) — Key Item fused; grants Abilities + starting Items. Freebooter also chooses Bionic (d6).",
            "STR, DEX, WIL = 2d6+3 each; you may make one swap. Luck = d6+6.",
            "Age = d6 decades walked the earth (1 = almost 20, 2 = 20-ish, …). Burden = d12 (occupies 1 of 10 Inventory slots until relieved).",
            "Start with d6 Juice (J) and a Supply. Two Relationships (d66). Description = roll d66 once on each column (Vibe / Prominent feature / Extra detail). Motivation d66. Name d66 First + Last (or invent).",
            "Leave dropdowns on Random to roll, or pick any table row. Forced Stuff fields optionally pin ones-extras from Punk Stuff.pdf.",
        ],
    },
    "kokotona": {
        "title": "How to roll (Kokotöna)",
        "source": "generators/kokotona.py",
        "lines": [
            "Attributes AGI, PRS, STR, TOH: class roll = 3d6 ± class mods, mapped to −3…+3. Classless: 4d6 drop lowest on two attributes; the other two stay 3d6.",
            "Optional premade arrays (no dice): A −3/0/1/3, B −2/−1/2/2, C 0/0/0/1 — shuffle onto the four abilities.",
            "True Name calendars, class (QP D10 / EP D12), and ancestry tables are separate picks/rolls.",
        ],
    },
    "hellspawn": {
        "title": "How to roll (Hellspawn)",
        "source": "generators/hellspawn.py",
        "lines": [
            "Type: Hellspawn (standard) or Hellslayer (HELLSLAYER.pdf).",
            "Hellspawn — Attributes: 4d6 drop lowest → −3…+3. HP = Resilience + d8. Daily Torment uses = Guile + d4. Unveil = Guile (min 1).",
            "Hellspawn kit: Infernal Ability d8; Weapon of Malice d10; Armor/Relic/Vessel d6; Torment d10; Tools d12; Form/Binding d10 — or pick.",
            "Hellslayer — Attributes: Wrath 3d6+2, Finesse 3d6+1, Guile 3d6, Resilience 3d6+1 → −3…+3. HP = Resilience + 2d6.",
            "Hellslayer kit: Slayer Armor −d2 + Helmet; two weapons (d12 each, 11–12 → Weapon of Malice); 3RD-ADV-HS third arm d8; Torment Leech Vitality; optional Tools of Damnation on a 6.",
        ],
    },
    "kult": {
        "title": "How to roll (KULT: Divinity Lost)",
        "source": "generators/kult.py",
        "lines": [
            "No attribute dice. Assign fixed arrays — Passive (Fortitude, Reflexes, Willpower): +2 / +1 / +0. Active (Charisma, Coolness, Intuition, Perception, Reason, Soul, Violence): +3 / +2 / +1 / +1 / +0 / −1 / −2.",
            "Moves use 2d10 + attribute (15+ success, 10–14 success with complication, −9 miss).",
            "Aware: pick/roll Dark Secret, disadvantages, three Advantages. Sleepers: no starting Advantages; secret forgotten until awaken.",
        ],
    },
    "torque_borg": {
        "title": "How to roll (Torque Borg)",
        "source": "generators/torque_borg.py",
        "lines": [
            "Abilities: 3d6 each → −3…+3. Roaming Waster (classless): 4d6 drop lowest on abilities; HP Toughness+d10; armor d10; headware d8.",
            "Class sheets set HP die, weapon, armor/headware, Dumb Luck, and kit (d6 bag + two d12 junk). Augs/day often d2+Cognition; some tables use d100.",
            "Wasted Names d6×d8. Leave lists on Random to roll.",
        ],
    },
    "pirate_borg": {
        "title": "How to roll (Pirate Borg)",
        "source": "generators/pirate_borg.py",
        "lines": [
            "Abilities Strength, Agility, Presence, Toughness, Spirit: 3d6 each → −3…+3 (class ± mods). Landlubber (classless): 4d6 drop lowest on all abilities; HP Toughness+d10; Devil’s Luck d2.",
            "Generic creator: container, cheap gear, fancy gear, then abilities. Class tables add gear, weapons, and Devil’s Luck die.",
            "Background silver often 2d6×10. Leave dropdowns on Random to roll table rows.",
        ],
    },
    "ronin": {
        "title": "How to roll (Rōnin)",
        "source": "generators/ronin.py",
        "lines": [
            "Abilities: 3d6 → −3…+3 with class mods. Classless custom warrior: 4d6 drop lowest; Resilience+d8 HP; 2d6×10 Ryō; d2 virtues.",
            "Class sheets set Ryō dice (e.g. 2d6×10, 3d6×10, 3d6+10), weapons, and class features.",
            "Optional tables on the sheet stay separate from ability rolls.",
        ],
    },
    "twilight_sword": {
        "title": "How to roll (Twilight Sword)",
        "source": "generators/twilight_sword.py — Abilities and Health.pdf",
        "lines": [
            "No ability dice. Eight Abilities (STR AGL VIT PER WIL KNO CHA STE) start 5–9. Default Ability mode is Player allocate (scores start unset). Recommended: assign the balanced array 5, 6, 6, 7, 7, 8, 8, 9. Custom: freely distribute 56 points (min 5, max 9, at most one 9). Random / Auto puts the three highs on the Way’s primaries.",
            "Allocate mode lets you place the array or spend the 56-point pool (live points remaining). Auto generate fills a legal spread only when clicked. Training feats raise one primary Ability +1 (cap 10).",
            "Hearts (health) = 10 + Vitality (+ Pengu Kin / feat bonuses; cap 35 later). Stamina starts at 3 (+ Toluna Kin / feat; cap 8 later). Hope 1. Armor from worn armor. Tests: d12 ≤ score (7 ≈ 58%). Zin often 3d6. Pre-Generated Champions skip chargen.",
        ],
    },
    "gotham": {
        "title": "How to roll (Gotham / Batman RPG)",
        "source": "generators/gotham.py — Custom generator",
        "lines": [
            "Characteristics STR, CON, DEX, INT, PER, WIL start at 8. Buy with points (not classic 3d6): Streets 14–18 points (cap 18); Shadows/Wonders 18–24 (cap 20). Costs: 10=1, 12=2, 14=3, 16=5, 18=10, 20=15.",
            "Each Disadvantage adds +2 buy points (max two). Profile Edges roll 2d20 and keep the preferred die. Level 1 HP = max Hit Die + CON MOD.",
            "Premade Gotham sheets use printed numbers — no roll step. Use Custom generator to buy characteristics.",
        ],
    },
    "mork_borg": {
        "title": "How to roll (Mörk Borg)",
        "source": "generators/mork_borg.py",
        "lines": [
            "Abilities Strength, Agility, Presence, Toughness: 3d6 + class mod → −3…+3. Classless: 4d6 drop lowest on two abilities; d2 Omens.",
            "HP = Toughness + class Hit Die (some classes use absolute dice, e.g. Wasted Wizard 5d6). Silver expressions like 2d6×10 per class.",
            "Mushroom Eater: Presence on 2d6 (not 3d6). Name me table is d6×d8. Tests: d20 ± ability vs DR.",
        ],
    },
    "mork_dod": {
        "title": "How to roll (Mörk Död)",
        "source": "generators/mork_dod.py — Chrac.pdf",
        "lines": [
            "Abilities: 3d6 → −3…+3, then apply the class’s listed roll adjustments (e.g. 3d6+1 Toughness, 3d6−2 Agility).",
            "HP = Toughness + class die + 6. Name formula uses 3d20 when Name is blank; nickname and starting equipment from Character Creation.",
            "Class features may add further dice (healing, summons) — see the class sheet text after generate.",
        ],
    },
    "marvel": {
        "title": "How to roll (Marvel Multiverse RPG)",
        "source": "generators/marvel.py",
        "lines": [
            "No ability dice. Allocate MARVEL ability points by Rank: 5 / 10 / 15 / 20 / 25 / 30 for ranks 1–6. Cap = rank+3; floor −3.",
            "Power picks = 4× rank, plus thematic bonus if you stay in fewer non-basic sets than your rank. Extra traits = rank. Origin-listed powers first.",
            "Premade Multiverse sheets use printed profiles — skip point allocate. Karma = rank; Initiative = Vigilance.",
        ],
    },
    "miami86": {
        "title": "How to roll (Miami 86)",
        "source": "generators/miami86.py",
        "lines": [
            "Abilities STR, DEX, WIL: roll 3d6 each in order. Optionally swap any two scores.",
            "Hit Protection = 1d6. Starting cash = 3d6+10 $. Background d20 (+ starter pack). Kid backgrounds age 18; others 20–80.",
            "Name styles and trait tables are separate rolls/picks — leave on Random to roll.",
        ],
    },
    "mothership": {
        "title": "How to roll (Mothership)",
        "source": "generators/mothership_chargen.py — How to Make a Character",
        "lines": [
            "Stats (Strength, Speed, Intellect, Combat): each 2d10+25. Saves (Sanity, Fear, Body, Armor): each 2d10+10. Health = d10+10. Then apply class ± mods.",
            "Skills: take class trained/expert/master lists, then the class bonus path (e.g. 1 Expert or 2 Trained). Allocate picks only from legal pools; Auto generate fills them.",
            "Credits: with Starting Loadout 2d10×10cr; forgo loadout (piecemeal) 2d10×100cr. Patches/Trinkets d100. Psychic Potential (some classes) 2d10+10; abilities = tens digit.",
        ],
    },
    "vaesen": {
        "title": "How to roll (Vaesen)",
        "source": "generators/vaesen.py",
        "lines": [
            "No attribute dice. Attributes Physique, Precision, Logic, Empathy start at 2; spend so key attribute = 4, exactly two others = 3, one remains 2 (total 12).",
            "Skills: key skill = 2; pick three other skills at 1 (total skill points 5). Allocate locks the key and asks for the three picks.",
            "Archetype tables (Motivation, Trauma, Dark Secret, Talent, gear) are separate Random/pick lists — not dice pools for attributes.",
        ],
    },
    "vaesen_lifepath": {
        "title": "How to roll (Vaesen Life Path)",
        "source": "generators/vaesen_lifepath.py — Alternative Character Creation",
        "lines": [
            "No attribute dice. Upbringing sets starting attributes/skills; profession maps to an archetype key attribute/skill.",
            "Age: Young 1 life event; Middle-Aged 2 events and −1 to one attribute; Old 3 events and −1 to two attributes (not below 1).",
            "Then move one attribute point (donor >2) toward the key attribute (cap 5). Add +2 skill points (key skill favored). Finishers (Motivation, Trauma, Dark Secret, Talent) use d3/choose from the archetype.",
        ],
    },
    "walking_dead": {
        "title": "How to roll (The Walking Dead Universe)",
        "source": "generators/walking_dead.py",
        "lines": [
            "No attribute dice. Spend 13 attribute points (min 2, max 4, key attribute up to 5).",
            "Skills: spend 12 points (max 2, key skill up to 3; key skill at least 1). Health starts at 3.",
            "Issue / Drive / Talent / Relationship / gear are class-table picks or Random — not attribute dice. Haven is None/Nomad or a starter haven.",
        ],
    },
    "yokai": {
        "title": "How to roll (Yōkai!)",
        "source": "generators/yokai.py — Yokai.pdf QSG",
        "lines": [
            "No attribute dice in this generator. Attributes start at base 25 + species modifiers from the Quick Start (mods only listed).",
            "Form Points (Health) ≈ Physical Resistance + Strength÷2 + 0–6. Fear reserve ≈ Arcane÷2 + 2–6 (minimums enforced in code).",
            "Species, Region, Clan, weapons, and Arcane Powers are table picks/Random — not rolled attributes.",
        ],
    },
    "living_dead": {
        "title": "How to roll (Return of the Living Dead)",
        "source": "generators/rotld.py — Everyday Heroes",
        "lines": [
            "Abilities: Standard Array 15, 14, 13, 12, 10, 8 assigned to the six stats, or roll 4d6 drop lowest six times and assign.",
            "Then apply background and profession ability score increases (ASI) from the chosen packages.",
            "Origin gates some classes (Rageful Dead / Fresh Meat / Worm Food need Living Dead). Level selects starting talents.",
        ],
    },
    "psycho_killa": {
        "title": "How to roll (Psycho-Killa)",
        "source": "generators/psycho_killa.py",
        "lines": [
            "No attribute dice in this generator. Ability, Background, Alias, Lair, Relationship, Degeneration, and Theme are chosen from PDF tables (or Random).",
            "Fixed starts: Torment ×1, SAN 50, Willpower 10, Breaking Point 40, Bond 8 on the Relationship. Violence/Helplessness adaptations start 0/3.",
            "Play tests use 1d6 Control and d100 SAN/situation rolls in play — not for chargen attributes.",
        ],
    },
    "cthulhu_dreamt": {
        "title": "How to roll (Cthulhu Dreamt)",
        "source": "Roles.pdf (Guard / Caretaker / Forager / Cook) + Specialty PDFs",
        "lines": [
            "Pick a Journey Role first (Roles.pdf): Guard, Caretaker, Forager, or Cook. Journey Tasks use a Standard Roll at TN 7 + the Journey Modifier — Critical / Success / Failure outcomes stamp onto the sheet. Any Specialty may sit under any Role.",
            "Under that Role, pick a Specialty (or Auto generate / Random). Fourteen Specialty sheets: Athlete, Communicator, Cryptographer, Engineer, Experiment, Hunter, Medic, Mercenary, Navigator, Occultist, Scholar, Skeptic, Survivalist, Wrecker. Starting Attributes, Limits, Carrying Capacity, Tier 1 skills, and equipment/proficiency rules come from that sheet. Specialty TV starts at 1. Survivalist Wild Nature adds TV to both Limits.",
            "Optional creation notes: weapon proficiency picks (when the Specialty says “any weapon category”) and Scholar field of study. Tier 2 needs ~20+ total max AP; Tier 3 ~22+. Auto generate rolls a Role and Specialty together and submits immediately.",
            "In play: Facilitator sets a Target Number; the player rolls 1d12. Equal or higher succeeds. Spending Attribute Points can push a roll and may raise Physical or Mental Stress toward a Limit. PLAYERS ROLL ALL DICE — Gemini asks and waits.",
        ],
    },
}


def get(game_key: str) -> dict[str, Any] | None:
    return INSTRUCTIONS.get((game_key or "").strip().lower())


def public_catalog() -> dict[str, dict[str, Any]]:
    """Template-safe copy of all instructions."""
    return {k: dict(v) for k, v in INSTRUCTIONS.items()}
