"""KULT: Divinity Lost character generator (Aware archetypes + Sleeper)."""

from __future__ import annotations

import json
import random
from pathlib import Path
from typing import Any

GAME = "Kult: Divinity Lost"

PASSIVE = ("Fortitude", "Reflexes", "Willpower")
ACTIVE = ("Charisma", "Coolness", "Intuition", "Perception", "Reason", "Soul", "Violence")
PASSIVE_ARRAY = (2, 1, 0)
ACTIVE_ARRAY = (3, 2, 1, 1, 0, -1, -2)

# Advantage → governing Attribute from Archetypes.pdf / Character Traits.
# Advantages tagged (–) have no attribute and are omitted here.
ADVANTAGE_ATTRS: dict[str, str] = {
    "Academic Network": "Charisma",
    "Ace Up the Sleeve": "Coolness",
    "Access the Dark Net": "Perception",
    "Analyst": "Reason",
    "Animal Speaker": "Intuition",
    "Artifact": "Soul",
    "Artistic Talent": "Charisma",
    "Authority": "Charisma",
    "Backstab": "Coolness",
    "Battlefield Medicine": "Reason",
    "Body Awareness": "Perception",
    "Boss": "Coolness",
    "Bound": "Soul",
    "Burglar": "Coolness",
    "Chameleon": "Intuition",
    "Character Actor": "Intuition",
    "Charismatic Aura": "Soul",
    "Collector": "Reason",
    "Crafty": "Intuition",
    "Crime Scene Investigator": "Reason",
    "Cult Leader": "Soul",
    "Dabbler in the Occult": "Soul",
    "Daredevil": "Perception",
    "Data Retrieval": "Reason",
    "Deadly Stare": "Violence",
    "Death Drive": "Violence",
    "Divine": "Soul",
    "Dreamer": "Soul",
    "Driver": "Coolness",
    "Elite Education": "Charisma",
    "Enforcer": "Violence",
    "Enhanced Awareness": "Soul",
    "Erotic": "Charisma",
    "Escape Artist": "Coolness",
    "Exit Strategy": "Perception",
    "Exorcist": "Soul",
    "Expert": "Reason",
    "Explosives Expert": "Reason",
    "Extortionist": "Intuition",
    "Eye for Detail": "Perception",
    "Fascination": "Charisma",
    "Fast Talk": "Coolness",
    "Field Agent": "Violence",
    "Forbidden Inspiration": "Soul",
    "Forked Tongue": "Charisma",
    "Gang Leader": "Violence",
    "Genius": "Soul",
    "Hacker": "Reason",
    "Hunter": "Perception",
    "Ice Cold": "Coolness",
    "Implanted Messages": "Soul",
    "Impostor": "Charisma",
    "Improviser": "Coolness",
    "Influential Friends": "Charisma",
    "Inner Power": "Soul",
    "Instinct": "Perception",
    "Interrogator": "Intuition",
    "Intimidating": "Violence",
    "Intuitive": "Intuition",
    "Inventor": "Reason",
    "Keen-eyed": "Perception",
    "Lay on Hands": "Soul",
    "Lightning Fast": "Violence",
    "Magical Intuition": "Soul",
    "Manhunter": "Reason",
    "Martial Arts Expert": "Violence",
    "Moles": "Charisma",
    "Network of Contacts": "Charisma",
    "Notorious": "Charisma",
    "Observant": "Intuition",
    "Occult Library": "Reason",
    "Occult Studies": "Reason",
    "Officer": "Violence",
    "Parkour": "Coolness",
    "Perpetual Victim": "Charisma",
    "Prepared": "Reason",
    "Puppeteer": "Reason",
    "Quick Thinker": "Reason",
    "Read a Crowd": "Perception",
    "Ruthless": "Violence",
    "Scientist": "Reason",
    "Seducer": "Charisma",
    "Shadow": "Perception",
    "Sixth Sense": "Soul",
    "Snake Charmer": "Soul",
    "Sneak": "Coolness",
    "Sniper": "Violence",
    "Street Contacts": "Charisma",
    "Streetfighter": "Violence",
    "Streetwise": "Charisma",
    "Stubborn": "Soul",
    "Survival Instinct": "Violence",
    "Survivalist": "Perception",
    "Tracer": "Reason",
    "Vigilant": "Intuition",
    "Voice of Insanity": "Soul",
    "Voice of Pain": "Soul",
    "Wanderer": "Perception",
    "Weapon Master": "Coolness",
}


def _assign(names, values):
    vals = list(values)
    random.shuffle(vals)
    return dict(zip(names, vals))


def attribute_focus(arch: dict[str, Any]) -> list[str]:
    """Active Attributes favored by an Archetype's Advantage list (Archetypes.pdf)."""
    from collections import Counter

    counts: Counter[str] = Counter()
    for name in arch.get("advantages") or []:
        attr = ADVANTAGE_ATTRS.get(str(name))
        if attr in ACTIVE:
            counts[attr] += 1
    return [a for a, _ in counts.most_common()]


def suggested_attribute_scores(arch: dict[str, Any] | None, *, shuffle_if_empty: bool = True) -> dict[str, int]:
    """Distribute the Passive/Active arrays with focus Attributes getting the high values."""
    focus = attribute_focus(arch or {})
    if not focus and shuffle_if_empty:
        return {**_assign(PASSIVE, PASSIVE_ARRAY), **_assign(ACTIVE, ACTIVE_ARRAY)}
    active_vals = list(ACTIVE_ARRAY)
    suggested: dict[str, int] = {}
    used: set[str] = set()
    vi = 0
    for attr in focus:
        if attr in ACTIVE and vi < len(active_vals):
            suggested[attr] = int(active_vals[vi])
            used.add(attr)
            vi += 1
    for attr in ACTIVE:
        if attr not in used and vi < len(active_vals):
            suggested[attr] = int(active_vals[vi])
            used.add(attr)
            vi += 1
    if "Violence" in focus[:2]:
        porder = ("Fortitude", "Reflexes", "Willpower")
    elif any(a in focus[:2] for a in ("Soul", "Reason", "Intuition", "Perception")):
        porder = ("Willpower", "Reflexes", "Fortitude")
    else:
        porder = ("Reflexes", "Willpower", "Fortitude")
    for attr, val in zip(porder, PASSIVE_ARRAY):
        suggested[attr] = int(val)
    return suggested

DARK_SECRETS = [
    "Chosen One",
    "Curse",
    "Family Secret",
    "Forbidden Knowledge",
    "Guardian",
    "Guilty of Crime",
    "Heir",
    "Mental Illness",
    "Occult Experience",
    "Pact with Dark Forces",
    "Responsible for Medical Experiments",
    "Returned from the Other Side",
    "Rootless",
    "Strange Disappearance",
    "Victim of Crime",
    "Victim of Medical Experiments",
    "Visitations",
]

DRIVES = {
    "Chosen One": "Avoid the cult — or fulfill the god's demand.",
    "Curse": "Find out what the curse is and how to break it.",
    "Family Secret": "Keep the secret, or confront the family.",
    "Forbidden Knowledge": "Explore the truth without being taken.",
    "Guardian": "Keep what you protect safe.",
    "Guilty of Crime": "Avoid justice — or punish yourself.",
    "Heir": "Discover what the inheritance wants from you.",
    "Mental Illness": "Stay functional while the visions get louder.",
    "Occult Experience": "Understand what you saw that night.",
    "Pact with Dark Forces": "Pay the price, or find a way out of the deal.",
    "Responsible for Medical Experiments": "Hide the work, or make it mean something.",
    "Returned from the Other Side": "Learn why you came back.",
    "Rootless": "Find a place that cannot be taken from you.",
    "Strange Disappearance": "Find them — or stop looking.",
    "Victim of Crime": "Take back control of what was done to you.",
    "Victim of Medical Experiments": "Find who cut you open, and why.",
    "Visitations": "Learn what the visitor wants.",
}

DISADVANTAGES = [
    "Bad Reputation", "Broken", "Competitor", "Condemned", "Cursed", "Depression",
    "Drug Addict", "Experiment Gone Wrong", "Fanatic", "Greedy", "Guilt", "Harassed",
    "Haunted", "Infirm", "Involuntary Medium", "Jealousy", "Liar", "Lost Identity",
    "Marked", "Mental Compulsion", "Nemesis", "Nightmares", "Oath of Revenge",
    "Object of Desire", "Obsession", "Owned", "Phobia", "Rationalist", "Repressed Memories",
    "Rival", "Schizophrenia", "Sexual Neurosis", "Stalker", "Victim of Passion", "Wanted",
]


