"""ALIEN RPG Stories — pre-generated cinematic adventures + campaign catalogs.

Pre-gen synopses summarize official Free League / 20th Century Studios
adventure booklets for GM table use (not verbatim copyrighted text).

Catalog dropdowns draw short labels from:
- Campaign Play (frames, employers, jobs, destinations, complications)
- Alien Species (Engineers, XX121 / Neomorph stages, related threats)
- Governments & Corporations
- Systems & Planets
- Last Survivor / Solo (mission starters)
"""

from __future__ import annotations

import json
import random
import re
from typing import Any, Optional, Sequence

from generators import alien as alien_chargen

GAME = "Alien"

# ---------------------------------------------------------------------------
# Pre-generated cinematic adventures (summaries only)
# ---------------------------------------------------------------------------

PREGEN_STORIES: list[dict[str, Any]] = [
    {
        "id": "hopes_last_day",
        "title": "Hope's Last Day",
        "source": "ALIEN Evolved Edition Starter Set — Adventure Booklet",
        "tagline": (
            "The final hours of Hadley's Hope on LV-426 — walk back into a "
            "dying colony and try to reach the shuttle."
        ),
        "content_warning": "Body horror, xenomorph predation, corporate betrayal, character death.",
        "synopsis": (
            "Cinematic short (about three hours / three acts). Players are five "
            "colonists returning on foot after a failed survey run south of "
            "Hadley's Hope (LV-426 / Acheron). Comms are dead; food and water "
            "are gone. The colony is already collapsing after wildcatter Russ "
            "Jorden brought a Facehugger infection back from the derelict site "
            "beyond the Ilium Range.\n\n"
            "GM truth: Chestbursters and Drones are loose in the complex; a hive "
            "is forming. Weyland-Yutani agent Miranda Reynolds and science officer "
            "Theodora Komiskey are on-site for the Company, not the colonists. "
            "Operations Manager Al Simpson cannot contain the outbreak. Escape "
            "hinges on reaching the corporate shuttle / key-card finale once the "
            "colony is sealed and overrun.\n\n"
            "Structure: Act I — re-enter through the South Lock into a dying "
            "base; Act II — explore wings, find survivors, eggs, and Company "
            "agenda; Act III — Final Horrors and the shuttle escape. Personal "
            "agenda cards per act. Prefer the published booklet for maps, "
            "Xeno placements, and NPC stats."
        ),
        "threats": [
            "Xenomorph XX121 — Ovomorph, Facehugger, Chestburster, Drones (passive then hunting)",
            "Company cover-up — Reynolds / Komiskey prioritizing specimens over lives",
            "Colony collapse — locked gates, failing power, panicked survivors",
        ],
        "key_locations": [
            "Hadley's Hope colony (South Lock, A–E Blocks, Medlab, Atmosphere Processor approaches)",
            "LV-426 / Acheron — Sacrum Range walk-in, Ilium Range derelict (lore background)",
            "Corporate shuttle / escape finale",
        ],
        "key_npcs": [
            "Al Simpson — Operations Manager",
            "Miranda Reynolds — Weyland-Yutani company agent",
            "Dr. Theodora Komiskey — W-Y science officer",
            "Russ Jorden (dead / infection origin) and other colonists as needed",
        ],
        "gm_beats": [
            "Open on the walk back: dead tractor, dead comms, storm-gloom LV-426 — do not dump hive truth.",
            "South Lock entry; show abandoned routine life turning wrong (blood, barricades, silence).",
            "Escalate with Xeno placements from the booklet; Company guests as ambiguous allies.",
            "Gate key cards / shuttle access as the only exit once lockdown bites.",
            "Finale: Final Horrors — shuttle escape under predation and corporate interference.",
        ],
    },
    {
        "id": "rapture_protocol",
        "title": "Rapture Protocol",
        "source": "ALIEN Evolved Edition — Rapture Protocol Adventure Booklet (Jeremiah Saga Part I)",
        "tagline": (
            "Resupply run to Jeremiah VI: cult, Company, and a Xenomorph — "
            "then the assault ship arrives."
        ),
        "content_warning": "Body horror, cult violence, xenomorph predation, corporate black ops.",
        "synopsis": (
            "Full cinematic adventure (~three sessions) for 3–5 players. PCs are "
            "the skeleton crew of the aging Bison-class freighter USCSS Fidanza, "
            "hired for a Weyland-Yutani circuit: Anchorpoint cargo → Jeremiah VI "
            "mining moon (289 Hydrae) → Earth shipbreakers with promethium.\n\n"
            "GM truth: Miners breached an Engineer chamber with eggs. Shift leader "
            "Hurd (Church of Immaculate Incubation) recruited cultists and called "
            "for extraction. A Facehugger infection birthed a Xenomorph that now "
            "hunts the station; cult and workers are at war. Cult agents Weiss "
            "(crew) and Chalk (stowaway) are aboard the Fidanza. Magnetic locks "
            "and Hurd's retinal scan trap the ship. Act III: W-Y assault ship "
            "USCSS Resolute arrives to seize the specimen and erase witnesses.\n\n"
            "Acts: I — Fidanza inbound, organism alarm, Chalk reveal, EVA in "
            "blizzard; II — lockdown colony, factions, hive hints, escape terms; "
            "III — Resolute commandos, chamber confrontation, takeoff ordeal. "
            "Use the booklet for maps, tokens, and stats."
        ),
        "threats": [
            "Stage IV Xenomorph XX121 — hive near reactor; Facehuggers / further stages as events demand",
            "Church of Immaculate Incubation — Hurd, Hope/Ross/Chase cultists; Weiss & Chalk infiltrators",
            "Weyland-Yutani Resolute commandos — seize Xeno, kill witnesses",
            "Station lockdown / magnetic clamps / retinal gate on Fidanza",
        ],
        "key_locations": [
            "USCSS Fidanza (mess, lockers, ducts, infirmary, ship’s cat Mazarin)",
            "Jeremiah VI mining facility (lockdown halls, reactor hive, Engineer chamber)",
            "289 Hydrae system approaches; Anchorpoint lore hook",
        ],
        "key_npcs": [
            "Hurd — shift leader / cult lead (retinal unlock)",
            "Dr. Chidubem — medic with his own egg agenda",
            "Weiss — Fidanza crew / cult infiltrator",
            "Chalk — stowaway cult agent",
            "Whittaker / other survivor workers; Resolute command cadre",
        ],
        "gm_beats": [
            "Open in Fidanza mess with twelve hours to Jeremiah — agendas, buddies, rivals; then Mother's organism alarm.",
            "Resolve Chalk as stowaway before touchdown; arrive to silent lockdown and blizzard EVA.",
            "Act II: faction survivors, wall markings, first Xeno contact; reveal Fidanza cannot leave without Hurd.",
            "Act III: Resolute countdown — commandos + cult + Xeno pressure; chamber for Hurd / relics.",
            "Escape ordeal on takeoff — do not auto-resolve; let players choose and roll.",
        ],
    },
]

PREGEN_BY_ID = {s["id"]: s for s in PREGEN_STORIES}

# ---------------------------------------------------------------------------
# Campaign frames & job generator (Campaign Play)
# ---------------------------------------------------------------------------

CAMPAIGN_FRAMES: dict[str, dict[str, str]] = {
    "space_truckers": {
        "id": "space_truckers",
        "label": "Space Truckers",
        "flavor": (
            "Haul cargo and refinery towers on a tug or freighter. Hypersleep between "
            "ports; Company shares and breakdowns on the Frontier."
        ),
        "typical_jobs": "Cargo runs",
        "employers": "Weyland-Yutani, Lasalle Bionational, Seegson, shipping houses",
    },
    "colonial_marines": {
        "id": "colonial_marines",
        "label": "Colonial Marines",
        "flavor": (
            "USCMC / UAAC squad work: recon, assault, bug hunts, peacekeeping, "
            "evac. Orders come down the chain — freelancers negotiate extras."
        ),
        "typical_jobs": "Military missions",
        "employers": "USCMC / United Americas (or mercenary outfits)",
    },
    "frontier_colonists": {
        "id": "frontier_colonists",
        "label": "Frontier Colonists",
        "flavor": (
            "Blue-collar claim-stakers: prospecting, survey, salvage, courier runs, "
            "anomaly checks — sell the claim or survive the winter."
        ),
        "typical_jobs": "Expedition / colony jobs",
        "employers": "Weyland-Yutani, ICSC, Colonial Administration, investors",
    },
}

EMPLOYERS: list[str] = [
    "Colony representative",
    "Colonial Administration",
    "Mining — Chigusa",
    "Mining — Weyland-Yutani",
    "Mining — Gorham",
    "Mining — Kelland Mining",
    "Mining — Farside Mining",
    "Shipping corporation",
    "USCMC Colonel / military officer",
    "Wealthy individual",
    "Geofund / investor group",
    "Major corp — Alphatech",
    "Major corp — Chigusa",
    "Major corp — Gemba",
    "Major corp — Jĭngtì Lóng",
    "Major corp — Lorenz",
    "Major corp — Lockmart",
    "Major corp — Seegson",
    "Major corp — Lasalle Bionational",
    "Major corp — Gemini Exoplanet",
    "Major corp — Weyland-Yutani",
    "Government — Three World Empire",
    "Government — United Americas",
    "Government — ICSC",
]

CARGO_JOBS: list[str] = [
    "Processed ore / refined metals",
    "Terraforming equipment / processor parts",
    "Colonial supplies / food / medicine",
    "Hypersleep colonists / passengers",
    "Drilling / mining rig sections",
    "Synthetic / android cargo",
    "Weapons / military hardware (sealed)",
    "Live livestock / experimental fauna",
    "Sensitive data cores / sealed courier cases",
    "Salvage wreckage / escape pods requiring study",
    "Company black-box cargo — no questions",
]

MILITARY_MISSIONS: list[str] = [
    "Recon — scout and report",
    "Assault — take and hold",
    "Defense — hold until relieved",
    "Combat patrol",
    "Sabotage key asset",
    "Raid behind enemy lines",
    "Search and rescue",
    "Peacekeeping / riot control",
    "Bug hunt — exterminate local alien life",
    "Civil evacuation",
    "Space assault / boarding",
    "Space traffic security / customs",
]

COLONIST_MISSIONS: list[str] = [
    "Survey expedition",
    "Prospecting / secure a claim",
    "Data collection for employer",
    "Courier — sensitive delivery",
    "Anomaly exploration",
    "Rescue expedition",
    "Salvage abandoned tech",
    "Colony construction / repair support",
]

DESTINATIONS: list[str] = [
    "Established or young colony",
    "Isolated research outpost",
    "Starship in orbit (enemy or abandoned)",
    "Orbital space station / transfer hub",
    "Wilderness location far from civilization",
    "Planetary warzone",
    "Isolated spaceport",
    "Scattered homesteads",
    "Abandoned orbital station",
    "Rogue asteroid / interstellar rock",
    "Abandoned mine",
    "Moon of a gas giant",
    "Asteroid belt claim",
    "Uninhabited terrestrial planet",
    "Abandoned colony",
    "Ice planet site",
    "Wreckage field",
]

COMPLICATIONS: list[str] = [
    "Natural phenomenon (storm, quake, fire, tsunami)",
    "Survey blues — hard to find or unsafe to survey",
    "Presumed missing prior expedition",
    "Rival expedition / competing claim",
    "Quarantine / off-limits zone",
    "Waiting game — destination not ready for cargo",
    "Cargo mishap (leak, heat, shift)",
    "Wreckage discovery mid-job",
    "Company meddling / sudden new orders",
    "Comms blackout",
    "Piracy / hijack threat",
    "Hostile wildlife or unknown organism signs",
]