ADVANTAGES = [
    "Academic Network",
    "Access the Dark Net",
    "Ace up the Sleeve",
    "Analyst",
    "Animal Speaker",
    "Arcane Researcher",
    "Artifact",
    "Artistic Talent",
    "At any Cost",
    "Authority",
    "Awe-Inspiring",
    "Backstab",
    "Battlefield Medicine",
    "Body Awareness",
    "Boss",
    "Bound",
    "Burglar",
    "Chameleon",
    "Character Actor",
    "Charismatic Aura",
    "Code of Honor",
    "Collector",
    "Contagious Insanity",
    "Crafty",
    "Crime Scene Investigator",
    "Cult Leader",
    "Dabbler in the Occult",
    "Daredevil",
    "Data Retrieval",
    "Dead Shot",
    "Deadly Stare",
    "Death Drive",
    "Desperate",
    "Divine",
    "Divine Champion",
    "Dreamer",
    "Driver",
    "Elite Education",
    "Elite Sport",
    "Endure Trauma",
    "Enforcer",
    "Enhanced Awareness",
    "Erotic",
    "Escape Artist",
    "Exit Strategy",
    "Exorcist",
    "Expert",
    "Explosives Expert",
    "Extortionist",
    "Eye for an Eye",
    "Eye for Detail",
    "Fascination",
    "Fast Talk",
    "Field Agent",
    "Forbidden Inspiration",
    "Forked Tongue",
    "Gang Leader",
    "Genius",
    "Good Samaritan",
    "Gritted Teeth",
    "Grudge",
    "Hacker",
    "Hardened",
    "Hunter",
    "Ice Cold",
    "Implanted Messages",
    "Impostor",
    "Improviser",
    "Influential Friends",
    "Inner Power",
    "Instinct",
    "Interrogator",
    "Intimidating",
    "Intuitive",
    "Inventor",
    "Jaded",
    "Keen-Eyed",
    "Lay on Hands",
    "Lightning Fast",
    "Magical Intuition",
    "Magnetic Attraction",
    "Manhunter",
    "Manipulative",
    "Martial Arts Expert",
    "Moles",
    "Network of Contacts",
    "Notorious",
    "Observant",
    "Occult Library",
    "Occult Studies",
    "Officer",
    "Opportunist",
    "Parkour",
    "Perpetual Victim",
    "Prepared",
    "Puppeteer",
    "Quick Thinker",
    "Rage",
    "Read a Crowd",
    "Ruthless",
    "Scientist",
    "Sealed Fate",
    "Seducer",
    "Shadow",
    "Sixth Sense",
    "Snake Charmer",
    "Sneak",
    "Sniper",
    "Street Contacts",
    "Streetfighter",
    "Streetwise",
    "Stubborn",
    "Survival Instinct",
    "Survivalist",
    "Thirst for Knowledge",
    "To the Last Breath",
    "Tracer",
    "Vigilant",
    "Voice of Insanity",
    "Voice of Pain",
    "Wanderer",
    "Watchers",
    "Wayfinder",
    "Weapon Master",
    "Workaholic",
    "Worldly",
]

DARK_SECRET_DESCRIPTIONS = {
    "Chosen One": "You have been chosen by a god to become its advocate or sacrificial lamb.",
    "Curse": "You are afflicted by a curse, knowingly or not, and must find a way to get rid of it.",
    "Family Secret": "Your family has a well-kept secret that has haunted you for your entire life.",
    "Forbidden Knowledge": "You have uncovered some horrid truth that brings reality’s very nature into question.",
    "Guardian": "You have been chosen to protect an important object, place, or person.",
    "Guilty of Crime": "You feel constant remorse for a crime you have committed.",
    "Heir": "You have been granted a unique inheritance that hides secrets and unknown forces.",
    "Mental Illness": "You or a close relation suffer from mental illness — and may have glimpsed that reality is an illusion.",
    "Occult Experience": "You have witnessed occult proceedings that changed your view of reality.",
    "Pact with Dark Forces": "You have sealed a pact with a powerful entity, willingly or by trickery.",
    "Responsible for Medical Experiments": "You were responsible for or assisted in shady medical experiments with horrifying results.",
    "Returned from the Other Side": "You experienced an event where the Illusion shattered, and only you returned.",
    "Rootless": "Your family always moved around, fleeing something terrifying — and eventually abandoned you.",
    "Strange Disappearance": "Someone close to you disappeared after getting too close to the truth.",
    "Victim of Crime": "You have endured a terrible crime that still torments you.",
    "Victim of Medical Experiments": "You were subjected to medical experiments with unexpected, enduring side effects.",
    "Visitations": "You have a history of encounters with beings from the other side.",
}

DISADVANTAGE_DESCRIPTIONS = {
    "Bad Reputation": "You are hated by the public for something you are accused of.",
    "Broken": "Your Stability can never increase beyond Distressed.",
    "Competitor": "You have a competitor in the criminal underworld.",
    "Condemned": "Your fate is sealed and your Time is ticking down.",
    "Cursed": "You are afflicted by a curse.",
    "Depression": "You are struggling with depression.",
    "Drug Addict": "You are addicted to hard drugs.",
    "Experiment Gone Wrong": "You carried out an experiment that went terribly wrong.",
    "Fanatic": "You are a fervent adherent of an ideology.",
    "Greedy": "You are driven by an unquenchable desire for money and wealth.",
    "Guilt": "You carry heavy guilt for your past sins.",
    "Harassed": "You are part of a harassed minority group.",
    "Haunted": "You are haunted by supernatural forces.",
    "Infirm": "You suffer from a dangerous physical disease or condition.",
    "Involuntary Medium": "You are an open vessel for spirits and demonic entities.",
    "Jealousy": "You want someone else’s life for yourself.",
    "Liar": "You are a compulsive liar.",
    "Lost Identity": "You have a repressed true identity that resurfaces sometimes.",
    "Marked": "You are marked by darkness.",
    "Mental Compulsion": "You have a mental compulsion.",
    "Nemesis": "You have made an enemy who does everything in their power to take revenge on you.",
    "Nightmares": "You suffer from recurring nightmares.",
    "Oath of Revenge": "You are obsessed of taking revenge on someone or an organization.",
    "Object of Desire": "You ignite unhealthy desires in others.",
    "Obsession": "You are obsessed by a conspiracy or supernatural phenomenon.",
    "Owned": "You have fled from someone who kept you as his private property.",
    "Phobia": "You harbour an overpowering fear of something.",
    "Rationalist": "Your mind refuses to acknowledge anything except things confirmed by modern science.",
    "Repressed Memories": "You have repressed an unpleasant event.",
    "Rival": "You have an ambitious rival, who will do anything to be in your shoes.",
    "Schizophrenia": "You struggle with psychosis and hallucinations.",
    "Sexual Neurosis": "Your sexuality is a destructive, controlling force in your life.",
    "Stalker": "You are hunted by a faceless enemy.",
    "Victim of Passion": "You have an overwhelming passion for someone or something.",
    "Wanted": "You are wanted by the authorities.",
}