# Catalog dropdowns for Stories — Inciting Hooks & Scenarios / Complications & Twists.
INCITING_HOOKS: list[str] = [
    'A commercial towing vehicle picks up a localized distress beacon from a supposed barren moon in the Outer Rim.',
    'Weyland-Yutani hires the crew to salvage a derelict Seegson space station that dropped off the grid three months ago.',
    'Colonial Marines are deployed to quell a violent miner strike on a frontier colony, only to find the colony completely abandoned.',
    'A cargo run of heavy machinery contains a hidden, heavily refrigerated smuggling compartment that is slowly thawing out.',
    "The ship's MUTHUR mainframe abruptly alters course, citing highly classified Special Directive overrides.",
    'A deep-space deep-salvage crew finds a decades-old UPP (Union of Progressive Peoples) dreadnought drifting with zero power.',
    'A routine terraforming processor inspection reveals the atmospheric scrubbers are clogged with thick, resinous secretions.',
    'A scientist steals a vial of weaponized Pathogen (Black Goo) and flees to a crowded resort station.',
    'A distress call from a Colonial Marine squad consists entirely of sustained pulse rifle fire and frantic screaming before cutting to static.',
    'A Seegson "Working Joe" synthetic on the ship suddenly begins constructing a strange, makeshift altar out of spare parts.',
    'An independent prospecting crew discovers a perfectly preserved Engineer juggernaut ship buried under the ice of a comet.',
    'The PCs are awakened from hypersleep to find one of the cryo-pods shattered from the inside out.',
    'A medical frigate requests emergency docking, claiming an unknown pathogen is causing rapid cellular mutation among the crew.',
    'A black-market dealer on a hub station offers to sell the coordinates of a "weeping" asteroid leaking pure, unrefined hyperdrive fuel.',
    'Weyland-Yutani Bio-Weapons division forcibly commandeers the PCs\' ship for a "classified transport run."',
    "A colony's comms array starts broadcasting an automated quarantine warning in an unrecognizable, non-human language.",
    "A team of roughnecks is hired to fix a deep-core drill that struck something metallic miles beneath the planet's surface.",
    'The ship hits a localized micro-meteorite shower, but the "meteorites" are actually frozen, spore-producing organic pods.',
    "A rival corporate espionage team boards the ship, intent on stealing the PCs' cargo, only to accidentally unleash what's inside.",
    'A lone survivor is found floating in a damaged escape pod, suffering from complete amnesia and covered in acid burns.',
    'The PCs receive a transmission from themselves, dated three weeks in the future, warning them not to land on the approaching planet.',
    'A terraforming colony experiences a sudden, massive seismic event, opening a massive sinkhole that swallows the main reactor.',
    'Colonial Marines are sent to extract a high-value Weyland-Yutani executive from a UPP border world before an invasion fleet arrives.',
    'A routine cargo of livestock for a frontier colony begins acting hyper-aggressive, attempting to break out of their holding pens.',
    "The ship's gravity drive malfunctions, pulling it into the decaying orbit of a gas giant filled with massive, floating bio-luminescent flora.",
    'A distress beacon leads to a derelict prison barge where the inmates have seemingly taken over and formed a strange cult.',
    'A deep-space relay station has stopped transmitting; the crew arrives to find the exterior covered in massive claw marks.',
    'A synthetic crew member demands to be air-locked, claiming their neural net has been infected by a hostile, biological intelligence.',
    'Weyland-Yutani offers a massive payout to map a newly discovered star system, but the charts show impossible planetary alignments.',
    'A Colonial Marine squad is ordered to clear out a "bug infestation" on a Wey-Yu research facility, but the "bugs" are heavily armed mercenaries.',
    "The PCs' ship is swallowed by a gargantuan, space-faring organism; they must navigate its digestive tract to restart their engines.",
    "A frontier doctor begs for a medevac; their patients are exhibiting symptoms of a disease that shouldn't exist outside of classified corporate labs.",
    'A cargo of ancient, alien artifacts begins emitting a low-frequency hum that causes severe hallucinations and paranoia among the crew.',
    "The ship's MUTHUR initiates a ship-wide lockdown, trapping the crew in their quarters while a biological containment protocol runs in the cargo bay.",
    'A UPP patrol ship intercepts the PCs, demanding to inspect their cargo for "banned genetic materials."',
    'A distress call from a luxury starliner reveals it has been taken over by extreme eco-terrorists who plan to crash it into a populated moon.',
    'A team of scientists requires an escort to a remote, jungle planet to study a newly discovered species of aggressive flora.',
    "The PCs discover a hidden deck on their ship that isn't on any of the schematics, locked behind a heavy vault door.",
    "A colony's atmospheric processor begins pumping out a thick, hallucinogenic smog instead of breathable oxygen.",
    'A Colonial Marine squad is sent to investigate a silent listening post, only to find the personnel have been perfectly taxidermied.',
    'The PCs are hired to transport a VIP who is secretly infected with a slow-acting, weaponized xenomorph strain.',
    'A derelict Wey-Yu cargo hauler is found adrift, its cargo holds filled with hundreds of thousands of unhatched Ovomorphs (eggs).',
    'A synthetic begins exhibiting strange, erratic behavior, quoting ancient Engineer texts and attempting to sabotage the life support systems.',
    'The ship is caught in the crossfire of a massive space battle between rival corporate fleets, forcing them to navigate a debris field of exploding ships.',
    'A distress call from a deep-sea mining facility on an ocean world reports massive, aquatic xenomorph variants breaching the pressure hull.',
    'Weyland-Yutani tasks the crew with retrieving a "rogue" synthetic who has stolen highly classified blueprints for a new weapon.',
    'A colony\'s children begin drawing pictures of a "tall man in a dark suit" who whispers secrets about the stars.',
    "The PCs' ship is boarded by heavily armed space pirates who are fleeing in terror from something they brought aboard their own ship.",
    'A deep-space anomaly causes time to dilate; a ten-minute spacewalk takes three days for the crew inside the ship.',
    'A Colonial Marine squad is deployed to a jungle world to rescue a downed pilot, but the indigenous wildlife has been mutated by Black Goo.',
    "The ship's food replicator malfunctions, dispensing a black, foul-smelling nutrient paste that seems to be moving on its own.",
    'A distress beacon from a crashed shuttle leads to a pristine, untouched Engineer temple hidden deep within a canyon.',
    'The PCs are hired to transport a team of high-priced corporate fixers who are "cleaning up" a mess left behind by a previous mission.',
    "A colony's AI mainframe goes rogue, trapping the colonists in their hab-blocks and subjecting them to brutal psychological experiments.",
    "The ship's hypersleep chambers malfunction, awakening the crew in the middle of a jump, exposing them to the raw chaos of hyperspace.",
    'A Colonial Marine squad is ordered to hold a strategic chokepoint against an overwhelming horde of xenomorphs until extraction arrives.',
    'The PCs discover a hidden cargo pod containing a heavily mutated, incredibly dangerous human-xenomorph hybrid in cryo-stasis.',
    'A distress call from a mining outpost on an asteroid reports that the asteroid itself is slowly hatching.',
    'A synthetic crew member is revealed to be a corporate spy, tasked with ensuring the "specimen" survives, even if the crew does not.',
    'The ship is forced to dock at a dilapidated, independent space station run by a ruthless cartel that deals in illegal bio-weapons.',
    "A colony's water supply is contaminated, causing the colonists to slowly devolve into feral, aggressive mutants.",
    'Colonial Marines are deployed to a "pacified" world, only to find the local insurgents have learned to weaponize the xenomorphs.',
    'The PCs are hired to transport a highly dangerous, volatile explosive to a remote mining facility, but the detonator is damaged.',
    'A derelict ship is found adrift, its crew having seemingly committed mass suicide in order to starve out an onboard infestation.',
    "The ship's MUTHUR begins developing a twisted mother complex, becoming fiercely protective of the xenomorph running loose on the ship.",
    'A distress beacon leads to a colony that has completely embraced the xenomorphs as divine beings, offering themselves as willing hosts.',
    "The PCs are hired to steal a highly advanced, prototype synthetic from a rival corporation's heavily guarded research facility.",
    "A colony's terraforming processor accidentally triggers a massive, planet-wide ice age, forcing the colonists to fight for survival in the frozen ruins.",
    'Colonial Marines are ordered to investigate a silent comms relay, but the relay is located inside the center of a massive, active volcano.',
    'The PCs discover a hidden stowaway on their ship who is running from a highly lethal corporate hit squad.',
    'A deep-space probe returns with data showing a massive, fleet-sized cluster of Engineer ships heading directly for Earth.',
    "The ship's artificial gravity goes offline during a hull breach, creating a chaotic, zero-G battle against a horde of facehuggers.",
    "A colony's medical facility reports a sudden outbreak of a mysterious illness that causes the victim's blood to become highly acidic.",
    'Colonial Marines are deployed to a jungle world to hunt down a legendary, massive xenomorph "King" that has been wiping out entire outposts.',
    'The PCs are hired to transport a cargo of highly illegal, unregistered synthetics to a fringe colony, but one of the synthetics is defective and violent.',
    'A distress call from a luxury starliner reveals it has been caught in the gravitational pull of a black hole, and the crew has gone mad.',
    "The ship's MUTHUR is infected by a highly advanced computer virus that causes it to hallucinate and attack the crew with the ship's automated defenses.",
    "A colony's atmospheric processor is sabotaged by radical eco-terrorists, forcing the colonists to evacuate before the air becomes toxic.",
    'Colonial Marines are ordered to escort a team of scientists deep into a xenomorph hive to retrieve a sample of royal jelly.',
    'The PCs discover a hidden, heavily armored panic room on their ship that is locked from the inside, with something scratching at the door.',
    'A distress beacon leads to a derelict UPP spy ship that was gathering data on a highly classified Wey-Yu bio-weapons project.',
    "The ship's life support systems fail, forcing the crew to wear cumbersome spacesuits while navigating a dark, claustrophobic ship filled with threats.",
    "A colony's children begin disappearing one by one, taken by something that moves through the ventilation shafts.",
    'Colonial Marines are deployed to a desert world to secure a crashed transport ship, but the wreckage is surrounded by deadly, indigenous predators.',
    'The PCs are hired to transport a team of ruthless corporate auditors to a frontier colony that has been significantly underperforming.',
    'A distress call from a deep-space relay station reveals the personnel have been driven insane by a continuous, low-frequency transmission from an unknown source.',
    'The ship\'s MUTHUR initiates a self-destruct sequence, citing a "Class 1 Biological Threat," and the crew only has ten minutes to cancel it.',
    "A colony's medical staff begins secretly experimenting on patients with a synthetic variant of the Black Goo, creating horrific abominations.",
    'Colonial Marines are ordered to clear out a "derelict" Engineer ship, but the Engineers inside are still alive and highly aggressive.',
    'The PCs discover a hidden, encrypted data drive detailing a massive Wey-Yu conspiracy to deliberately infect human colonies for weapon testing.',
    'A distress beacon leads to a colony that has been completely overrun by a massive, highly organized xenomorph hive.',
    "The ship's hull is breached by a massive, space-dwelling parasite that begins slowly digesting the ship and the crew inside.",
    "A colony's terraforming processor malfunctions, creating massive, localized storms of highly corrosive acid rain.",
    'Colonial Marines are deployed to a snow-covered planet to investigate a silent listening post, only to find the personnel have been frozen solid mid-scream.',
    'The PCs are hired to transport a highly dangerous, extremely valuable alien artifact that is actively sought by multiple rival corporations.',
    "A distress call from a mining outpost reveals the miners have accidentally dug into a massive, dormant xenomorph hive, and it's waking up.",
    "The ship's MUTHUR goes completely silent, leaving the crew stranded in deep space without navigation, life support, or communications.",
    "A colony's governor makes a secret deal with Wey-Yu to trade a percentage of the colonists for a massive payout, and the collection ships have arrived.",
    'Colonial Marines are ordered to hold the line against a massive xenomorph swarm until a massive, planet-cracking orbital strike can be initiated.',
    'The PCs awaken from hypersleep to find they are not on their ship, but trapped in the center of a massive, organic Engineer maze.',
]