ADVANTAGE_DESCRIPTIONS = {
    "Academic Network": "You have contacts at universities around the world.",
    "Access the Dark Net": "You know how to access and search the Dark Net abyss.",
    "Ace up the Sleeve": "You are good in a tight spot.",
    "Analyst": "You are good at making connections when you Investigate.",
    "Animal Speaker": "You can control animals.",
    "Arcane Researcher": "You know things about alternate planes of existance and creatures from other dimensions.",
    "Artifact": "You have an artifact with mystical powers.",
    "Artistic Talent": "Your work of art have a great effect on audiences.",
    "At any Cost": "You can get +2 to a roll by decreasing Stability (−2).",
    "Authority": "You can use your academic authority to influence others.",
    "Awe-Inspiring": "You can inspire awe and obedience in others.",
    "Backstab": "You are dangerous when you attack unprepared victims.",
    "Battlefield Medicine": "You are trained in stabilising wounds.",
    "Body Awareness": "You have exceptional control over your body.",
    "Boss": "You have a gang of criminal henchmen.",
    "Bound": "You can draw powers from an extradimensional entity.",
    "Burglar": "You are an expert in breaking and entering.",
    "Chameleon": "You are great at concealing your appearance and imitate others.",
    "Character Actor": "You are a master at blending in.",
    "Charismatic Aura": "You can force people to trust you and seek your company.",
    "Code of Honor": "Gain Stability when you take risks or make sacrifices for your code of honor.",
    "Collector": "You know how to find unusual or rare items.",
    "Contagious Insanity": "You can infect others with temporary insanity.",
    "Crafty": "You can make others trust you.",
    "Crime Scene Investigator": "You are skilled at finding clues at crime scenes.",
    "Cult Leader": "You can perform rituals with your followers.",
    "Dabbler in the Occult": "You can perform rituals from written instructions.",
    "Daredevil": "You get Edges when you enter dangerous situations.",
    "Data Retrieval": "You are a skilled researcher.",
    "Dead Shot": "Any Harm with a firearm is considered +1 Harm.",
    "Deadly Stare": "You can freeze an NPC with your stare.",
    "Death Drive": "You get Edges when you fight with no regard for personal safety.",
    "Desperate": "You have +1 on all rolls when trying to make it through overwhelming odds.",
    "Divine": "You can make monsters obey you temporarily.",
    "Divine Champion": "You get stronger when you fight against your deity’s enemies or protect a sacred object.",
    "Dreamer": "You can use dreams to meet people or experience past events.",
    "Driver": "You are a trained professional at operating motor vehicles.",
    "Elite Education": "You have contacts in the world’s social elite.",
    "Elite Sport": "You have competed professionally in a sport.",
    "Endure Trauma": "Whenever you reduce Stability, you always lose 1 fewer level than normal.",
    "Enforcer": "You can threat people to do what you want.",
    "Enhanced Awareness": "You can open yourself to visions and communicate with entities from other dimensions.",
    "Erotic": "You can use your attractivness to influence others.",
    "Escape Artist": "You are a master at slipping away when the shit hits the fan.",
    "Exit Strategy": "You are an expert in hiding the tracks of your kills.",
    "Exorcist": "You can perform rituals to banish spirits or demons.",
    "Expert": "You get to ask an additonal question about whatever you want when you Investigate things in your fields of knowledge.",
    "Explosives Expert": "You can build and disarm bombs.",
    "Extortionist": "You can Read others weaknesses.",
    "Eye for an Eye": "You get +2 ongoing to all rolls against any one who wounds you.",
    "Eye for Detail": "You are good at noticing details on people.",
    "Fascination": "You can use your art to seduce an NPC.",
    "Fast Talk": "You are good at distracting NPCs with small talk.",
    "Field Agent": "You get Edges when you enter combat.",
    "Forbidden Inspiration": "You can use your art to experience visions and lure creatures to you.",
    "Forked Tongue": "You can manipulate others into trusting you.",
    "Gang Leader": "You have a gang of criminals.",
    "Genius": "You get Edges in life-threatening situations.",
    "Good Samaritan": "Gain Stability when you help others at your own expense.",
    "Gritted Teeth": "You suffer no penalties to rolls from wounds.",
    "Grudge": "You take +1 ongoing to revenge when someone ruin your plans.",
    "Hacker": "You are an expert on penetrating networks.",
    "Hardened": "You take +1 ongoing to Endure Injury.",
    "Hunter": "You are a skilled hunter.",
    "Ice Cold": "You can use your calm and cool in the midst of violence and chaos.",
    "Implanted Messages": "You can get power over humans by experimenting on them.",
    "Impostor": "You have several romantic relationships to use for resources.",
    "Improviser": "You are good at winging it out of dangerous situations.",
    "Influential Friends": "You have friends with power and influence.",
    "Inner Power": "You harbour an uncontrollable, dangerous power.",
    "Instinct": "You get +2 on your questions when you Observe a Situation.",
    "Interrogator": "You are an expert in Reading when others are lying.",
    "Intimidating": "You can scare others to submit.",
    "Intuitive": "You get to ask an additional question when you succed in Reading someone.",
    "Inventor": "You can create and repair things.",
    "Jaded": "You can suppress the effects of a (10–14) on Keep it Together.",
    "Keen-Eyed": "You are skilled at determing enemies’ strengths and weaknesses.",
    "Lay on Hands": "You can heal someone by sacrificing yourself or a victim.",
    "Lightning Fast": "You get Edges when you move fast in combat.",
    "Magical Intuition": "You can perceive Kirlian auras and sense the presence of magic.",
    "Magnetic Attraction": "You can draw people to you.",
    "Manhunter": "You are good at getting information about people.",
    "Manipulative": "You can use given favors and learned secrets against people.",
    "Martial Arts Expert": "You get Edges when you fight in close quarters.",
    "Moles": "You have a number of moles to use when needed.",
    "Network of Contacts": "You can get information about people.",
    "Notorious": "You can use your fame to influence others.",
    "Observant": "You are good at judging someone’s character.",
    "Occult Library": "You have a library about supernatural things.",
    "Occult Studies": "You know things about the occult.",
    "Officer": "You get Edges when you fight with allies on your side.",
    "Opportunist": "Gain Stability when you sacrifice someone to further your own goals.",
    "Parkour": "You are deft at running, climbing and jumping.",
    "Perpetual Victim": "You can appear defenseless and make others take care of you.",
    "Prepared": "You are good at researching places.",
    "Puppeteer": "You are good at executing plans with other people as pawns.",
    "Quick Thinker": "You are good at thinking your way out of danger.",
    "Rage": "Go into a rage to gain Edges in combat.",
    "Read a Crowd": "You are a master at overhearing information in crowds.",
    "Ruthless": "You get Edges when you sacrifice others to save yourself.",
    "Scientist": "You are good at Investigating objects or entities.",
    "Sealed Fate": "You may mark Time to stabilize wounds.",
    "Seducer": "You can make people fall in love with you.",
    "Shadow": "You are skilled in shadowing and shaking of any stalkers.",
    "Sixth Sense": "You can sense danger and the right path in front of you.",
    "Snake Charmer": "You can charm intelligent, monstrous creatures with your art.",
    "Sneak": "You can avoid detection when hiding or sneaking.",
    "Sniper": "You are a master at firing at distant targets.",
    "Street Contacts": "You have contacts among the social outsiders and outcasts.",
    "Streetfighter": "You get Edges when you fight in close combat.",
    "Streetwise": "You have contacts in the criminal underworld.",
    "Stubborn": "You can push yourself to overcome threaths and gain Edges.",
    "Survival Instinct": "You get more viscious when you are wounded.",
    "Survivalist": "You are trained in surviving in the wild.",
    "Thirst for Knowledge": "You gain Stability when you learn about other dimensions and supernatural entities.",
    "To the Last Breath": "You mark Time to reroll the dice.",
    "Tracer": "You have intelligence networks to trace things or people with.",
    "Vigilant": "You can Read when others hide things from you.",
    "Voice of Insanity": "You can manipulate crowds.",
    "Voice of Pain": "You learn to fight enemies better when they wound you.",
    "Wanderer": "You know things about places.",
    "Watchers": "You are watched over and protected by a group of mysterious people.",
    "Wayfinder": "You can let your madness lead you through shortcuts in the city.",
    "Weapon Master": "You are a master in armed combat or gunplay.",
    "Workaholic": "Gain Stability when you create things or carry out experiments.",
    "Worldly": "Establish facts and relations when you arrive to new locations in the story.",
}