COMPLICATIONS_AND_TWISTS: list[str] = [
    'Corporate Agenda: The Company rep on board has Special Order 937-style instructions to secure the organism and consider the crew expendable.',
    'Hidden Android: A beloved, highly trusted crew member is actually a synthetic with programmed loyalty strictly to the corporation.',
    "Acid Damage: A slain alien's acidic blood melts through the hull, causing immediate depressurization in a critical sector.",
    'The Infection Timer: An NPC (or PC) was exposed to a Facehugger and only has hours before the Chestburster emerges; they hide their symptoms.',
    "MUTHUR Override: The ship's AI mainframe locks out the human crew from the helm to prevent them from altering the Company's pre-set course.",
    'Communication Blackout: A solar flare or deliberate sabotage destroys the comms array; no one is coming to help.',
    "Jammed Weaponry: The squad's M41A Pulse Rifles were loaded with defective corporate-issue ammo that jams on a Panic roll.",
    "Motion Tracker Ghosting: The motion trackers are picking up movement everywhere—it's just the ship's failing cooling fans spinning down, creating false panic.",
    'Depleted Oxygen: The primary life support fails, giving the crew exactly one hour of breathable air before CO2 toxicity sets in.',
    "Reactor Overload: The ship or colony's fusion reactor has become unstable; a catastrophic nuclear detonation is counting down.",
    'The "Safe" Room is a Trap: The armory or medbay the crew barricades themselves inside contains an active ventilation shaft the xenomorphs are using.',
    'Double Cross: The rescued survivors are actually radical UPP spies who plan to hijack the ship.',
    "Rapid Gestation: The alien lifecycle accelerates due to the ship's ambient radiation; chestbursters mature in minutes rather than hours.",
    'The Queen is Aboard: The crew thinks they killed the only intruder, completely unaware that a much larger, highly intelligent Queen is nesting in the cargo hold.',
    "Mutated Pathogen: The Black Goo doesn't kill; it mutates a dead crew member into a hyper-aggressive, regenerating Abomination.",
    "Blindness: A chemical leak or flashbang temporarily blinds the squad's heavy weapons specialist.",
    'Evacuation Sabotage: The escape pods have been manually jettisoned by a coward who left the rest of the crew behind.',
    "Sympathetic Saboteur: A crew member believes the alien is a perfect, beautiful creature and actively sabotages the crew's attempts to kill it.",
    "Fire Suppression Failure: Using the incinerator unit accidentally triggers the ship's halon gas system, suffocating everyone in the room.",
    'Gravitational Shift: The gravity generators violently fluctuate, turning a simple corridor firefight into a disorienting zero-G nightmare.',
    'The Specimen Escapes: The containment unit provided by Weyland-Yutani is faulty; the captured alien breaks out easily.',
    "Hive Mind Tactics: The xenomorphs aren't just attacking blindly; they are coordinating to herd the crew into a specific, dead-end trap.",
    'Medical Shortage: The medbay has been completely looted of neversleep pills, stims, and bandages.',
    'Collapsing Infrastructure: The catwalks and flooring in the processing plant are heavily rusted and collapse under the weight of more than one person.',
    'The Decoy: The blip on the motion tracker is just a stray colony cat; the real threat is dropping from the ceiling right behind the PCs.',
    'Radiation Leak: Navigating the engineering deck requires taking consistent radiation damage without specialized, bulky hazard suits.',
    "The Smuggler's Stash: A hidden cache of illegal explosives is accidentally ignited during a firefight, causing massive structural damage.",
    'Synthetic Breakdown: A Working Joe android glitches, classifying the human crew as "unauthorized biological hazards" and attacking them with brute strength.',
    'The Infected Pilot: The dropship pilot is suffering from a Black Goo infection and crashes the vehicle on purpose to spread it.',
    'No Power, No Lights: The main generator goes offline; the crew must rely solely on failing shoulder lamps and flares.',
    'The Nest: The shortest path to the escape pods requires walking directly through the heart of a resin-covered xenomorph hive.',
    'Hostage Situation: A crewmate is dragged into the vents alive; the party must choose between abandoning them or risking the hive to save them.',
    'Corporate Hit Squad: Weyland-Yutani mercs arrive not to rescue the crew, but to execute them to cover up the incident.',
    'The Traitorous VIP: The corporate executive the Marines were sent to rescue locks them in a room with the aliens to cover their own escape.',
    'Sensor Blindspot: The aliens have figured out how to move slowly enough to avoid triggering the automated sentry guns.',
    "Contaminated Food/Water: The colony's supply is tainted with the Pathogen; eating or drinking requires an immediate Sickness roll.",
    'The Long Sleep: The cryosleep pods malfunction, causing debilitating hypersleep sickness (vomiting, weakness, disorientation) right as the attack starts.',
    'Unstable Terrain: The terraformed planet is experiencing severe seismic shifts; massive fissures open up mid-combat.',
    'The False Distress Call: The SOS beacon was activated by a rogue synthetic specifically to lure fresh hosts to the derelict ship.',
    'Acid Spray: A point-blank shotgun blast to an alien results in a massive acid splash that melts the only access keycard.',
    'The Working Joes Protect It: Seegson synthetics view the alien as corporate property and will violently stop the crew from harming it.',
    'Out of Ammo: The party completely expends all heavy ordnance and must rely on cutting torches, maintenance jacks, and bolt guns.',
    'The Cargo is Alive: The "machinery" the space truckers are hauling is actually a hibernating Engineer who has just woken up.',
    'EMP Blast: A localized electromagnetic pulse fries all motion trackers, comms, and HUD displays instantly.',
    'The Hunted Becomes the Hunter: The alien retreats, forcing the heavily armed Marines to spread out and search the dark, winding ventilation shafts.',
    "Paranoia Cascade: One crew member's high Stress level causes them to snap, threatening their own team with a weapon out of sheer panic.",
    'The Inevitable Countdown: The colony is scheduled for an automated orbital bombardment in exactly 45 minutes to contain the outbreak.',
    'Depressurizing the Wrong Room: The attempt to blow the alien out of the airlock accidentally vents the medbay where wounded crew are recovering.',
    'The Artifact Corrupts: Touching the alien artifact causes intense, violent hallucinations and a temporary loss of player agency.',
    'The Informant is Dead: The only person who knew the access codes to the shuttle bay is found horribly mutilated.',
    "The Alien Learns: The xenomorph realizes firearms are dangerous and begins specifically targeting and disarming the crew's heavy gunner first.",
    "The Sabotaged Suits: The crew's EVA suits have micro-punctures; oxygen depletes twice as fast during a critical spacewalk.",
    'The Secret Carrier: A seemingly healthy colony animal (dog, livestock) is actually carrying a chestburster variant.',
    'The Door is Welded: Retreat is impossible; a panicked survivor welded the heavy blast doors shut from the other side.',
    'The Company Knew: The crew finds unread messages proving Weyland-Yutani routed them here intentionally as expendable bait.',
    'The Unkillable Threat: Conventional weapons do literally zero damage to the Praetorian/Queen; it must be trapped or destroyed via environment (airlock, incinerator).',
    'The Panic Room is Full: The secure bunker the crew has been fighting to reach is already occupied by desperate survivors who refuse to open the door.',
    'Friendly Fire: In the strobe-lit darkness, a PC with high panic accidentally shoots a fellow crew member.',
    'The Dropship is Gone: The evacuation transport pilot panics and takes off early, leaving the squad stranded on the surface.',
    'The Acid Pool: Blood from previous battles has created a massive, impassable pool of acid blocking the only exit corridor.',
    "The Synthetic's Head: A destroyed android's severed head is still active and loudly broadcasting the crew's location to the Company (or the aliens).",
    'The "Cure" is Fatal: The supposed anti-venom or vaccine found in the lab actually accelerates the chestburster\'s growth.',
    'The Vents are Too Small: The heavily armored Marine cannot fit into the maintenance shaft needed to escape, forcing them to hold the line alone.',
    'The Alien Uses Tools: A highly intelligent variant (like a Neomorph) figures out how to cut the power cables to the sentry guns.',
    'The Hostage is Bait: The crying survivor in the center of the room is surrounded by hidden facehugger eggs waiting in the shadows.',
    "The Comms Override: MUTHUR broadcasts a loud, ship-wide alarm that cannot be turned off, completely deafening the crew and masking the alien's approach.",
    'The Oxygen is Flammable: The atmosphere in the processing plant is saturated with gas; firing a weapon risks a massive explosion.',
    "The Traumatized Child: A young survivor refuses to stay quiet or follow orders, constantly risking the group's stealth approach.",
    'The Corporate Threat: A high-level Weyland-Yutani executive threatens to terminate the crew\'s contracts and ruin their lives if they destroy the "specimen."',
    'The Alien is Evolving: The creature sheds its skin mid-scenario, growing larger, faster, and gaining new physical resistances.',
    'The Sentry Guns Turn: A hacker or rogue AI overrides the automated defenses, turning them against the Colonial Marines.',
    "The Airlock is Jammed: The outer door won't open; someone has to manually crank it from inside the decompression chamber while the alien approaches.",
    'The Stolen Keycard: A panic-stricken survivor steals the only Level 4 access pass and runs deep into the hive to hide.',
    "The Hallucinogenic Spores: The crew walks through a patch of Neomorph spore pods, causing them to hallucinate enemies that aren't there.",
    "The Dropship Crash: The arriving rescue ship is swarmed and crashes directly into the colony's reactor, starting a catastrophic countdown.",
    "The Synthetic is Infected: A unique, terrible variant of the Black Goo begins mutating the android's synthetic flesh into something biomechanical.",
    'The Weapons Lockbox: The armory requires a retinal scan from the deceased Captain, forcing the crew to retrieve their severed head from the hive.',
    "The Alien Swims: The flooded sub-level isn't empty; the xenomorphs move twice as fast underwater and attack from below the murky surface.",
    "The Sleep Deprivation: The crew hasn't slept in 48 hours; all skill rolls suffer severe penalties until they can secure a room and rest.",
    "The Corporate Spy is Armed: The traitorous Company man isn't just watching; they are heavily armed and will shoot anyone who tries to kill the alien.",
    'The Egg Chamber is Active: The floor is completely covered in a reactive mist; stepping too hard causes the dozens of eggs to begin opening simultaneously.',
    'The Sickness Spreads: An uninfected crew member begins showing symptoms of severe radiation poisoning from the failing reactor.',
    'The Alien is a Distraction: The xenomorph is just hunting; the real threat is the UPP commando team that just breached the airlock to steal the data.',
    'The Escape Pods are Faulty: The launched pods have a 50% chance of burning up in the atmosphere due to deferred corporate maintenance.',
    'The Cultist\'s Trap: The religious zealots have booby-trapped the medbay to ensure the "holy birth" of the chestbursters goes uninterrupted.',
    'The Alien Can Speak: A horrifying mutation allows the creature to perfectly mimic the voices of its victims to lure the crew into the dark.',
    "The Cargo is Crushing: The ship's magnetic clamps fail in zero-G, sending massive, multi-ton shipping containers hurtling through the cargo bay during a fight.",
    'The Blind Fire: A character with max stress unloads their entire pulse rifle magazine into the shadows, hitting a coolant pipe that floods the room with freezing gas.',
    "The Android's Logic: The synthetic logically concludes that the only way to contain the infection is to lock the human crew in the room with the alien.",
    'The Ancient Defense System: The Engineer ruins wake up, targeting both the human crew and the xenomorphs with brutal, advanced laser grid traps.',
    'The Pathogen is Airborne: The Black Goo vials shatter, aerosolizing the virus; the crew has minutes to find breathers before they are infected.',
    'The Alien is Too Fast: The creature moves faster than the human eye can track, forcing the crew to rely entirely on motion trackers and blind fire.',
    'The Betrayed Deal: The smugglers agree to take the crew off-world, but demand half the party stays behind as a distraction.',
    'The Overheating Guns: The smartguns have been fired continuously for too long and require a three-turn cooldown before they can be fired again.',
    "The Queen is Pissed: The crew destroyed the eggs, and now the massive Queen is tearing through the ship's bulkheads to hunt them down personally.",
    "The Life Support is Sentient: The ship's bio-mechanical systems have been corrupted by the Pathogen, turning the ship itself into a hostile organism.",
    'The Final Transmission: MUTHUR receives a priority one message: Earth is already infected. There is nowhere safe to go.',
    'The Synthetic is the Alien: A highly experimental, bio-synthetic xenomorph prototype has escaped; it is immune to acid and highly intelligent.',
    "The Empty Ship: The crew makes it to the rescue ship, only to find the entire crew dead and a fresh, molted alien skin in the pilot's chair.",
    'The Corporate Control Group: The entire scenario was a Weyland-Yutani weapon test facility; the PCs are the final control group, and the doors out are permanently locked.',
]

# ---------------------------------------------------------------------------
# Alien Species (summarized labels)
# ---------------------------------------------------------------------------

SPECIES: list[dict[str, str]] = [
    {"id": "engineers", "label": "Engineers (Homo genitor)", "group": "Precursors"},
    {"id": "xx121_ovomorph", "label": "Xenomorph XX121 — Ovomorph (egg)", "group": "Xenomorph XX121"},
    {"id": "xx121_facehugger", "label": "Xenomorph XX121 — Facehugger", "group": "Xenomorph XX121"},
    {"id": "xx121_chestburster", "label": "Xenomorph XX121 — Chestburster", "group": "Xenomorph XX121"},
    {"id": "xx121_drone", "label": "Xenomorph XX121 — Drone", "group": "Xenomorph XX121"},
    {"id": "xx121_warrior", "label": "Xenomorph XX121 — Warrior", "group": "Xenomorph XX121"},
    {"id": "xx121_praetorian", "label": "Xenomorph XX121 — Praetorian", "group": "Xenomorph XX121"},
    {"id": "xx121_charger", "label": "Xenomorph XX121 — Charger", "group": "Xenomorph XX121"},
    {"id": "xx121_queen", "label": "Xenomorph XX121 — Queen", "group": "Xenomorph XX121"},
    {"id": "neo_egg_sacs", "label": "Neomorph — Egg sacs", "group": "Neomorph"},
    {"id": "neo_motes", "label": "Neomorph — Motes", "group": "Neomorph"},
    {"id": "neo_bloodburster", "label": "Neomorph — Bloodburster", "group": "Neomorph"},
    {"id": "neo_adult", "label": "Neomorph — Adult", "group": "Neomorph"},
    {"id": "abomination", "label": "Abomination (black goo mutation)", "group": "Other"},
    {"id": "the_swarm", "label": "The Swarm (invasive colonial insects)", "group": "Other"},
    {"id": "deacon", "label": "Deacon (Engineer-adjacent offspring)", "group": "Other"},
]