# Higher Powers usable as Influences (Ch.8 Influences). Values are short GM-only
# dossiers — Principle/goal + how the Influence warps Elysium. Keep names veiled.
INFLUENCES = {
    "Kether": (
        "Archon — Hierarchy. Widening masters/servants, class gaps, aristocracy with "
        "power and benefits. GM: hierarchy and paperwork first; never casually name the Archon."
    ),
    "Chokmah": (
        "Archon — Submission. Religious leaders, martyrdom, fanaticism, theocratic rule, "
        "dogmatism. GM: faith faces and obedience pressure; hold the Archon name behind the veil."
    ),
    "Binah": (
        "Archon — Community. Family power over the individual, mistrust of State/outsiders, "
        "strengthened traditions, distrust of strangers. GM: blood and kinship traps before cosmology."
    ),
    "Chesed": (
        "Archon — Safety. Longing for the familiar and mundane, friendly conformity, refusal "
        "to risk community for the unknown. GM: comfort as cage; Principle stays unspoken."
    ),
    "Geburah": (
        "Archon — Law. Bureaucracy, stricter laws, policing, societal control yielded out of "
        "fear of chaos. GM: courts, uniforms, and procedure before any Infernal/Metropolis reveal."
    ),
    "Tiphareth": (
        "Archon — Allure. Manic craving for beauty and affirmation; celebrity prophets; "
        "contempt for those who fail social norms. GM: glamour and media as lure; name stays GM-only."
    ),
    "Netzach": (
        "Archon — Victory. Patriotism, nationalism, us-vs-them, militarization justified as "
        "the Greater Good. GM: flags and enemies first; do not unveil the Archon lightly."
    ),
    "Hod": (
        "Archon — Honor. Prestige over law; personal vendettas; ostracism for shame and failed "
        "duty. GM: reputation and oaths as weapons; keep the Archon veiled."
    ),
    "Yesod": (
        "Archon — Avarice. Greed, capitalism, consumer frenzy, corporate power; contempt for "
        "poverty; dismantling of welfare. GM: money and contracts as Principle symptoms."
    ),
    "Malkuth": (
        "Archon — Awakening. Collapsing society, spreading insanity, shattering the Illusion, "
        "conspiracy and runaway science that question reality. GM: cracks and prophets; still "
        "veil the true name until a rare tear."
    ),
    "Thaumiel": (
        "Death Angel — Power. Hunger for power, corruption, dictatorship, fascism, intrigue, "
        "insurrection, oppression, ruthlessness, totalitarian breakdown of trust. "
        "GM: shadow of Kether — symptoms and clergy before naming."
    ),
    "Chagidiel": (
        "Death Angel — Abuse. Violation of children, perverted care, forgotten/lost kids, "
        "ruined schools. GM: ordinary institutional faces; never dump the Death Angel name casually."
    ),
    "Sathariel": (
        "Death Angel — Exclusion. Self-loathing, loneliness, hopelessness, outsider communities "
        "egging each other toward destruction. GM: isolation and scorn as Principle; hold the name."
    ),
    "Gamichicoth": (
        "Death Angel — Fear. Fear of ‘the Other’; scapegoating ethnic/religious/political groups; "
        "false narratives via media and rumor. GM: propaganda and panic before Inferno titles."
    ),
    "Golab": (
        "Death Angel — Torment. Societal sadism — pleasure in pain given or received; public "
        "torture, obscure safe houses, trails of mutilation. GM: (also titled Golachab) use "
        "prisons/wards/crime faces; veil the Death Angel."
    ),
    "Togarini": (
        "Death Angel — Compulsion. Manic creativity that tears beauty and opens Inferno; "
        "magicians at the border of life/death; erratic death — bound corpses, distorted spectres. "
        "GM: art and obsession as portals; name stays GM-only."
    ),
    "Hareb-Serap": (
        "Death Angel — Conflict. Uncontrollable rage, bloodlust, senseless violence — public "
        "shootouts, beatings, lynch mobs, ordinary people on the brink. "
        "GM: street violence as sermon; do not name the Death Angel lightly."
    ),
    "Samael": (
        "Death Angel — Vengeance. Paranoia, vindictiveness, obsession with injustices; brutal "
        "revenge for imagined affronts. GM: grudges and ‘justice’ faces; keep the true name veiled."
    ),
    "Gamaliel": (
        "Death Angel — Lust. Hypersexualization and objectification; forced sex work; "
        "increasingly hardcore pornography; secret societies for mindless desire. "
        "GM: passion as trap; Inferno title stays behind the Illusion."
    ),
    "Nahemoth": (
        "Death Angel — Discord. Nature turned dangerous — fires, spills, poisoned water, "
        "misshapen life, storms, eclipses, disfigured births. GM: environment as antagonist; "
        "veil the Death Angel and Astaroth links."
    ),
    "The Children of the Underworld": (
        "Higher Power — Goal: Liberation. Sudden disappearances; children and madmen see "
        "strange figures; odd artifacts and mystical knowledge surface; repressed dreams of "
        "crumbling worlds; grotesque characters lean on institutions. "
        "GM: tunnels, debts, and Underworld people — not Archon payroll."
    ),
    "She Who Waits Below": (
        "Higher Power — Goal: the cessation of everything. Draws humanity to dream of the "
        "Labyrinth; subconscious pull toward tunnels and sewers; zeloths and cairath hunt nearer "
        "the surface; Guardians contact the chosen. GM: depth and silence before naming the deity."
    ),
    "The Dream Princes": (
        "Higher Power (Limbo) — Goal: populate their dream realms. Pull sleepers into shared "
        "dreams; enough bound dreamers thin Limbo’s border so waking reality starts to resemble "
        "the dream. GM: sleep, recurrence, and shared visions — never dump cosmology casually."
    ),
    "Gaia the Living Earth": (
        "Higher Power — Goal: breakdown of civilization. Wild animals in settlements; failed "
        "comms and isolation; law rejected; machinery fails; overgrowth engulfs construction; "
        "people turn savage; feral gods bargain over leftovers. "
        "GM: nature reclaiming — keep Gaia’s true hunger veiled until earned."
    ),
}

DISTRACTIONS = [
    "dating services",
    "discussion forums",
    "exercise and fitness",
    "fashion",
    "interior decorating",
    "online games",
    "pornography",
    "reality television",
    "shopping",
    "social media / apps",
    "TV series",
    "distraction of your own design",
]

NAMES = [
    "Elena Voss", "Marcus Hale", "Priya Nair", "Jonah Kruk", "Claire Moreau",
    "Andre Silva", "Naomi Park", "Victor Lang", "Helen Ortiz", "Samir Haddad",
    "Rita Bloom", "Daniel Cho", "Ingrid Falk", "Omar Rahman", "Lydia Shaw",
    "Kenji Mori", "Sofia Pavel", "Wade Brennan", "Yara Solis", "Chris Danner",
]

SLEEPER_JOBS = [
    "Nurse", "Cashier", "IT support", "Barista", "Office admin", "Rideshare driver",
    "Teacher", "Retail clerk", "Accountant", "Student", "Real-estate agent",
    "Gym trainer", "Call-center agent", "Line cook", "HR coordinator", "Pharmacy tech",
]


def A(occ, ds, dis, adv, clothes, face, eyes, body, auto=None, relations=None, distractions=None):
    return {
        "occupations": occ,
        "dark_secrets": ds,
        "auto_disadvantage": auto,
        "disadvantages": dis,
        "advantages": adv,
        "clothes": clothes,
        "face": face,
        "eyes": eyes,
        "body": body,
        "relations": list(relations or []),
        "distractions": list(distractions or []),
        "sleeper": False,
    }


ARCHETYPES: dict[str, dict[str, Any]] = {
    "The Academic": A(
        ["Professor", "Student", "Ph.D. candidate", "Teacher", "Public servant", "Advisor",
         "Politician", "Author", "Television show host", "Aristocrat", "Researcher",
         "Psychologist", "Archaeologist", "Dilettante", "Antiquarian"],
        ["Forbidden Knowledge", "Guardian", "Occult Experience", "Returned from the Other Side", "Strange Disappearance"],
        ["Nightmares", "Obsession", "Phobia", "Repressed Memories", "Rationalist", "Stalker"],
        ["Academic Network", "Authority", "Elite Education", "Collector", "Data Retrieval", "Expert", "Occult Studies", "Elite Sport"],
        ["tweed", "carefree", "ill-fitting", "proper", "suit", "casual", "nerdy", "old-fashioned"],
        ["childish", "round", "ravaged", "tired", "pale", "narrow", "handsome", "aged", "bearded"],
        ["skeptical", "arrogant", "analytical", "curious", "shy", "intelligent", "glasses-framed", "tired"],
        ["thin", "chubby", "tall", "bent", "athletic", "out of shape", "short", "compact"],
    ),
    "The Agent": A(
        ["Open-source officer", "Case officer", "Counterterrorism analyst",
         "Analytic methodologist", "Special agent", "Security professional", "Operations officer",
         "Collection management officer", "Handler", "Infiltrator", "Spy", "Sleeper agent"],
        ["Forbidden Knowledge", "Guardian", "Occult Experience", "Strange Disappearance", "Victim of Medical Experiments"],
        ["Lost Identity", "Nightmares", "Obsession", "Rival", "Stalker", "Wanted"],
        ["Moles", "Burglar", "Analyst", "Explosives Expert", "Tracer", "Quick Thinker", "Field Agent", "Endure Trauma"],
        ["suit", "everyday wear", "military uniform", "camo", "trenchcoat", "streetwear", "practical"],
        ["scarred", "inconspicuous", "innocent", "grim", "expressionless", "stern", "handsome"],
        ["penetrating", "kind", "hardened", "avoidant", "suspicious", "curious", "empty"],
        ["in shape", "chubby", "large", "hard", "sinewy", "average", "short", "quick"],
    ),
    "The Artist": A(
        ["Author", "Dancer", "Actor", "Painter", "Videographer", "Photographer", "Designer",
         "Model", "Musician", "Singer", "Personal trainer", "Cosmetologist", "Television Host",
         "Director", "Reporter", "Blogger"],
        ["Curse", "Heir", "Mental Illness", "Pact with Dark Forces", "Victim of Crime"],
        ["Cursed", "Depression", "Drug Addict", "Nightmares", "Schizophrenia", "Victim of Passion"],
        ["Artistic Talent", "Fascination", "Notorious", "Observant", "Body Awareness", "Enhanced Awareness", "Forbidden Inspiration", "Snake Charmer"],
        ["New Age", "Gothic", "Metal", "designer", "bohemian", "worn", "normcore"],
        ["haggard", "cute", "pretty", "captivating", "beautiful", "ascetic", "tired", "expressive"],
        ["easy", "cheerful", "magnetic", "profound", "burned out", "hypnotizing", "passionate"],
        ["cute", "agile", "robust", "emaciated", "sexy", "lanky", "graceful", "voluptuous"],
    ),
    "The Avenger": A(
        ["Homemaker", "Police Officer", "Panhandler", "Unemployed", "Student", "Criminal",
         "Conspiracy theorist", "Refugee", "Prison escapee", "Prize fighter", "Widow(er)",
         "Washed-up celebrity", "Failed businessperson", "Science experiment on the run"],
        ["Guardian", "Returned from the Other Side", "Strange Disappearance", "Victim of Crime", "Victim of Medical Experiments"],
        ["Mental Compulsion", "Nightmares", "Schizophrenia", "Stalker", "Wanted"],
        ["Animal Speaker", "Instinct", "Enhanced Awareness", "Intimidating", "Survival Instinct", "Code of Honor", "Eye for an Eye", "Rage"],
        ["leather", "survival", "filthy", "mismatched", "coat-covered", "casual", "worn"],
        ["haggard", "sharp", "scarred", "bony", "thin", "mutilated", "dour"],
        ["ruthless", "frosty", "indifferent", "desolate", "tired", "mad", "dark"],
        ["robust", "plump", "slender", "bony", "massive", "strong", "youthful"],
        auto="Oath of Revenge",
    ),
    "The Broken": A(
        ["Homeless", "Escaped mental patient", "Street peddler", "Street performer", "Fence",
         "Thief", "Police", "Drug dealer", "Addict", "Street artist", "Freelance journalist",
         "Tattoo artist", "Abuse survivor", "Normal person in the wrong place at the wrong time"],
        ["Forbidden Knowledge", "Mental Illness", "Occult Experience", "Returned from the Other Side", "Victim of Medical Experiments"],
        ["Drug Addict", "Involuntary Medium", "Mental Compulsion", "Schizophrenia", "Stalker"],
        ["Street Contacts", "Intuitive", "Daredevil", "Contagious Insanity", "Enhanced Awareness", "Magical Intuition", "Sixth Sense", "Wayfinder"],
        ["hobo", "streetwear", "ripped suit", "ragged and worn", "alternative", "casual", "dirty"],
        ["haggard", "tattooed", "bony", "grimacing", "cheerful", "sorrowful", "scarred"],
        ["obscured", "staring", "desolate", "deranged", "frightened", "anxious", "intense"],
        ["jerky", "crouching", "skinny", "large", "tattooed", "scarred", "tall and gangly", "unsteady"],
        auto="Broken",
    ),
    "The Careerist": A(
        ["Lawyer", "Businessman", "Office worker", "Director", "CEO", "Consultant", "Bureaucrat",
         "Politician", "Jet setter", "Yuppie", "Salesman", "Trainee", "Aristocrat"],
        ["Curse", "Guilty of Crime", "Occult Experience", "Pact with Dark Forces", "Responsible for Medical Experiments"],
        ["Cursed", "Greedy", "Haunted", "Liar", "Rationalist", "Rival"],
        ["Awe-Inspiring", "Influential Friends", "Network of Contacts", "Notorious", "Daredevil", "Puppeteer", "At any Cost", "Opportunist"],
        ["cheap suit", "tailored suit", "chinos and shirt", "latest fashion", "casual", "expensive"],
        ["pretty", "sharp", "dominant", "chiseled", "ruthless", "beautiful", "boring"],
        ["attentive", "penetrating", "ruthless", "weary", "cunning", "sharp", "authoritarian"],
        ["slim", "lanky", "chubby", "in shape", "thin", "voluptuous"],
    ),
    "The Criminal": A(
        ["Thief", "Robber", "Dealer", "Gang member", "Homeless", "Prize fighter", "Corrupt cop",
         "Enforcer", "Club owner", "Extortionist", "Hitman", "Face of the operation",
         "Getaway driver", "Con artist", "Mobster", "Muscle for hire"],
        ["Family Secret", "Forbidden Knowledge", "Guilty of Crime", "Occult Experience", "Victim of Crime"],
        ["Bad Reputation", "Drug Addict", "Harassed", "Nemesis", "Sexual Neurosis", "Wanted"],
        ["Streetwise", "Burglar", "Escape Artist", "Sixth Sense", "Deadly Stare", "Enforcer", "Gang Leader", "Streetfighter"],
        ["streetwear", "suit", "biker", "casual", "tracksuit", "worn"],
        ["hard", "handsome", "scarred", "battered", "dishonest", "cruel"],
        ["grim", "calculating", "ruthless", "cold", "mad", "suspicious"],
        ["muscular", "stocky", "lean", "heavy", "quick", "scarred"],
    ),
    "The Cursed": A(
        ["Occultist", "Cult escapee", "Police officer", "CEO", "Detective", "Military Officer",
         "Gangster", "Politician", "Disability collector", "Amateur magician", "Celebrity",
         "Jailbird", "Businessman", "Playboy", "Refugee", "Researcher", "Internet celebrity"],
        ["Chosen One", "Curse", "Occult Experience", "Pact with Dark Forces", "Returned from the Other Side"],
        ["Drug Addict", "Greedy", "Haunted", "Nightmares", "Stalker"],
        ["Occult Studies", "Bound", "Magical Intuition", "Death Drive", "Ruthless", "Desperate", "Sealed Fate", "To the Last Breath"],
        ["brand name", "tailored suit", "trenchcoat and suit", "heavy metal", "tattered", "all black", "blood-soaked"],
        ["haggard", "emaciated", "sharp", "smiling", "scarred", "pale", "sickly"],
        ["desperate", "devious", "hard", "fearless", "dark", "tired", "stubborn", "hopeful"],
        ["sickly", "well-trained", "shaky", "weak", "muscular", "slender", "towering"],
        auto="Condemned",
    ),
    "The Deceiver": A(
        ["Model", "Between jobs", "Catfisher", "Lover", "Escort", "Heir(ess)", "Jetsetter",
         "Party animal", "Secretary", "Party planner", "Marriage swindler", "Con artist", "Gigolo",
         "Scammer", "Thief", "Snitch", "Pornstar"],
        ["Heir", "Mental Illness", "Occult Experience", "Pact with Dark Forces", "Victim of Crime"],
        ["Cursed", "Greedy", "Liar", "Nemesis", "Sexual Neurosis", "Wanted"],
        ["Erotic", "Impostor", "Seducer", "Backstab", "Eye for Detail", "Intuitive", "Grudge", "Manipulative"],
        ["tight-fitting", "designer", "sexy", "bohemian", "stylish", "trendy", "peacockish"],
        ["elfin", "handsome", "youthful", "chiseled", "soft", "round"],
        ["warm", "calculating", "innocent", "hungry", "bright", "hooded"],
        ["lithe", "athletic", "small", "tall", "delicate", "toned"],
    ),
    "The Descendant": A(
        ["Antiquarian", "Aristocrat", "Author", "Homeless", "Tattoo artist", "Occultist",
         "Sect escapee", "Preacher", "Heir", "Unemployed", "Office worker", "Craftsman", "Forester"],
        ["Chosen One", "Family Secret", "Heir", "Occult Experience", "Pact with Dark Forces"],
        ["Cursed", "Haunted", "Nightmares", "Phobia", "Repressed Memories", "Stalker"],
        ["Influential Friends", "Intuitive", "Occult Library", "Artifact", "Bound", "Enhanced Awareness", "Inner Power", "Watchers"],
        ["old fashioned", "casual", "ragged and worn", "tailored suit", "odd", "black"],
        ["childish", "sharp", "sorrowful", "scarred", "sickly", "pretty", "tense"],
        ["tired", "indifferent", "anxious", "old", "watchful", "bright"],
        ["thin", "stooped", "graceful", "frail", "sturdy", "marked"],
    ),
    "The Detective": A(
        ["Beat cop", "Private eye", "Lawyer", "Investigator", "Security guard",
         "Investigative journalist", "Intelligence officer", "Detective", "Medium", "Hacker",
         "Cryptologist", "Conspiracy theorist"],
        ["Forbidden Knowledge", "Guilty of Crime", "Occult Experience", "Returned from the Other Side", "Strange Disappearance"],
        ["Drug Addict", "Infirm", "Nightmares", "Repressed Memories", "Stalker"],
        ["Fast Talk", "Interrogator", "Instinct", "Read a Crowd", "Shadow", "Crime Scene Investigator", "Dreamer", "Enhanced Awareness"],
        ["suit", "tweed", "trendy", "casual", "severe", "business", "shabby"],
        ["friendly", "sharp", "round", "innocent", "determined", "tired"],
        ["empathic", "indifferent", "sharp", "suspicious", "warm", "concerned"],
        ["spindly", "heavy", "average", "fit", "soft", "wiry"],
    ),
    "The Doll": A(
        ["Child beauty contestant", "Model", "Stripper", "Trophy wife", "Gigolo", "Actor",
         "Escaped experiment", "High school prom queen", "Vlogger", "Reality TV celebrity",
         "Pornstar", "Escort", "Abuse survivor", "Imprisoned innocent", "Trafficking victim"],
        ["Chosen One", "Guilty of Crime", "Occult Experience", "Victim of Crime", "Victim of Medical Experiments"],
        ["Harassed", "Owned", "Phobia", "Sexual Neurosis", "Stalker"],
        ["Perpetual Victim", "Backstab", "Ice Cold", "Sneak", "Divine", "Magnetic Attraction", "Endure Trauma", "Gritted Teeth"],
        ["revealing", "frilly", "sexy", "trendy", "gothic", "ornate", "bohemian", "innocent", "ripped"],
        ["pretty", "smiling", "sad", "childish", "chiseled", "made-up", "androgynous"],
        ["innocent", "spellbinding", "frightened", "hungry", "large", "flirtatious", "devastated"],
        ["frail", "attractive", "small", "graceful", "athletic", "androgynous", "tall"],
        auto="Object of Desire",
    ),
    "The Drifter": A(
        ["Homeless", "Vagabond", "Runaway", "In witness protection", "Draft dodger",
         "Small-time crook", "Backpacker", "Refugee", "Prison escapee", "Traveling salesman",
         "Courier", "Day laborer", "Outsider"],
        ["Curse", "Family Secret", "Mental Illness", "Returned from the Other Side", "Rootless"],
        ["Cursed", "Harassed", "Haunted", "Schizophrenia", "Stalker", "Wanted"],
        ["Street Contacts", "Driver", "Improviser", "Character Actor", "Vigilant", "Wanderer", "Artifact", "Enhanced Awareness"],
        ["worn", "odd", "biker", "ripped", "practical", "street", "cheap suit", "hobo"],
        ["ravaged", "innocent", "weathered", "filthy", "friendly", "tough", "tattooed", "scarred"],
        ["wary", "kind", "distant", "bloodshot", "sharp", "tired"],
        ["lean", "weathered", "lanky", "compact", "road-worn", "strong"],
    ),
    "The Fixer": A(
        ["Mafia boss", "Business person", "Real estate agent", "Dealer", "Restaurateur",
         "Club owner", "Fence", "Loan shark", "Bookie", "Advisor", "Extortionist", "Criminal",
         "Consigliere"],
        ["Forbidden Knowledge", "Guilty of Crime", "Heir", "Pact with Dark Forces", "Victim of Crime"],
        ["Competitor", "Cursed", "Greedy", "Jealousy", "Liar", "Stalker"],
        ["Forked Tongue", "Streetwise", "Ace up the Sleeve", "Backstab", "Boss", "Extortionist", "Sixth Sense", "Worldly"],
        ["suit", "street", "leather", "casual", "luxury", "sportswear"],
        ["pleasant", "good-looking", "bony", "innocent", "meaty", "open"],
        ["cheerful", "calculating", "cold", "cunning", "tough"],
        ["broad", "sleek", "soft", "imposing", "average"],
    ),
    "The Occultist": A(
        ["Antiquarian", "Medium", "Exorcist", "Linguist", "Unemployed", "Theologian", "Professor",
         "Morgue employee", "Teenager", "Student", "Bureaucrat", "Disability collector",
         "Librarian", "Recent convert", "Thelemic"],
        ["Forbidden Knowledge", "Guardian", "Occult Experience", "Pact with Dark Forces", "Visitations"],
        ["Guilt", "Haunted", "Involuntary Medium", "Nightmares", "Repressed Memories", "Stalker"],
        ["Crafty", "Occult Library", "Dabbler in the Occult", "Dreamer", "Enhanced Awareness", "Exorcist", "Magical Intuition", "Thirst for Knowledge"],
        ["all black", "suit and trenchcoat", "hippie", "occult symbolism", "casual", "tattered", "new age"],
        ["bony", "pale", "bearded", "disfigured", "serene", "intense"],
        ["dark", "feverish", "knowing", "hollow", "bright"],
        ["thin", "stooped", "vital", "frail", "marked"],
    ),
    "The Prophet": A(
        ["Priest", "Pastor", "Imam", "Rabbi", "Sect leader", "Sect member", "Sect escapee",
         "Prophet", "Medium", "Witch", "Preacher", "Healer", "Missionary", "Seer", "Cultist",
         "Idolater", "Iconoclast", "Elder", "Oracle", "Guru"],
        ["Chosen One", "Forbidden Knowledge", "Guardian", "Occult Experience", "Visitations"],
        ["Cursed", "Fanatic", "Harassed", "Involuntary Medium", "Sexual Neurosis", "Stalker"],
        ["Charismatic Aura", "Cult Leader", "Enhanced Awareness", "Exorcist", "Lay on Hands", "Voice of Insanity", "Divine Champion", "Good Samaritan"],
        ["suit", "clerical robes", "orthodox", "bohemian", "casual", "street", "strange", "worn"],
        ["handsome", "smooth", "childlike", "dominant", "aristocratic", "open", "ascetic"],
        ["cheerful", "burning", "kind", "mad", "compassionate", "empty"],
        ["solid", "gaunt", "imposing", "soft", "upright"],
    ),
    "The Ronin": A(
        ["Contract killer", "Hitman", "Special agent", "Special ops", "Military experiment",
         "Sniper", "Spree killer"],
        ["Curse", "Guardian", "Occult Experience", "Victim of Medical Experiments", "Visitations"],
        ["Cursed", "Haunted", "Marked", "Nemesis", "Nightmares", "Wanted"],
        ["Weapon Master", "Chameleon", "Exit Strategy", "Manhunter", "Sixth Sense", "Lightning Fast", "Sniper", "Jaded"],
        ["suit", "discreet", "black", "worn", "concealing", "extravagant", "practical"],
        ["emaciated", "expressionless", "mundane", "friendly", "scarred", "tough", "pretty"],
        ["grim", "appraising", "cool", "obscured", "melancholy", "dead"],
        ["compact", "lethal", "average", "sinewy", "still"],
    ),
    "The Scientist": A(
        ["Doctor", "Psychologist", "Surgeon", "Inventor", "Engineer", "Technician", "Therapist",
         "Physicist"],
        ["Forbidden Knowledge", "Mental Illness", "Responsible for Medical Experiments", "Returned from the Other Side", "Victim of Medical Experiments"],
        ["Bad Reputation", "Experiment Gone Wrong", "Fanatic", "Mental Compulsion", "Repressed Memories", "Wanted"],
        ["Battlefield Medicine", "Inventor", "Scientist", "Enhanced Awareness", "Genius", "Implanted Messages", "Arcane Researcher", "Workaholic"],
        ["suit", "worn and dirty", "casual", "practical", "lab coat", "stained", "neat"],
        ["worn", "square", "scarred", "bony", "exhausted", "serious"],
        ["calculating", "tired", "bright", "feverish", "distant"],
        ["soft", "stooped", "fit", "frail", "average"],
    ),
    "The Seeker": A(
        ["Student", "Unemployed", "Blogger", "Hacker", "Activist", "Academic", "Researcher",
         "Parapsychologist", "Author", "Journalist", "Thief", "Medium", "Conspiracy Theorist"],
        ["Family Secret", "Forbidden Knowledge", "Guardian", "Occult Experience", "Strange Disappearance"],
        ["Cursed", "Haunted", "Nightmares", "Repressed Memories", "Stalker", "Wanted"],
        ["Parkour", "Access the Dark Net", "Keen-Eyed", "Hacker", "Prepared", "Enhanced Awareness", "Stubborn", "Endure Trauma"],
        ["nerdy", "second-hand", "leather", "alternative", "casual", "durable", "ripped"],
        ["wrinkled", "lively", "cute", "pale", "grim", "innocent"],
        ["clear", "hard", "tired", "bloodshot", "curious", "suspicious"],
        ["lanky", "sinewy", "robust", "fragile", "chubby", "youthful"],
    ),
    "The Veteran": A(
        ["Special agent", "Military soldier", "Street soldier", "Mercenary", "MMA fighter",
         "Military officer", "Security guard", "Body guard", "Hitman", "War refugee",
         "Military police", "Retiree", "Homeless vet"],
        ["Guilty of Crime", "Returned from the Other Side", "Victim of Crime", "Victim of Medical Experiments", "Visitations"],
        ["Drug Addict", "Haunted", "Nightmares", "Phobia", "Repressed Memories", "Stalker"],
        ["Hunter", "Instinct", "Survivalist", "Voice of Pain", "Martial Arts Expert", "Officer", "Dead Shot", "Hardened"],
        ["street", "athletic wear", "blood-stained", "casual", "camo", "uniform", "practical"],
        ["hard", "coarse", "scarred", "weathered", "fragile", "harsh", "disfigured"],
        ["hardened", "dead", "desolate", "burning", "sorrowful", "angry", "commanding"],
        ["compact", "hardy", "scarred", "huge", "limber", "muscular", "sinewy"],
    ),
}