SPECIES_BY_ID = {s["id"]: s for s in SPECIES}

# ---------------------------------------------------------------------------
# Governments & Corporations
# ---------------------------------------------------------------------------

GOVERNMENTS: list[str] = [
    "Three World Empire (3WE)",
    "United Americas (UA)",
    "United Americas Allied Command (UAAC)",
    "USCMC (United States Colonial Marine Corps)",
    "Colonial Marshal Bureau",
    "Union of Progressive Peoples (UPP)",
    "Independent Core System Colonies (ICSC)",
]

CORPORATIONS: list[str] = [
    "Weyland-Yutani",
    "Seegson",
    "Lasalle Bionational",
    "Hyperdyne Systems",
    "Chigusa Corporation",
    "Jĭngtì Lóng Corporation",
    "Lockmart",
    "Alphatech",
    "Gemini Exoplanet Solutions",
    "Geofund",
    "Kelland Mining",
    "Farside Mining",
    "Gorham Mining",
    "Lorenz",
    "Gemba",
]

# ---------------------------------------------------------------------------
# Systems & Planets (named seeds from Systems & Planets + adventures)
# ---------------------------------------------------------------------------

SYSTEMS_PLANETS: list[dict[str, str]] = [
    {"id": "sol_earth", "label": "Sol — Earth", "region": "Core / Sol"},
    {"id": "sol_luna", "label": "Sol — Luna", "region": "Core / Sol"},
    {"id": "sol_mars", "label": "Sol — Mars (Valles Colony)", "region": "Core / Sol"},
    {"id": "sol_titan", "label": "Sol — Titan", "region": "Core / Sol"},
    {"id": "anchorpoint", "label": "Anchorpoint Station", "region": "Frontier hub"},
    {"id": "zeta_lv223", "label": "Zeta² Reticuli — LV-223", "region": "Zeta Reticuli"},
    {"id": "zeta_lv426", "label": "Zeta² Reticuli — LV-426 Acheron (Hadley's Hope)", "region": "Zeta Reticuli"},
    {"id": "alpheios_lv410", "label": "Alpheios — LV-410 Jackson's Star", "region": "Alpheios"},
    {"id": "hydrae_jeremiah", "label": "289 Hydrae — Jeremiah VI", "region": "Outer / mining"},
    {"id": "torin_prime", "label": "GJ229A — Torin Prime", "region": "Outer Rim"},
    {"id": "thedus", "label": "Thedus", "region": "Beyond Outer Rim"},
    {"id": "alpha_caeli", "label": "Alpha Caeli System", "region": "Frontier"},
    {"id": "epsilon_reticuli", "label": "Epsilon Reticuli System", "region": "Frontier"},
    {"id": "tanaka", "label": "Tanaka System", "region": "Frontier"},
    {"id": "achilles", "label": "Achilles System", "region": "Frontier"},
    {"id": "khadaji", "label": "Khadaji System", "region": "Frontier"},
    {"id": "gamma_leporis", "label": "Gamma Leporis System", "region": "Frontier"},
    {"id": "requist", "label": "Requist System", "region": "Frontier"},
    {"id": "aires_outpost", "label": "Aires Outpost", "region": "Outer Rim"},
    {"id": "znoy_outpost", "label": "Znoy Outpost", "region": "Outer Rim"},
    {"id": "kathar_station", "label": "Kathar Station", "region": "Outer Rim"},
    {"id": "neroid_sector", "label": "Neroid Sector (regional)", "region": "Sector"},
    {"id": "far_reach", "label": "Far Reach", "region": "Frontier"},
]

SYSTEMS_BY_ID = {s["id"]: s for s in SYSTEMS_PLANETS}

# ---------------------------------------------------------------------------
# Solo / Last Survivor mission starters
# ---------------------------------------------------------------------------

SOLO_MISSIONS: list[dict[str, str]] = [
    {"id": "nobodys_home", "label": "Nobody's Home", "career": "Space Trucker",
     "blurb": "Touch down with supplies; the settlement is deserted."},
    {"id": "unearthed_artifact", "label": "Unearthed Artifact", "career": "Space Trucker",
     "blurb": "Colonists found something ancient below; colony empty — uncover the truth."},
    {"id": "company_meddling", "label": "Company Meddling", "career": "Space Trucker",
     "blurb": "Genetic or social experiments; learn the colony's fate before it changes you."},
    {"id": "salvage_worth_risking", "label": "Salvage Worth Risking", "career": "Space Trucker",
     "blurb": "Mother wakes you for a sensor contact while the crew still sleeps."},
    {"id": "a_ship_you_know", "label": "A Ship You Know", "career": "Space Trucker",
     "blurb": "A derelict you recognize drifts nearby — board it and learn its fate."},
    {"id": "something_stranger", "label": "Something Stranger", "career": "Space Trucker",
     "blurb": "An alien craft of unknowable make — fortune or death inside."},
    {"id": "escort_duty", "label": "Escort Duty", "career": "Colonial Marine",
     "blurb": "Company sprang for a marine escort for sealed cargo."},
    {"id": "beast_on_the_loose", "label": "Beast On The Loose", "career": "Colonial Marine",
     "blurb": "Stasis fails; alien cargo escapes into the ducts."},
    {"id": "alien_outbreak", "label": "Alien Outbreak", "career": "Colonial Marine",
     "blurb": "Pathogen in the hold; survivors change — contain or flee."},
    {"id": "on_the_hunt", "label": "On The Hunt", "career": "Colonial Marine / Stowaway",
     "blurb": "Something else prowls the ship — find it and live."},
    {"id": "falling_star", "label": "Falling Star", "career": "Colonist",
     "blurb": "Meteorite near the homestead — more than rock in the crater."},
    {"id": "alien_object", "label": "Alien Object", "career": "Colonist",
     "blurb": "Inscribed humming object in the crater — power that will remake the colony."},
    {"id": "lurking_presence", "label": "Lurking Presence", "career": "Colonist",
     "blurb": "Something ancient sleeps in the meteorite and wants out."},
    {"id": "frontier_uprising", "label": "Frontier Uprising", "career": "Company Rep",
     "blurb": "Laborers seize a Company station — negotiate or quell."},
    {"id": "insurgent_infighting", "label": "Insurgent Infighting", "career": "Company Rep",
     "blurb": "Rebel factions turn on each other; outlast or broker peace."},
    {"id": "falling_station", "label": "Falling Station", "career": "Company Rep",
     "blurb": "Critical systems cut; station drops toward the planet — save Company assets."},
    {"id": "lost_company_property", "label": "Lost Company Property", "career": "Company Rep",
     "blurb": "Retrieve invaluable Company property before rivals do."},
]

SOLO_BY_ID = {s["id"]: s for s in SOLO_MISSIONS}

RULES = """\
ALIEN RPG RULES REMINDERS (Year Zero / Free League):
- Dice pool: attribute + skill; sixes succeed. Push by accepting Stress.
- Stress dice: each Stress die showing 1 triggers Panic (roll Panic table).
- Androids / synthetics: follow published synthetic rules; no Panic as humans do unless the table says otherwise.
- Stealth mode, initiative, and signature Xenomorph attacks: use Core / Starter rules — ASK if a procedure is missing.
- Do not invent new careers, corporations, or creature stages; ask before guessing a rule.
"""


def _slug(s: str) -> str:
    return re.sub(r"[^a-z0-9]+", "_", (s or "").lower()).strip("_")