ARCHETYPES["The Sleeper"] = {
    "occupations": SLEEPER_JOBS,
    "dark_secrets": list(DARK_SECRETS),
    "auto_disadvantage": None,
    "disadvantages": list(DISADVANTAGES),
    "advantages": [],
    "clothes": ["mainstream", "hipster", "proper", "athletic wear", "jeans", "suit", "trendy", "bohemian", "nerdy", "normcore"],
    "face": ["cute", "tired", "forced smile", "rosy", "hard", "pale", "pretty", "soft", "round"],
    "eyes": ["avoidant", "large", "cheerful", "innocent", "intense", "drowsy", "confused", "bored"],
    "body": ["thin", "muscular", "chubby", "tall", "short", "lean", "strong", "jittery"],
    "relations": [],
    "distractions": list(DISTRACTIONS),
    "sleeper": True,
}


def _merge_archetype_extras() -> None:
    """Overlay LOOKS / PC Relations / Distractions from Archetypes.pdf onto ARCHETYPES."""
    path = Path(__file__).with_name("kult_archetype_extras.json")
    try:
        raw = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return
    if not isinstance(raw, dict):
        return
    for name, extra in raw.items():
        arch = ARCHETYPES.get(name)
        if not arch or not isinstance(extra, dict):
            continue
        for key in ("clothes", "face", "eyes", "body", "relations", "distractions"):
            vals = extra.get(key)
            if isinstance(vals, list) and vals:
                arch[key] = [str(v).strip() for v in vals if str(v).strip()]