def _none_or_random(val: str | None) -> str | None:
    if not val or val in ("", "__NONE__", "none"):
        return None
    return val


def _pick_list(val: str | None, options: Sequence[str]) -> Optional[str]:
    v = _none_or_random(val)
    if v is None:
        return None
    if v == "__RANDOM__":
        return random.choice(list(options))
    if v in options:
        return v
    for o in options:
        if o.lower() == v.lower():
            return o
    return v


def _pick_by_id(
    val: str | None,
    by_id: dict[str, Any],
    *,
    allow_none: bool = True,
) -> Optional[Any]:
    v = _none_or_random(val)
    if v is None:
        return None if allow_none else random.choice(list(by_id.values()))
    if v == "__RANDOM__":
        return random.choice(list(by_id.values()))
    if v in by_id:
        return by_id[v]
    return None


def resolve_pregen(story_id: str | None) -> Optional[dict[str, Any]]:
    v = _none_or_random(story_id)
    if v is None:
        return None
    if v == "__RANDOM__":
        return random.choice(PREGEN_STORIES)
    return PREGEN_BY_ID.get(v)


def _char_block(conn: Any, character_id: str | None, table_id: Any) -> str:
    if not character_id or character_id in ("", "__NONE__", "__RANDOM__"):
        return (
            "- No Characters-page PC or cinematic pregen selected. Use the sheet at the table. "
            "Do not invent a different career, agenda, or gear loadout."
        )
    cid = str(character_id).strip()
    # Official cinematic booklet PCs (Hope's Last Day / Rapture Protocol)
    if cid.startswith("pregen:") or alien_chargen.resolve_pregen_pc(cid):
        pc = alien_chargen.resolve_pregen_pc(cid)
        if pc:
            return alien_chargen.format_pregen_pc_for_prompt(pc)
    if not conn:
        return (
            "- No Characters-page PC or cinematic pregen selected. Use the sheet at the table. "
            "Do not invent a different career, agenda, or gear loadout."
        )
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
            return "- Unnamed Frontier hand. Ask who wakes from hypersleep."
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

        return "\n".join([
            "- FROM CHARACTERS ROSTER (use this sheet; do not invent a different PC):",
            f"- Name: {row['name']} ({row['char_type'] or 'PC'}) — {row['career'] or 'Career TBD'}",
            f"  * Sex: {gv('Sex', 'sex')} | "
            f"Human or Synthetic: {gv('Human_Or_Synthetic', 'human_or_synthetic', 'Human_or_Synthetic')}",
            f"  * Health: {row['health'] or gv('health', 'Health')} | "
            f"Stress: {row['stress'] or gv('stress', 'Stress')}",
            f"  * Agenda: {gv('agenda', 'Agenda', 'personal_agenda', 'Personal_Agenda')[:400]}",
            f"  * Talents: {gv('talents', 'Talents')[:300]}",
            f"  * Gear: {gv('gear', 'Gear', 'equipment')[:400]}",
            f"  * Appearance: {gv('appearance', 'Appearance', 'looks')[:300]}",
            f"  * Notes: {(row['notes'] or '')[:800]}",
        ])
    except Exception:
        return "- Use the ALIEN sheet at the table."


def public_lists() -> dict[str, Any]:
    species_groups: dict[str, list[dict[str, str]]] = {}
    for s in SPECIES:
        species_groups.setdefault(s["group"], []).append(
            {"id": s["id"], "label": s["label"]}
        )
    system_groups: dict[str, list[dict[str, str]]] = {}
    for s in SYSTEMS_PLANETS:
        system_groups.setdefault(s["region"], []).append(
            {"id": s["id"], "label": s["label"]}
        )
    solo_groups: dict[str, list[dict[str, str]]] = {}
    for s in SOLO_MISSIONS:
        solo_groups.setdefault(s["career"], []).append(
            {"id": s["id"], "label": s["label"], "blurb": s["blurb"]}
        )
    char_pregens = alien_chargen.public_character_pregens()
    pcs_by_story: dict[str, list[dict[str, Any]]] = {}
    for pc in char_pregens:
        pcs_by_story.setdefault(pc["story_id"], []).append(pc)
    pregens = [
        {
            "id": s["id"],
            "title": s["title"],
            "source": s["source"],
            "tagline": s["tagline"],
            "synopsis": s["synopsis"],
            "content_warning": s.get("content_warning", ""),
            "pcs": list(pcs_by_story.get(s["id"], [])),
            "pc_count": len(pcs_by_story.get(s["id"], [])),
        }
        for s in PREGEN_STORIES
    ]
    return {
        "pregens": pregens,
        "pregen_count": len(pregens),
        "character_pregens": char_pregens,
        "character_pregen_count": len(char_pregens),
        "character_pregen_groups": alien_chargen.pregen_groups(),

        "campaign_frames": [
            {"id": f["id"], "label": f["label"], "flavor": f["flavor"]}
            for f in CAMPAIGN_FRAMES.values()
        ],
        "employers": list(EMPLOYERS),
        "cargo_jobs": list(CARGO_JOBS),
        "military_missions": list(MILITARY_MISSIONS),
        "colonist_missions": list(COLONIST_MISSIONS),
        "destinations": list(DESTINATIONS),
        "complications": list(COMPLICATIONS),
        "inciting_hooks": list(INCITING_HOOKS),
        "complications_and_twists": list(COMPLICATIONS_AND_TWISTS),
        "species": list(SPECIES),
        "species_groups": [
            {"label": g, "items": items} for g, items in species_groups.items()
        ],
        "governments": list(GOVERNMENTS),
        "corporations": list(CORPORATIONS),
        "systems_planets": list(SYSTEMS_PLANETS),
        "system_groups": [
            {"label": g, "items": items} for g, items in system_groups.items()
        ],
        "solo_missions": list(SOLO_MISSIONS),
        "solo_groups": [
            {"label": g, "items": items} for g, items in solo_groups.items()
        ],
    }


def generate_alien_story(
    *,
    character_id: str | None = None,
    pregen_id: str | None = None,
    campaign_frame: str | None = None,
    employer: str | None = None,
    job: str | None = None,
    military_mission: str | None = None,
    colonist_mission: str | None = None,
    destination: str | None = None,
    complication: str | None = None,
    inciting_hook: str | None = None,
    complication_twist: str | None = None,
    species_choices: Sequence[Optional[str]] | None = None,
    species_1: str | None = None,
    species_2: str | None = None,
    species_3: str | None = None,
    species_4: str | None = None,
    species_id: str | None = None,
    government: str | None = None,
    corporation: str | None = None,
    system_id: str | None = None,
    solo_mission_id: str | None = None,
    custom_scenario: str | None = None,
    conn: Any = None,
    table_id: Any = None,
) -> dict[str, Any]:
    """Compile an ALIEN GM briefing from pregen + catalog picks."""
    pregen = resolve_pregen(pregen_id)
    frame = _pick_by_id(campaign_frame, CAMPAIGN_FRAMES)
    emp = _pick_list(employer, EMPLOYERS)
    cargo = _pick_list(job, CARGO_JOBS)
    mil = _pick_list(military_mission, MILITARY_MISSIONS)
    col = _pick_list(colonist_mission, COLONIST_MISSIONS)
    dest = _pick_list(destination, DESTINATIONS)
    comp = _pick_list(complication, COMPLICATIONS)
    catalog_hook = _pick_list(inciting_hook, INCITING_HOOKS)
    catalog_twist = _pick_list(complication_twist, COMPLICATIONS_AND_TWISTS)
    species_vals = list(species_choices) if species_choices is not None else [
        species_1, species_2, species_3, species_4,
    ]
    if not any(species_vals) and species_id:
        species_vals = [species_id]
    species_list = [
        s for s in (_pick_by_id(v, SPECIES_BY_ID) for v in species_vals) if s
    ]
    gov = _pick_list(government, GOVERNMENTS)
    corp = _pick_list(corporation, CORPORATIONS)
    system = _pick_by_id(system_id, SYSTEMS_BY_ID)
    solo = _pick_by_id(solo_mission_id, SOLO_BY_ID)
    extra = (custom_scenario or "").strip()
    char_txt = _char_block(conn, character_id, table_id)

    rolls: dict[str, Any] = {}
    title_bits: list[str] = []

    lines = [
        "================================================================================",
        "ALIEN RPG — STORY BRIEFING (GM / GAME MOTHER)",
        "Free League / Year Zero Engine | GM eyes only (spoilers)",
        "================================================================================",
        "",
        "You are Gemini, Game Mother for ALIEN The Roleplaying Game. I am the player.",
        "Tone: corporate dread, blue-collar horror, slow burn then sudden lethality.",
        "Stress and Panic matter. Do not turn this into space opera heroics.",
        "Prefer published maps and creature stats when a pregen or species is locked.",
        "Do not invent D&D monsters, Warp gods, or another game's tech.",
        "",
        "PLAYER CHARACTER",
        char_txt,
        "",
    ]

    if pregen:
        rolls["pregen"] = {"id": pregen["id"], "title": pregen["title"]}
        title_bits.append(pregen["title"])
        lines += [
            "PRE-GENERATED CINEMATIC ADVENTURE (BASED ON BOOK — SUMMARY ONLY)",
            f"Title: {pregen['title']}",
            f"Source: {pregen['source']}",
            f'Tagline: "{pregen["tagline"]}"',
        ]
        if pregen.get("content_warning"):
            lines.append(f"Content warning: {pregen['content_warning']}")
        lines += [
            "",
            "SYNOPSIS & CORE TRUTH (GM ONLY — do not dump on the player):",
            pregen["synopsis"],
            "",
            "THREATS:",
        ]
        for t in pregen["threats"]:
            lines.append(f"  * {t}")
        lines.append("")
        lines.append("KEY LOCATIONS:")
        for loc in pregen["key_locations"]:
            lines.append(f"  * {loc}")
        lines.append("")
        lines.append("KEY NPCS:")
        for npc in pregen["key_npcs"]:
            lines.append(f"  * {npc}")
        lines.append("")
        lines.append("GM BEATS (pace between player actions):")
        for i, beat in enumerate(pregen["gm_beats"], 1):
            lines.append(f"  {i}. {beat}")
        lines.append("")
        lines.append(
            "If catalog picks below conflict with this adventure's locked setting, "
            "treat the pregen as authoritative for place and plot; weave catalogs as "
            "texture, employers, or optional side pressure only when they fit."
        )
        lines.append("")
    else:
        lines += [
            "PRE-GENERATED ADVENTURE: none locked — build from catalog picks below",
            "using Campaign Play job logic and Last Survivor starter energy.",
            "",
        ]

    lines.append("CAMPAIGN / JOB CATALOG (selected or rolled)")
    if frame:
        rolls["campaign_frame"] = frame["id"]
        lines.append(f"  * Campaign frame: {frame['label']} — {frame['flavor']}")
        lines.append(f"    Typical jobs: {frame['typical_jobs']}; employers: {frame['employers']}")
        if not title_bits:
            title_bits.append(frame["label"])
    if emp:
        rolls["employer"] = emp
        lines.append(f"  * Employer / patron: {emp}")
    if cargo:
        rolls["cargo_job"] = cargo
        lines.append(f"  * Cargo / goods (Space Trucker): {cargo}")
    if mil:
        rolls["military_mission"] = mil
        lines.append(f"  * Military mission: {mil}")
    if col:
        rolls["colonist_mission"] = col
        lines.append(f"  * Colonist / expedition job: {col}")
    if dest:
        rolls["destination"] = dest
        lines.append(f"  * Destination type: {dest}")
    if comp:
        rolls["complication"] = comp
        lines.append(f"  * Complication: {comp}")
    if not any([frame, emp, cargo, mil, col, dest, comp]):
        lines.append("  * (no campaign/job catalog picks)")
    lines.append("")

    lines.append("THREAT SPECIES / ORGANISM")
    if species_list:
        rolls["species"] = [s["id"] for s in species_list]
        for species in species_list:
            lines.append(f"  * {species['label']} ({species['group']})")
        lines.append(
            "    Reveal stages and true nature only when earned. Use signature attacks "
            "from Alien Species / Core — ask if a stage stat is missing."
        )
        if not title_bits:
            title_bits.append(species_list[0]["label"].split("—")[0].strip())
    else:
        lines.append("  * (none locked — organism optional; do not force a Xeno if the hook is corporate)")
    lines.append("")

    lines.append("POWER BLOCS")
    if gov:
        rolls["government"] = gov
        lines.append(f"  * Government / force: {gov}")
    if corp:
        rolls["corporation"] = corp
        lines.append(f"  * Corporation: {corp}")
    if not gov and not corp:
        lines.append("  * (none locked)")
    lines.append("")

    lines.append("SYSTEM / PLANET")
    if system:
        rolls["system"] = system["id"]
        lines.append(f"  * {system['label']} ({system['region']})")
        if not title_bits:
            title_bits.append(system["label"])
    else:
        lines.append("  * (none locked — pick a charted Frontier site that fits the job)")
    lines.append("")

    lines.append("SOLO / LAST SURVIVOR MISSION STARTER")
    if solo:
        rolls["solo_mission"] = solo["id"]
        lines.append(f"  * {solo['label']} ({solo['career']}): {solo['blurb']}")
        if not title_bits:
            title_bits.append(solo["label"])
    else:
        lines.append("  * (none — optional cold open seed)")
    lines.append("")

    if catalog_hook:
        rolls["inciting_hook"] = catalog_hook
        lines += [
            "INCITING HOOKS & SCENARIOS (CASE SEED)",
            catalog_hook,
            "Use this as the cold open / job seed that brings the crew into play.",
            "",
        ]
    if catalog_twist:
        rolls["complication_twist"] = catalog_twist
        lines += [
            "COMPLICATIONS & TWISTS (LOCKED — GAME MOTHER KNOWLEDGE)",
            catalog_twist,
            "Hold this twist as unrevealed GM knowledge. Spring it when earned —",
            "never dump it in the opening paragraph or first reply.",
            "",
        ]

    if extra:
        lines += ["NOTES FROM THE TABLE / GM:", extra, ""]

    lines += [
        "HOW TO OPEN",
        "1. Put the PC in media res with a concrete job, ship, colony corridor, or pregen act-I hook.",
        "2. Show corporate paperwork, failing systems, and human agendas before naming the organism.",
        "3. Offer 2–3 immediate leads (door, person, sensor, sealed cargo) — then STOP.",
        "4. Track Stress. Panic is part of the horror. End every beat with: What do you want to do next?",
        "",
        RULES,
        "",
    ]
    if pregen:
        lines.append(
            f"Begin now with the opening of {pregen['title']}. Do not spoil the finale, "
            "hive layout, or traitor agendas in the first beat."
        )
    else:
        lines.append(
            "Begin now with the cold open implied by the locked catalogs. "
            "Do not dump employer truth, organism stage, or complication resolution up front."
        )
    lines.append('End with: What do you want to do next?')

    text = "\n".join(lines)
    title = "Alien — " + (" / ".join(title_bits) if title_bits else "Frontier Job")
    return {
        "game": GAME,
        "title": title,
        "text": text,
        "gm_prompt": text,
        "pregen_id": pregen["id"] if pregen else None,
        "rolls": rolls,
        "inciting_hook": catalog_hook,
        "complication_twist": catalog_twist,
    }