def _merge_archetype_lists() -> None:
    """Overlay Occupation / Dark Secret / Disadvantage / Advantage lists from Archetypes.pdf."""
    path = Path(__file__).with_name("kult_archetype_lists.json")
    try:
        raw = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return
    if not isinstance(raw, dict):
        return
    for name, extra in raw.items():
        arch = ARCHETYPES.get(name)
        if not arch or not isinstance(extra, dict):
            continue
        for key in ("occupations", "dark_secrets", "disadvantages", "advantages"):
            vals = extra.get(key)
            if isinstance(vals, list):
                arch[key] = [str(v).strip() for v in vals if str(v).strip()]
        if "auto_disadvantage" in extra:
            arch["auto_disadvantage"] = extra.get("auto_disadvantage")
        if "sleeper" in extra:
            arch["sleeper"] = bool(extra.get("sleeper"))


_merge_archetype_extras()
_merge_archetype_lists()


def _pick(seq, wanted, catalog=None):
    """Prefer an explicit pick from the archetype list or full catalog; else random from seq.

    ``__NONE__`` skips the roll and returns None.
    """
    if wanted == "__NONE__":
        return None
    if wanted and wanted not in ("", "__RANDOM__"):
        if wanted in seq:
            return wanted
        if catalog and wanted in catalog:
            return wanted
    if not seq:
        return None
    return random.choice(seq)


def _picks(seq, n, wanted, catalog=None):
    """Resolve up to ``n`` trait slots.

    Each entry in ``wanted`` is one slot: ``__NONE__`` skips, a named trait is kept,
    and ``None`` / ``__RANDOM__`` / empty rolls from ``seq`` (or ``catalog``).
    """
    slots = list(wanted or [])[:n]
    while len(slots) < n:
        slots.append(None)
    chosen: list[str] = []
    pool = list(seq)
    for w in slots:
        if w == "__NONE__":
            continue
        if w and w not in ("", "__RANDOM__"):
            if w in chosen:
                continue
            if w in pool:
                chosen.append(w)
                pool.remove(w)
            elif catalog and w in catalog:
                chosen.append(w)
            continue
        if pool:
            x = random.choice(pool)
            pool.remove(x)
            chosen.append(x)
    return chosen


def _trait_line(name: str, descriptions: dict[str, str]) -> str:
    desc = descriptions.get(name)
    return f"{name} — {desc}" if desc else name


def fmt(n: int) -> str:
    return f"+{n}" if n > 0 else str(n)


def generate(
    archetype_name: str | None = None,
    occupation: str | None = None,
    dark_secret: str | None = None,
    dis1: str | None = None,
    dis2: str | None = None,
    adv1: str | None = None,
    adv2: str | None = None,
    adv3: str | None = None,
    influence: str | None = None,
    name: str | None = None,
    char_type: str = "PC",
    attr_scores: dict[str, Any] | None = None,
) -> dict[str, Any]:
    keys = list(ARCHETYPES)
    freehand = archetype_name in ("__NONE__", "")
    if freehand:
        arch_key = "Freehand"
        arch = {
            "occupations": list(SLEEPER_JOBS),
            "dark_secrets": list(DARK_SECRETS),
            "disadvantages": list(DISADVANTAGES),
            "advantages": list(ADVANTAGES),
            "auto_disadvantage": None,
            "clothes": ["everyday", "casual", "worn", "proper", "street", "suit"],
            "face": ["ordinary", "tired", "sharp", "soft", "scarred", "handsome"],
            "eyes": ["watchful", "tired", "kind", "hard", "curious", "empty"],
            "body": ["average", "thin", "stocky", "athletic", "bent", "tall"],
            "relations": [],
            "distractions": [],
            "sleeper": False,
        }
    elif archetype_name in ARCHETYPES:
        arch_key = archetype_name
        arch = ARCHETYPES[arch_key]
    else:
        arch_key = random.choice(keys)
        arch = ARCHETYPES[arch_key]
    sleeper = bool(arch.get("sleeper"))

    if occupation == "__NONE__":
        job = "None"
    elif occupation and occupation not in ("", "__RANDOM__"):
        job = occupation
    elif arch.get("occupations"):
        job = random.choice(arch["occupations"])
    else:
        job = "Unspecified"
    secret = _pick(arch["dark_secrets"] or list(DARK_SECRETS), dark_secret, DARK_SECRETS)
    if secret is None:
        secret = "None"
    auto = arch.get("auto_disadvantage")
    extra_n = 1 if auto else 2
    extras = _picks(arch["disadvantages"] or list(DISADVANTAGES), extra_n, [dis1, dis2], DISADVANTAGES)
    disadv = ([auto] if auto else []) + extras
    # Drop duplicate when a locked auto trait was also picked as an extra.
    seen: list[str] = []
    for d in disadv:
        if d not in seen:
            seen.append(d)
    disadv = seen
    advs = [] if sleeper else _picks(arch["advantages"] or list(ADVANTAGES), 3, [adv1, adv2, adv3], ADVANTAGES)

    attrs: dict[str, int] = {}
    if attr_scores:
        for key in list(PASSIVE) + list(ACTIVE):
            raw = attr_scores.get(key)
            if raw is None or str(raw).strip() in ("", "__NONE__", "__RANDOM__"):
                continue
            try:
                attrs[key] = int(str(raw).strip())
            except ValueError:
                continue
    if len(attrs) < len(PASSIVE) + len(ACTIVE):
        # Prefer Archetype focus for any unfilled Attributes; shuffle the rest.
        suggested = suggested_attribute_scores(arch)
        if (not freehand) and archetype_name and archetype_name in ARCHETYPES:
            for key, val in suggested.items():
                attrs.setdefault(key, int(val))
        else:
            for group, values in ((PASSIVE, PASSIVE_ARRAY), (ACTIVE, ACTIVE_ARRAY)):
                missing = [k for k in group if k not in attrs]
                if not missing:
                    continue
                pool = list(values)
                random.shuffle(pool)
                # Keep values already taken out of the pool when possible.
                taken = [attrs[k] for k in group if k in attrs]
                for t in taken:
                    if t in pool:
                        pool.remove(t)
                while len(pool) < len(missing):
                    pool.append(0)
                for key, val in zip(missing, pool):
                    attrs[key] = int(val)

    clothes = random.choice(arch["clothes"]) if arch.get("clothes") else "ordinary"
    face = random.choice(arch["face"]) if arch.get("face") else "unremarkable"
    eyes = random.choice(arch["eyes"]) if arch.get("eyes") else "watchful"
    body = random.choice(arch["body"]) if arch.get("body") else "average"
    looks = f"{clothes} clothes; {face} face; {eyes} eyes; {body} body"
    display_name = (name or "").strip() or random.choice(NAMES)
    has_secret = bool(secret) and secret not in ("None", "__NONE__")
    drive = DRIVES.get(secret, "Stay ahead of whatever is coming.") if has_secret else ""
    secret_desc = DARK_SECRET_DESCRIPTIONS.get(secret, "") if has_secret else ""

    inf_name = None
    inf_txt = None
    if influence and influence not in ("", "__NONE__", "__RANDOM__"):
        if influence in INFLUENCES:
            inf_name, inf_txt = influence, INFLUENCES[influence]
    elif influence == "__RANDOM__":
        inf_name = random.choice(list(INFLUENCES))
        inf_txt = INFLUENCES[inf_name]

    rel_opts = [str(r).strip() for r in (arch.get("relations") or []) if str(r).strip()]
    pc_relation = random.choice(rel_opts) if rel_opts else None
    relations_bits = []
    if pc_relation:
        relations_bits.append(f"PC Relation: {pc_relation}")
    relations_bits.append(
        "Also decide three extra Relations: one Neutral (0), one Meaningful (+1), one Vital (+2)."
    )
    if not pc_relation:
        relations_bits.append(
            "If you already know another PC, pick an archetype relation from the book."
        )
    relations = " ".join(relations_bits)

    dist = None
    if sleeper:
        dist_opts = [str(d).strip() for d in (arch.get("distractions") or DISTRACTIONS) if str(d).strip()]
        dist = random.choice(dist_opts) if dist_opts else None

    notes_bits = [
        f"{arch_key}. Occupation: {job}.",
        f"Looks: {looks}.",
        "Passive attributes get +2 / +1 / +0 (Fortitude, Reflexes, Willpower).",
        "Active attributes get +3 / +2 / +1 / +1 / +0 / −1 / −2.",
        "Moves: 2d10 + attribute. 15+ success, 10–14 success with complication, −9 miss (GM Move).",
        "Start Composed. Four serious wounds (−1 ongoing) then a critical wound. Stabilise to stop the bleeding.",
    ]
    if has_secret:
        secret_note = f"Dark Secret — {secret}."
        if secret_desc:
            secret_note += f" {secret_desc}"
        if drive:
            secret_note += f" Drive: {drive}"
        notes_bits.append(secret_note)
    else:
        notes_bits.append("Dark Secret: None.")
    if disadv:
        notes_bits.append("Disadvantages: " + "; ".join(_trait_line(x, DISADVANTAGE_DESCRIPTIONS) for x in disadv))
    if advs:
        notes_bits.append("Advantages: " + "; ".join(_trait_line(x, ADVANTAGE_DESCRIPTIONS) for x in advs))
    if pc_relation:
        notes_bits.append(f"PC Relation (from Archetype): {pc_relation}")
    notes_bits.append(
        "Extra Relations: Neutral (0), Meaningful (+1), Vital (+2)."
    )
    if sleeper:
        dist_txt = f"Distraction: {dist} (hours of it recovers +1 Stability). " if dist else ""
        notes_bits.append(
            f"Sleeper: no starting Advantages. The Dark Secret is forgotten until you awaken. "
            f"{dist_txt}"
            f"Advancement 1–5: remember a fragment of the secret. 6: awaken — pick an Aware Archetype and three of its Advantages."
        )
        notes_bits.append("Discuss with the table before mixing Sleepers with Aware PCs.")
    if inf_name:
        notes_bits.append(f"Optional Influence shadowing this story: {inf_name} ({inf_txt}). GM tool, not a PC trait.")
    if char_type == "NPC":
        notes_bits.append("NPC: the GM can treat them as a Threat with a Principle instead of a full sheet.")

    if has_secret:
        secret_block = f"{secret}"
        if secret_desc:
            secret_block += f"\n{secret_desc}"
        if drive:
            secret_block += f"\nDrive: {drive}"
        if sleeper:
            secret_block += "\n(Forgotten while asleep.)"
    else:
        secret_block = "None"

    sheet: dict[str, Any] = {
        "appearance": looks,
        "Appearance": looks,
        "dark_secrets": secret_block,
        "disadvantages": (
            "\n".join(_trait_line(x, DISADVANTAGE_DESCRIPTIONS) for x in disadv)
            if disadv
            else "None"
        ),
        "advantages": (
            "None at start (Sleeper)."
            if sleeper
            else (
                "\n".join(_trait_line(x, ADVANTAGE_DESCRIPTIONS) for x in advs)
                if advs
                else "None"
            )
        ),
        "relations": relations,
        "stab_tier_1": "on",
        "occupation": job,
    }
    if dist:
        sheet["distraction"] = dist
        sheet["Distraction"] = dist
    for k, v in attrs.items():
        sheet[f"attr_{k}"] = fmt(v)
        sheet[k] = fmt(v)

    return {
        "name": display_name,
        "game": GAME,
        "char_type": char_type if char_type in ("PC", "NPC") else "PC",
        "career": f"{arch_key} — {job}",
        "health": "Unwounded",
        "stress": "Composed",
        "notes": "\n".join(notes_bits),
        "sheet": sheet,
    }
