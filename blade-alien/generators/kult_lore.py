"""
Kult: Divinity Lost — shared GM lore dossiers for Stories prompts.

Summaries for Archons, Death Angels, Creatures, and Kult Cults drawn from
Beyond the Veil / Dream / Madness / Passion, Inferno, Metropolis, Elysium,
Gaia, The Illusion, and The Underworld. GM-only; accurate paraphrases, not
verbatim copyrighted text. Higher Powers stay behind the Illusion.
"""
from __future__ import annotations

from typing import Optional, Sequence

# --- Archons / Death Angels (Beyond the Veil) ---

ARCHON_DOSSIERS: dict[str, str] = {
    "Kether": (
        "Principle: Hierarchy. Titles: The Divine Ruler / The Crown / The First / The Faceless. "
        "Embodies rigid top-down power — one rules all. Influence rides kings, dictators, corporate "
        "executives, Catholic hierarchy; historic peak in feudal eras and imperial China; weakened "
        "after Enlightenment/Industrial Revolution; still grips authoritarian states (e.g. China, "
        "North Korea). Manipulation of Elysium: sacred oaths, blood lineage, iron-fist leaders, "
        "and hierarchical machinery that make obedience feel ordained. Awaits Demiurge’s return "
        "and a new feudal age; many servants grow passive or break away. "
        "Servants/clergy: Chayot Ha Kodesh; Lictors; O Luong. Shadow: Death Angel Thaumiel. "
        "Enemies: mainly Malkuth (rebel), also Tiphareth and Yesod’s fragments; past friction with "
        "Binah/Netzach. Allies: Geburah (and Hod before Hod’s fall)."
    ),
    "Chokmah": (
        "Principle: Submission. Titles: The Patriarch / Lord of Prayers / The Thousand-Headed God. "
        "Once used religion and divine delusion to enslave humanity. Influence woven into prayer, "
        "cathedrals, temples, scriptures worldwide — Middle East strong; many imams/rabbis as "
        "lictors; also Catholic Church. Peak in Middle Ages; Citadel emptied after conflict with "
        "Kether; lately gaining again as fear drives people back to false gods, fanatic prayer, "
        "and holy violence. Manipulation of Elysium: myths and hellfire that keep souls kneeling "
        "instead of facing Truth. "
        "Servants/clergy: loyal Ophanim; religious lictors still spreading his word. "
        "Shadow: Death Angel Chagidiel. Enemies: Kether. Allies: none while weakened."
    ),
    "Binah": (
        "Principle: Community. Titles: The Black Madonna / The Great Mother / Matriarch of Blood "
        "Lineage. Will runs through kinship, blood sanctity, family honor, and the many over the "
        "individual. Strong where tribalism/family ideology persist — Middle East, Africa, Eastern "
        "Europe, Latin America, China, US South; Russia rebounding; Roma reverence. After "
        "Chokmah’s fall she weaponizes religion; socialism/nationalism once served her; "
        "individualism and capitalism wound her. Manipulation of Elysium: lineage rites, "
        "conservative politics, and family decree that punish deviation. "
        "Servants/clergy: loyal Erelim (Eralim); human-made lictors; blood-bound families giving "
        "firstborn. Shadow: Death Angel Sathariel. Enemies: Malkuth, Tiphareth; past war with "
        "Kether over noble houses; friction with Netzach. Allies: Geburah."
    ),
    "Chesed": (
        "Principle: Safety. Titles: The Helper / The Merciful One / The Martyr. "
        "Tasked with false security so humanity thrived in captivity — routines, traditions, "
        "predictable life, harvests, healing, compassion that soothed spiritual slumber. Worked "
        "with Malkuth to make the physical world endurable. First target of Malkuth’s revolt; "
        "annihilated — Citadel razed, West African seat Nywere erased from history; crack in the "
        "Illusion that cannot be repaired. Residual myths around charities/aid orgs are likely "
        "echoes only. "
        "Servants/clergy: few remaining Hashmallim; nature-linked healers and helpers (mostly gone). "
        "Shadow: Death Angel Gamichicoth. Enemies/Allies: none (destroyed)."
    ),
    "Geburah": (
        "Principle: Law. Titles: The Judge / The Gatekeeper / Labyrinth of Laws. "
        "Center of bureaucracy, surveillance, courts, law firms, police, intelligence, and "
        "regulations that ensnare. Conservative force enforcing norms regardless of justice; "
        "harasses and breaks dissenters via agencies. Historically weaker under aristocracy/"
        "Church; surged with 19th-century nation-states and bureaucracy. Aspires to be the new "
        "Demiurge via an efficient cage. Manipulation of Elysium: mazes of law and paperwork "
        "that crush See Through the Illusion under procedure. "
        "Servants/clergy: Seraphim; high-position lictors (judges, chiefs of police, lawyers). "
        "Shadow: Death Angel Golab. Enemies: Tiphareth, Netzach, especially Malkuth. "
        "Allies: much in common with Kether."
    ),
    "Tiphareth": (
        "Principle: Allure. Titles: The Coordinator / The Beguiler / The Spider in the Web. "
        "Coordinates others under Demiurge’s will; now among the strongest via intrigue. "
        "Omnipresent in media, advertising, Internet, celebrity, pop, games — lust, yearn, "
        "dream, forget the real. Sheltered fallen Yesod in Elysium; together they reshape the "
        "Illusion; she plans to enslave him later. Former ally of Malkuth until her grip on the "
        "Illusion grew. Manipulation of Elysium: unattainable beauty/perfection ideals that "
        "keep humans chasing instead of waking. "
        "Servants/clergy: media/Internet-star lictors; few remaining Malakhim. "
        "Shadow: Death Angel Togarini. Enemies: open conflict with Geburah and Netzach; "
        "strained with other Archons. Allies: Yesod (subordinated)."
    ),
    "Netzach": (
        "Principle: Victory. Titles: The Victor / The Endurer / The Eternal / The Conqueror. "
        "Essence of conquest; former Demiurge general now seeking the empty throne via military, "
        "private armies, mercenaries, guerrillas, state terror. Strongest in US/Israel/Europe; "
        "growing in China/Russia against Kether/Binah. Peak after WWII Allies’ victory. Hates "
        "Malkuth primarily; also Tiphareth/Yesod for undermining him. Manipulation of Elysium: "
        "war agendas sold as necessary crusades that feed meat grinders and drown awakening "
        "in patriotic noise. "
        "Servants/clergy: general/admiral lictors; blood-maddened Elohim. "
        "Shadow: Death Angel Hareb-Serap (Harep-Serap). Enemies: Malkuth, Tiphareth, Yesod, "
        "Death Angels; opportunistic hostility to any rival. Allies: whoever serves the next victory."
    ),
    "Hod": (
        "Principle: Honor. Titles: Father of Honor / The Punisher / The Enlightened. "
        "Burdened humanity with honor — duel, blood feud, ritual suicide, killing for reputation. "
        "Overthrown after Demiurge’s disappearance when he refused to yield; Citadel desolate; "
        "many servants suicided or cling to oaths. Faded in much of the West; still corrupts "
        "Middle East, large parts of Africa/Asia (India, Pakistan, Japan). Manipulation of "
        "Elysium: unwritten honor codes that turn slight into sacred violence. "
        "Servants/clergy: few stubborn honor-bound lictors and cults. "
        "Shadow: Death Angel Samael. Enemies: Malkuth, Tiphareth, Netzach, Binah. "
        "Allies: Chokmah and Kether."
    ),
    "Yesod": (
        "Principle: Avarice. Titles: The Founder / The Greedy / Marshal of Cogwheels. "
        "Insatiable hunger for property and more. Suppressed by religion/feudalism until "
        "Industrial Revolution, colonialism, unshackled capitalism. Believed slain in Archon "
        "wars; Tiphareth hid him in Elysium — together they seize the Illusion; he wants "
        "enough power to re-incarnate in his Metropolis Citadel while she holds the leash. "
        "21st-century backlash when WTC (wound into him) fell. Strong in West and now China. "
        "Manipulation of Elysium: markets, contracts, and consumer hunger that replace divinity "
        "with acquisition. "
        "Servants/clergy: human proxies and Incarnates (many lictors wiped); few returning "
        "Cherubim. Shadow: Death Angel Gamaliel. Enemies: most Archons now that he lives. "
        "Allies: Tiphareth."
    ),
    "Malkuth": (
        "Principle: Conformity (Awakening). Titles: The Rebel / The Queen / Gaia’s Harnesser / "
        "The Physical World. Tamed Gaia and fused other Principles into the Illusion’s prison — "
        "seasons, tides, night/day, tangible matter that made us forget divinity. After Demiurge "
        "vanished she revolted to liberate humanity: annihilated Chesed; war with Kether, "
        "Geburah, Netzach ever since; former ally Tiphareth now rival. Motives debated "
        "(Death Angel/Astaroth influence, love of humans, doom-currying, disgust). "
        "Manipulation of Elysium: magicians/scientists probing physical secrets (sometimes via "
        "atrocity), whistleblowers and prophets sabotaging other Archons toward enlightenment. "
        "Strongholds: Europe; regions of N. America/Asia; historic Islamic Enlightenment reach. "
        "Servants/clergy: few Ishim and Amentoraz; mostly empowered/transformed humans as "
        "lictors. Shadow: Death Angel Nahemoth. Enemies: Kether, Geburah, Netzach; Tiphareth. "
        "Allies: none."
    ),
}

DEATH_ANGEL_DOSSIERS: dict[str, str] = {
    "Thaumiel": (
        "Principle: Power. Titles: The Two-Headed One / The Twin God / The Inequitable Ruler. "
        "Might makes right — extreme individuality, seize power, trample below, court above, "
        "endure. Subjects locked in political meat-grinders; hierarchy in constant bloody flux. "
        "Grew when feudal hereditary order collapsed. Influence: unstable governments, "
        "entertainment, sports, organized crime, neo-nazi orgs, Wall Street/corps, down to "
        "street gangs and classrooms. Manipulation of Elysium: ambition that dissolves moral "
        "barriers and turns every institution into a ladder of predation. "
        "Servants/clergy: Nepharites; Razides; Army of the Tormented. Shadow: Archon Kether. "
        "Enemies: Hareb-Serap, Golab; fears Netzach. Allies: opportunistic (sometimes Chagidiel)."
    ),
    "Chagidiel": (
        "Principle: Abuse. Titles: The Blood-Stained Patriarch / The Empty Word / The Corruptor. "
        "Targets the young and innocent — trauma as governing Principle; some victims become "
        "perpetrators/apostles. Corrupts adults’ forbidden desires toward children; footholds "
        "in abusive ‘discipline’ media, orphanages, trafficking, cults, and parents humiliating "
        "kids online. Always strong; servants now networked. Manipulation of Elysium: domestic "
        "and institutional abuse that tears childhood into Inferno while the ordinary family "
        "face holds. "
        "Servants/clergy: Nepharites; Abominations; Nightmare creatures; Chagidiel’s children; "
        "Apostles of Atrocities. Shadow: Archon Chokmah. Enemies: hates Astaroth. "
        "Allies: Thaumiel, Gamaliel."
    ),
    "Sathariel": (
        "Principle: Exclusion. Titles: The Devouring Mother / Keeper of Secrets / Princess of "
        "Angst / Nine Moons / Goddess of Destiny. Binah’s shadow — seeks outcasts, suicidal, "
        "self-destructive; feeds melancholy with bliss of nothingness; tied to Underworld, "
        "Labyrinth, Abyss. Loners over organized cults (though suicide pacts/death cults arise). "
        "Servants arm the wounded to lash outward while darkness eats them. Influence: anyone "
        "who feels rejected or meaningless — everywhere. Manipulation of Elysium: isolation "
        "and despair that look like private mental health crises, not cosmology. "
        "Servants/clergy: Nepharites; Razides; lonely worshipers. Shadow: Archon Binah. "
        "Enemies/Allies: too disorganized to keep either."
    ),
    "Gamichicoth": (
        "Principle: Fear. Titles: Gha’agsheblah / The False Helper / The Gorger / The Agitator. "
        "Spreads alarm, mistrust, xenophobia; simple answers (immigrants, politicians, collapse) "
        "that freeze growth. Strongest in conservative middle class fearing lost ideals — racist "
        "orgs, paramilitaries, neo-fascists, patriarchal panic. Power surged with news/social "
        "media; servants gossip, propagate, commit hate violence, shapeshift fear. Magicians "
        "sometimes study him to weaponize collective dread. Manipulation of Elysium: tabloid "
        "terror and conspiracy that keep Sleepers clutching false safety (Chesed’s ruined shadow). "
        "Servants/clergy: Nepharites; Razides; fear spirits; shapeshifters. Shadow: Archon Chesed. "
        "Enemies: Malkuth opposes his spread. Allies: none (obeys Astaroth)."
    ),
    "Golab": (
        "Principle: Torment. Titles: The Torturer / Golachab / Screams of the Abyss / The Burning "
        "One. Herald of unbridled sadism — fans fantasy of harm into action; servants thrill on "
        "victims’ pain (from bruise-less degradation to vivisection). Honored via extreme SM, "
        "body mod, mutilation; permeates torture/execution media. Strong in crime, military, "
        "terror, prisons, psych wards. Manipulation of Elysium: institutional and private "
        "cruelty framed as discipline, interrogation, or kink until Inferno shows. "
        "Servants/clergy: Nepharites; Razides; Excrucies; Voice of Pain. Shadow: Archon Geburah. "
        "Enemies: Thaumiel, Hareb-Serap. Allies: Astaroth."
    ),
    "Golachab": (
        "Principle: Torment. Alternate name/title for Golab (The Torturer / Screams of the Abyss). "
        "Same Death Angel — unbridled sadism, torture-euphoria, and torment as path into Inferno. "
        "Use Golab’s clergy, spheres (prisons, military, crime, psych wards), and Geburah-shadow "
        "dynamics. Do not treat Golachab as a separate Principle unless the table’s heresy says so."
    ),
    "Togarini": (
        "Principle: Compulsion. Titles: The Laughing One / Whirl of Black / Vril / Thagirion / "
        "Black Sun / Protector of Death Magicians / The Noble Dead. Stirs macabre art that "
        "tears the Illusion — melodies, images, puzzle boxes into Inferno; drives artists into "
        "madness; binds souls to rotting bodies; laughs when terror kills. Weaker DA focused "
        "on devoted few; rising as grotesque art spreads; magicians sacrifice for his lighthouse "
        "beam that lets them live ‘in the moment’ only after submission. Ignores most Archon/"
        "DA intrigue. Manipulation of Elysium: galleries, music, body art, and occult fashion "
        "that look edgy until the veil peels. "
        "Servants/clergy: creative Nepharites; mad artists; undead horrors. Shadow: Archon "
        "Tiphareth. Enemies: Tiphareth. Allies: walks alone."
    ),
    "Hareb-Serap": (
        "Principle: Conflict. Titles: Raven of the Battlefield / Father of Carnage / Nightmare "
        "Sea / A’arab Zaraq. Feeds on war’s atrocities and the fight itself (unlike Netzach’s "
        "victory). Servants spark friction into blood feuds; Illusion tears and Inferno floods "
        "the field. Strongholds: Middle East, Africa, parts of Asia; war zones and gang turf; "
        "Principle can stir in anyone. Manipulation of Elysium: endless cycles of violence "
        "sold as necessity, revenge, or identity until the seam opens. "
        "Servants/clergy: Razides; Nepharites; Oaxici. Shadow: Archon Netzach. "
        "Enemies: Golab; seeks to outmaneuver Thaumiel. Allies: none."
    ),
    "Samael": (
        "Principle: Vengeance. Titles: The Avenger / Father of the Blood Angels / Caliph of a "
        "Thousand Tears / Wrath of Madness / God’s Poison. No slight too small — passion "
        "murders to century-spanning schemes; generations punished for forgotten affronts; "
        "souls hunted across rebirths. Dark intellect mistaken for megalomania; madness becomes "
        "wisdom under his grip. Weakened by modern bans on duel/feud; still strong in honor/"
        "violence orgs (mafia, gangs, terror, cults) and vengeful individuals. Magicians seek "
        "his dark brilliance. Manipulation of Elysium: personal grudges and honor codes that "
        "look mundane until Inferno’s bill comes due. "
        "Servants/clergy: Nepharites; Razides; avenging BeneiHa’Elohim. Shadow: Archon Hod. "
        "Enemies: most avoid becoming one. Allies: Astaroth when convenient."
    ),
    "Gamaliel": (
        "Principle: Desire (Lust). Titles: Perverted Sexuality / Father of Abominations / "
        "The Obscene One / Dark Side of the Moon. Twists carnal desire toward passion–suffering–"
        "death; woven into porn, trafficking, strip clubs, hidden web, Limbo dreams. Path toward "
        "divinity that usually ensnares seekers. Tech unshackled perversions; influence rising; "
        "gateways to his Inferno Citadel in squalid sex spaces. Manipulation of Elysium: "
        "shameful appetites and commercial sex that feel private/vice until the Principle owns them. "
        "Servants/clergy: Nepharites (dark pleasure/torture); Creatures of Passion; twisted "
        "offspring; perverted Razides. Shadow: Archon Yesod. Enemies/Allies: none (acts alone)."
    ),
    "Nahemoth": (
        "Principle: Discord. Titles: The Tarnished World / Nocturnal Woman / Shadow of Earth / "
        "Lilith. Spaces between Malkuth’s ordered pieces — chaos, storms, revolutions; unbridled "
        "Gaia; night and dreams; primal fear of wilderness and sea. Also thrives in pollution, "
        "radiation, industrial rot, toxic births, drowned dead, storm-demons. Second only to "
        "Malkuth in understanding Elysium’s prison; opens gateways for other Death Angels and "
        "Astaroth as nature swells/rots. Once dark goddess of many names; growing again as "
        "Illusion fails. Manipulation of Elysium: natural disaster, eco-horror, and ‘haunted "
        "waste’ that look like climate/crime until Gaia’s discord shows. "
        "Servants/clergy: haunting Nepharites; deformed Razides; site-bound grotesque "
        "abominations. Shadow: Archon Malkuth. Enemies/Allies: mostly ignored (alien agenda)."
    ),
}

# --- Creatures (by catalog label; disambiguate Wild Beast via group) ---

CREATURE_DOSSIERS: dict[str, str] = {
    'Acrotides': '[Metropolis] Veiled skeletal servants in Archon Citadel labyrinths — bone/cartilage, scythe-like Kirashts, incomprehensible blind loyalty. Metropolis clergy-adjacent; Archon name stays veiled.',
    'Akrasiel – the Sword of Hod': '[Elysium] Fallen BeneiHa’Elohim executioner of Hod — forgetful avenging angel; combat mastery, honor/vengeance pressure. May appear as relentless hunter tied to broken oaths. Hold choir/Archon names behind the Illusion.',
    'Alexandra Errante': '[Elysium] Privileged Barcelona Madness magician who blood-bound her borderline voices; travels on family money after institutionalizing her parents with painted horrors. Aspiring enlightened face — dangerous insight, not a Principle.',
    'Amenthills': '[Metropolis] can be found gliding between the abandoned houses. They appear weightless, ethereal, dancing on the gentle winds. If touched, their skin falls apart like dried petals and swirls away on the wind in tiny bits. They mumble commands, proclamations, and lies, repeated like mantras. In deserted hangars, the Constructors stand silently in endless lines, collecting dust.',
    'Amentoraz': '[Beyond Madness] Anguished Malkuth servant — shadow that haunts Elysium/Limbo, suffocating victims into madness. Alucinade pressure of being stalked spiritually.',
    'Azadaevae': '[The Underworld] Ethereal naked pale beings with pupil-less green eyes and euphoric illusion-dust; soulsight of past lives. Pre-enslavement kin of Metropolis Azghouls — beauty that makes others want to own them. Home: Underworld.',
    'Azghouls': '[Metropolis] The azghouls were our former slaves. An azghoul perceives a human being’s soul rather than the physical semblance. As such, they can still harbor fear, desire, or hatred towards a human being who has been born and died hundreds of times over in Elysium.',
    'Ašvieniai': '[Elysium] Iaineivša is the analogue, Ašvieniai is the digital. He is what has been, and she is what will be. Their song can be heard across the radio frequencies, meeting at 65.41 hertz. They dance over the roofs of the skyscrapers. One can read about him in stories from antiquity, and much is written about her on blogs and hidden online forums.',
    'BeneiHa’Elohim': '[Metropolis] This Angelic Choir was loyal to the fallen Archon Hod. Knit together by strong ties of etiquette and blood oaths, they served as guards and executioners. They were repudiated from the Demiurge’s throne after they were tricked into helping humans in our early history. They enmeshed their blood with us, gave us equipment and insights, and helped us understand our prison.',
    'Beryn': '[The Underworld] Underworld people/creature distinct from Azadaevae sheets nearby — use as Children of the Underworld contact/face in the depths (rites, guides, debts). Prefer strange customs and Underworld politics over surface folklore labels.',
    'Borderliners': '[The Illusion] Distorted humans in the Elysium–Metropolis borderland; animal hunger devours wanderers. Leaving Elysium wholly can make them Feral; some medicate back to mundane lives forever marked by Metropolis. Home: borderland.',
    'Cairath': '[The Underworld] Nightmarish amalgam of metal and integrated carcasses; fear-paralysis approach. Red Brotherhood can summon Zeloths/Cairath. Depth horror via tunnels — not open-street wildlife.',
    'Chagidiel’s Clergy': '[Inferno] Chagidiel’s proclaimers keep their acolytes and apprentices naked and chained like animals. Many of these are children who lived in abject wretchedness before being offered a chance to enter the sacred order. Those who are initiated are exposed to innumerable physical and mental assaults, cruel operations, and constant brain-washing.',
    'Chayot Ha Kodesh': '[Metropolis] The most powerful of the Angelic Choirs are sworn to Kether. They maintain the Demiurge’s abandoned throne and proclaim His power and exclusive right to rule. Their songs sound through the worlds and make lower creatures tremble before the power of the Demiurge. They stood the closest to heavenly fire, so they also fell the furthest during the Schism.',
    'Cherubim': '[Metropolis] This Angelic Choir was placed under the fallen Archon Yesod, acting as servants and governors. They managed all practical affairs and made sure the aging and complex machinery functioned, assuring the Illusion remained strong. Seldom were they granted the honor of standing before the Demiurge’s throne, and therefore his fall was not as devastating for them.',
    'Civilian': '[Elysium] Typical Western sleeper — everyday man/woman kept by routine. Use as Illusion texture and witness; not a threat sheet unless madness/passion tears them.',
    'Constructors': '[Metropolis] stand silently in endless lines, collecting dust. Mechanical guards created for war and destruction, they are now rusted relics with brilliant intellects locked in immobile bodies. The Magistrates sleep in Metropolis’ subterranean crypts and catacombs or away in the sealed chambers of its stately towers.',
    'Crustacz': '[Metropolis] Fly-like human-faced scavengers (~0.5m) with trailing yellow-grey wings; Abyss crevice nesters; anesthetic sting then eggs in living flesh. Eternal City vermin.',
    'Curatorids': '[Metropolis] chose our slaves, then tested and modified them. Half their bodies are mechanical with built-in instruments to measure, heal, and adjust the anatomy of slaves, as well as correct aspects their owner wanted altered. They still carry out their experiments when possible.',
    'Damned Legionnaire': '[Inferno] War-dead souls remade in Inferno’s purgatories — broken bodies, archaic uniforms/weapons, apathetic speech. In Elysium: rough, distant veterans. Emotionless even in slaughter; Inferno infantry, not named Death Angels.',
    'Darthea': '[Beyond Passion] Dream/madness sex-abomination that seeds victims in sleep; victim stays aware except sexuality is owned. Can birth into a full Libith via grotesque emergence. Passion-corruption, not Underworld fauna — despite catalog grouping.',
    'Eldermensch': '[Elysium] Lictor spies in elderly guise — kill a senior, wear the skin; dusty true form with rattling joints and razor teeth. Curiosity is disease; unanswered questions turn cruel. Nosy neighbor face.',
    'Elohim': '[Metropolis] Loyal to Netzach, the Elohim were the Angelic Choir containing the most powerful warriors. They annihilated everything the Demiurge directed His will against. In the war between the Archons, the Elohim committed the most dreadful deeds against their brothers and sisters.',
    'Ephoria': '[Metropolis] were once beautiful beyond words, and formed pacts with us to conserve their beauty. Now, their skin is droopy and doughy, infections festering in folds and cavities, exuding a repugnant stench. It is as though their bodies have melted and decayed, draped over a skeleton that remains impossibly upright, a wax doll held over a hot flame.',
    'Erelim': '[Metropolis] The Angelic Choir who served the Archon Binah, the Erelim are worshippers and guardians of the Holy Blood and sacred genealogies. Their past duty was to punish any who went against the sanctity of Family and find infants who bore the taint of Awakening within their hearts. These children were stolen from their families and stored in blood-filled, copper urns sealed with holy runes.',
    'Erinyes': '[Metropolis] Airborne biomechanical scavengers across Metropolis — pick carcasses and wanderers from above. Savage Beast ecology of the Eternal City.',
    'Eva Graue': '[Beyond Passion] A perpetually young pornstar who is known on the web for her site (evagraue.com), where she publishes photos and films, as well as encourage her fans to pay for private webcam shows or online meetings. She is active on Twitter, Facebook, Google+, Renren, Youku, and other social media all across the world.',
    'Fallen Angels': '[Elysium] Metropolis refugees — mangled, despondent after slaughtering kin and losing the Demiurge. Fill the void with prayer, drink, drugs, TV motels, or predation. Homeless/psych-ward faces before angelic truth.',
    'Famaria': '[The Underworld] Famaria are clad in stately, ceremonial robes, whose trains are carried by slaves. They are armed with alien and archaic weapons that drip with venom. They are one of the oldest existing families, and some say they were the original architects and builders of Ktonor. They openly oppose the Biomechanical Keepers.',
    'Ferocco': '[Metropolis] Ambush predators that linger motionless then strike; Metropolis hunt fauna. Ruin-stalker face for Eternal City travel.',
    'Gamaliel’s Clergy': '[Inferno] Gamaliel’s clergy seek the mysteries hidden within the darkest desires, finding them in sweaty bodies, penetration, sensual blessings, and precious bodily fluids. They let the flesh speak, believing their perverted enjoyment will lead them to divine insight. In Gamaliel’s labyrinth-like temples they maintain their vast harems, collecting the holy seed in jade vessels.',
    'Gamichicoth’s Clergy': '[Inferno] Whispers, secret signs, and occult symbols hide meaning in every word and act preached by Gamichicoth’s clergy. The clergy are the secretive diviners of the Death Angel’s will, trying to interpret his truths in dreams, numerology, and madness. Blind victims hear thousands upon thousands more lies, their ears filled with horror and mistrust and, thereafter, they are set free.',
    'Gang Member': '[Elysium] Charismatic ruthless crews in large cities — street Influence without naming Archons. Can be pure sleeper crime or a cult/Principle symptom.',
    'Golab’s Clergy': '[Inferno] With knives, pliers, hooks, and electrical apparatuses as their ceremonial tools and pain as their gospel, Golab’s clergy grace the faithful with the truths found in exquisite suffering. The sacred words are carved into flesh, blessed nails are hammered into skulls, and teeth are torn out with pliers and collected in sanctified bowls.',
    'Gransangthir': '[The Underworld] Massive leech-beasts of moist sewers; sacred commands bind the Red Brotherhood. Underworld Higher Being pressure — neighborhood cults, not street animals.',
    'Gynachids': '[Metropolis] Gynachids are solitary carnivores, which hunt in Metropolis and other worlds beyond the Illusion. They are vaguely anthropomorphic creatures, and can move on two or four legs. Their skin is dark grey and sticky, and their genitalia is a meandering, tentacle-like organ.',
    'Hafiz Wahidi': '[Inferno] Razide leading the Sacred Brotherhood in Elysium — strengthens Hareb-Serap’s Principles via terror networks, weapons, death-magic executions. Ordinary face: militant organizer; true razide form veiled.',
    'Hareb-Serap’s Clergy': '[Inferno] Their sacred shrouds cannot conceal the automatic weapons, the crooked swords, the grenades and the bayonets. For HarebSerap’s clergy, violence becomes a sermon of its own. Their will to fight and die for Hareb-Serap is unwavering. Devotedly, they fall to their knees and offer prayer to the Death Angel’s Citadel, wailing their hope of being accepted into his bosom.',
    'Harold Knight': '[Elysium] Named among Servants of the Archons (with lictors / Tiphany Reeder); no full sheet in the Beyond-/realm PDFs provided. Use as a human-facing Archon operator — credentials, influence, paperwork. ASK before inventing true form or stats.',
    'Hashmallim': '[Metropolis] The shattered and rare fragments remaining of this Angelic Choir were in service to Chesed, and have been distorted by madness. They were tasked with guarding humanity and lulling us into a false sense of security so we would not try to break the Illusion. They gave us closeness and warmth, consoling us with their bodies and words. They enchanted us with fairytales, delusions, and hope.',
    'Hassan al-Nuri': '[The Underworld] The head of one of Lebanon’s largest refugee camps, Hassan is – to a casual observer – an old man of Arabic descent, dressed in Western fashions. He uses the refugee camp, a place of despair and anger, to find new members for a cult of holy warriors, devoted to himself. He also finds those with suitable genetic material, which he then refines via imposed marriages.',
    'Iaineivša': '[Elysium] and Ašvieniai 13 What the Gods offer: Kill a person or a group of persons who are singled out. Knock out the electrical supply in a city. Give birth to a violent storm. Stoke the flames of wrath in a mob and direct it towards a target. Tear up the Illusion towards Gaia’s wilderness. Claw and distort a person’s memories.',
    'Ichtyria': '[Beyond the Dream / Limbo] Vortex-born Limbo myriapods with bony plates; parasitic wrap and leech-mouths; harm in Limbo can land in waking. Dream-ecology horror.',
    'Iramin-Sul': '[Gaia] Borderland god dancing moss/desert/ice with fettered slaves (humans, angels, deranged gods) forced to praise and sacrifice. Fascination with Elysium objects; enrage it and join the eternal dance as thrall. Hold god-name behind wilderness omens.',
    'Ishim': '[Metropolis] Subordinate to Malkuth, they were tasked with guarding humanity. They moved around in Elysium, observed us, searching for signs of our divinity, and enticing us away when they saw we were on to something. Ishim were vassals to the Egyptian dynasties, Roman senators, and Imperial advisors to China’s emperors. They indirectly commanded the lictors, who openly despised the Ishim.',
    'Jackals': '[Beyond Madness] Madness-warped packs on Illusion marches, instinctively bound to Death Angel Principles they cannot interpret — cannibal, limited intellect, thin human façade. Pack variants echo different DAs (e.g. passion, exclusion). Street-animal face.',
    'Jatharna': '[Metropolis] Savage Beast of Metropolis’s wild ecology — use as territorial Eternal City predator pressure during crossings (pack/ambush as the sheet’s hunt style implies).',
    'John M.Chivington': '[Beyond the Dream / Limbo] Dream wanderer: Civil War Methodist colonel who reveled in Sand Creek slaughter; now hunts across Limbo/Elysium for Netzach. Sudden violence, cat-and-mouse; ordinary face possible as historical ghost/legend until Limbo shows.',
    'John the Baptist’s Head': '[Inferno] This mummified, human skull is rumored to belong to the biblical figure, John the Baptist. The skull is usually placed in a reliquary and is kept hidden in the attics of isolated monasteries.',
    'Judith Schiller': '[The Underworld] Judith is a middle-aged woman with infectious charisma. She has a warm, albeit sad gaze, which seems to pierce your soul. She lives alone with her cats, but occasionally welcomes visitors for personal séances and fortune telling sessions. Mrs.',
    'Kurfagi': '[Metropolis] fought and died for us. They were brainwashed for war. Now they are leaderless and disconcerted. They are no longer soldiers and do not remember their past. Their fingers are crooked blades and their hands are grey and hard as armor. They lap up nourishment from the streets and attempt to deaden their pain through drugs. The Curatorids chose our slaves, then tested and modified them.',
    'Larvae': '[The Underworld] Black yard-long worm-things from deep leathery eggs; toothed round mouths; herd hunters with high-pitched cries or hanging ambush. Underworld vermin.',
    'Lictors': '[Elysium] Archons’ prime tools in exalted posts — police chiefs, judges, priests, moguls, physicians. True form ~2.5m grotesque; soul tied to body; independence growing since Demiurge’s vanishing. Paperwork and status first; never casually unveil.',
    'Magistrates': '[Metropolis] sleep in Metropolis’ subterranean crypts and catacombs or away in the sealed chambers of its stately towers. They are connected to complex machines, which preserve their lives while they await our return. Often, they are surrounded by enormous treasures and riches they have amassed. Once, they were our administrators, but the few who remain have abandoned their crowns.',
    'Malakhim': '[Metropolis] Under Tiphareth, this Angelic Choir were messengers, courtesans, and heralds. They travelled between the worlds, the courts of the Archons, and the Demiurge’s Citadel with decrees, court rulings, and accolades. The Malakhims’ beauty was enchanting and stirred desires in everybody who encountered them.',
    'Mancipia': '[Beyond Passion] Mancipia were originally humanity’s creations, which satisfied our passions and inspired our creativity. When the Demiurge pulled the veil of Illusion over our eyes, many of these beings were annihilated and the others were forced into servitude by the Archons. 15 Mancipia are eyeless beings, their bodies are hairless, and their tongues are long, soft, and serpentine.',
    'Marlon Bones, Nosferatu': '[Elysium] Nosferatu on society’s fringe since the 1930s — dirty dreads, sharp yellowed teeth, cigarette stink; pimp/dealer who bleeds his drugged ‘bitches’ to feed. Ordinary face: street predator; true hunger is blood. Enlightened undead, not a Principle.',
    'Methusa': '[Metropolis] Savage Beast that can engulf prey then enter torpor; Metropolis digestion/trap horror rather than a named Principle.',
    'Mirror': '[The Underworld] In the darkened alley, just beyond the glow of the street lamp, there stand two people. Stahlberg is a muscular and towering white man. He looks worn out, with tired eyes, a short beard, and something wild in his gaze. He always packs a heavy revolver or sawedoff shotgun tucked under his coat.',
    'Nachtkäfer': '[The Illusion] Half-metre cockroach-things with purple growths leaking corrosive yellow fluid; trails where Metropolis glimpses through. Fear bright light. Metropolis-bleed vermin in Illusion cracks — not Archon clergy.',
    'Nachtschreck': '[Beyond the Dream / Limbo] Class of Limbo nightmares stirred by fear/urban legend (Black-Eyed Children are one strain). Use as dream-predation category: fear-feeding, pursuit, sudden vanish.',
    'Nahemoth’s Clergy': '[Inferno] Nahemoth’s clergy are the harnessers of the world. They operate age-old machines, bending nature to their will, and look for signs in the tempest’s fury, the lashing rain, and the somber sounds in the stillness of the night.',
    'Ophanim': '[Metropolis] This Angelic Choir served the Archon Chokmah. They were beings with a thousand countenances, who drew humans into religious submission. They were proclaimers, standard bearers, and the Demiurge’s whispers in our ears while we slept. Virtually all Ophanim were slaughtered in the war between the Archons, and the surviving few have fled Metropolis.',
    'People of the Shadows': '[Metropolis] These strange people have been changed by Metropolis’ shadows. Their bodies are white as snow, all color having deserted them, devoured by darkness and cold. Even their blood is unnaturally white. They feed on the body heat of various creatures, and are surrounded by a strange perfume.',
    'Persephone': '[Elysium] In the big cities, Persephone wanders through the nightly throngs with hair black as midnight and lips red as blood. She perpetually drifts between nightspots and places where humans gather. She is the one who listens to the regular at the local bar. She is the one who dances so sweat flows in New York’s nightclubs.',
    'Phantoms': '[The Underworld] Beings half-devoured by nothingness — chilly fog bodies, distorted pale shapes. Ignore the living until blood spills; then dead gazes lock on. Unseen in the Illusion until the seam thins; harm mainly via Will/magic, not bullets.',
    'Police Officer': '[Elysium] Sleeper law-enforcement face — badge, procedure, confession pressure. Use as Illusion-normal obstacle or Geburah/Section symptom without naming higher powers. (If sheet bleeds into Akrasiel stats in the PDF layout, prefer mundane officer unless the table earned an angel tear.)',
    'Psyphagoes': '[Beyond the Dream / Limbo] Not native to Limbo — lost their bodies ages ago; dream-forms twist with each stolen vessel. Hunt sleepers to possess and feel bodily euphoria again; captive dream-selves feed them. Hold true nature behind nightmares.',
    'Purgatides': '[Inferno] Tortured human remains — metal, nails, scars, coats trailing blood/pus. Slaves to Death Angels/razides/nepharites. Illusion face: walking wounded; Inferno truth behind the trail.',
    'Samael’s Clergy': '[Inferno] Those filled with hatred are allowed to confess before Samael’s silent vestals. They share all the injustices and slights they suffered, creating their sense of powerlessness. Thereafter, they are given the will and the means to exact their revenge. The consecrated wafer placed on their tongue is a razor blade, which is to be swallowed if they fail. The clergy show no mercy.',
    'Sathariel’s Clergy': '[Inferno] In desolate cells, halls, monasteries, and prayer chambers dwell the members of this clergy. They sit crouched over thick tomes and write down visions and poetry to reflect Sathariel’s will with quills from tortured angels and the blood of suicides. The clergy seek insight in isolation and tranquility.',
    'Seraphim': '[Metropolis] The Seraphim serve Geburah and are sworn to uphold the Law. The Angelic Choir maintains the age-old decrees of the Demiurge and studies ancient tenets preserved on tablets of iron, attempting to follow them dutifully. Their narrow perceptions and countless rules have fettered them, allowing them to cope with the Demiurge’s fall and the war between the Archons.',
    'Stahlberg': '[The Underworld] and Mirror In the darkened alley, just beyond the glow of the street lamp, there stand two people. Stahlberg is a muscular and towering white man. He looks worn out, with tired eyes, a short beard, and something wild in his gaze. He always packs a heavy revolver or sawedoff shotgun tucked under his coat.',
    'Strigatumulus': '[Gaia] Beetle-like bone-plate crawler from Gaia through the borderland into Elysium; hides in loam, clumsy flight buzz, vaguely humanoid stance. Sleeper-facing: infestation and soil horror.',
    'Tekrons': '[Metropolis] Gynachid 302 Tekrons are creatures of meat, bone, and plastic, cybernetic life forms originating from the Machine City where they tend the ancient machinery. Some move on spider-like legs, some hover through the air, and others inch and crawl their way forward. They have little intelligence, as they were only created to keep technology alive and repair anything broken.',
    'Thaumiel’s Clergy': '[Inferno] Thaumiel’s followers are also the most devoted to Astaroth. They are powerful and magnificent specimens, and their various regalia are looted from thousands upon thousands of ravaged worlds. Slaves throw themselves at their perfumed feet, devotees submit themselves to be skinned in ecstasy, and all dream of being able to serve them.',
    'The Abomination': '[Beyond Passion] Soggy, porous, and slimy. The creature stinks of sewage water and rancid fat. It approaches its victim carefully, crawling up through floor drains or toilets when the victim is asleep. It drags itself across the floor, leaving a trail of sewer water and wads of hair, dirt, and fetid waste before crawling into bed to tuck itself in with the dormant victim.',
    'The Angels of the Ashes': '[Gaia] Former Demiurge borderland sentinels — hollow-eyed, ammonia hands, black wings; now rabid servants of the Black Tree. Dignity gone; flock like predatory birds. Ash/feather omens before true angel reveal.',
    'The Biomechanical Keepers': '[The Underworld] Last masterpieces of an extinct race; ultimate power in Ktonor, now contested. Sterilize/prepare Guardians of the Labyrinth pilgrims. Underworld rulers — veil their cosmology.',
    'The Black Tree': '[Gaia] Gnarled primordial tree — new god to the Angels of the Ashes who nest in it; worship via sacrifice. Borderland Gaia/Inferno-bleed landmark more than a person.',
    'The Black-Eyed Children': '[Beyond the Dream / Limbo] Nachtschreck born of nightmares/urban legend — cold-hearted child shapes that pursue victims for hours to weeks on fear. Vanish as suddenly as they appear. Urban-myth face; Limbo truth GM-only.',
    'The Child': '[Beyond Madness] Alucinade case: unwanted pregnancy/abortion trauma (e.g. Trisha in Bangalore slum) manifests the Child through madness cracks. Personal-history face; Malkuth/madness cosmology veiled.',
    'The Child Collector': '[Beyond the Dream / Limbo] Late at night, a wardrobe’s doors slide back, and the shadows emit the lilting melodies of a music box, or colorful images sparkle on the computer or the TV. In this fashion, the Child Collector lures children into its dream world. In the morning, parents find empty beds, their little ones vanished without a trace, leaving only vague and anxious dreams from the night before.',
    'The Child with the Lantern': '[Inferno] This child with stitched-up eyes wanderers between the worlds. In her hand, she holds an archaic, silver lantern with an uneasy light. Lost souls, mangled purgatides, phantoms, and lunatics follow the child, who leads them down to Inferno, roaming its many crossroads until finally entering Astaroth’s Citadel, where they drown in the black waters and their suffering can cease at last.',
    'The Crazed Dancers': '[Beyond Madness] The Crazed Dancers are twisted creatures which move to the notes flowing up from the nothingness of the abyss. Their grotesque limbs are constantly in motion, bodies stitched together, back to back, and conjoined by fleshy carbuncles and wens. They perpetually spin in eterChagidiel: Children and youths are the pack’s victims.',
    'The Doll': '[Beyond Passion] Libith (human form): innocent pretty child-shape that hooks pedophiles still in fantasy, then drives them to molest and ruin before outing them. Passion-predator wearing vulnerability; keep true libith nature GM-side.',
    'The Domestic Abuser': '[Beyond Passion] It always starts off pleasantly and delightfully, the libith showing off its very best side. It hosts dinners, kisses tenderly, remains courteous, and keeps a respectful distance. But once it has tethered a human being into a relationship, the mental degradation begins.',
    'The Entranced': '[Metropolis] The Entranced live in small tribes in Metropolis. These are survivors, scrap collectors, and hunter/gatherers who live in post-apocalyptic conditions, scratching out a meager existence. They adhere to strange customs and all have their own mythological explanations for who they are and what kind of place the Eternal City is.',
    'The Eyeless One': '[Elysium] The Eyeless One touches many people’s lives without us noticing it. Like a puppeteer, it pulls our strings of destiny and reweaves Time and Space. The god is a creature of myth, a shadow in the outskirts of human consciousness.',
    'The Feral': '[Metropolis] These were once people, but have developed into feral abominations and now live in Metropolis’s ruins and shadows. They have been distorted by contagion, poison, and other, worse things. Many suffer awful mutations, while others can no longer even be called human. Grey-skinned, filthy, and hollowed-eyed, their faces are hidden behind tangled hair.',
    'The God of the Highways': '[Elysium] This god lives in the shadows of Elysium’s countless highways. On occasion, it is seen as a tattered semblance standing next to truck stops, waiting to be picked up. It may reveal itself to the lost and insane, leading them along secret paths into Metropolis or the Underworld.',
    'The Herald of Violence': '[Elysium] Automatic weapons and pistols sing the god’s fanfare. The Herald is the patron saint of school shooters, military dictators, and roaming death squads. It is the one who sleeps in mass graves, rubs its naked body against those dying in gas chambers, and allows itself to be adored and reviled in the electric chair.',
    'The Lure': '[Beyond Passion] This libith always assumes the form of a man in his late teens. He is invariably beautiful and there is something wistful, dark, and alluring about him. He seeks out teenage girls who do not feel validated and allows them to be close to him, soon having them wrapped around his little finger. One moment he may be romantic, but he is cold and reclusive the next.',
    'The Moth Child': '[Beyond the Dream / Limbo] The Moth Child has a cumbersome body, ash-grey and naked. Moths with powdery wings crawl over its flesh, feeling their way forward with their antennae. They grow in cocoons inside the Child’s body and squirm out of round, soft openings.',
    'The Nightingale of the City': '[Elysium] of the City Its eyes possess a strange hue, royal blue with a few drops of red. Its voice is masculine and firm, yet with feminine inflections, caressing the soul. Its countenance is cloudy, apparently normal, yet something hides behind it. One gets the impulse to reach out and remove this mask, desperate to see what lies beneath.',
    'The Others': '[The Underworld] In addition to the above, there are Besh-Tanath, who live in their tightly-knit, reclusive families; the Tamars, whose songs echo sadly in the empty vaults; the Laishi, weapon-smiths who have been incarcerated in their grey halls after a violent revolt; and the Kadash, who can sculpt their own and others’ bodies.',
    'The Pilgrims of Suffering': '[Inferno] Depleted souls wholly devoted to Death Angels’ will — convert, crawl, pray at Citadels, serve heralds. Ordinary face: fanatic penitents; Principles stay veiled.',
    'The Prostitute': '[Inferno] You can find her in the filthiest brothels or in back alleys, where she sells her body night after night. She is emaciated, covered in bruises. There are scratch marks on her knees and innumerable needle marks along the bend of her arm.',
    'The Revolver': '[Inferno] The Incarnate takes the form of a heavy-caliber revolver of unknown model and manufacture. Outwardly, it appears to have been manufactured in the early-20th century and is covered with patina and deep scratches. The revolver can be discovered in a box, at the bottom of a ditch, in the dead hand of a veteran who committed suicide, or in a high school student’s locker.',
    'The Seamstress': '[Beyond the Dream / Limbo] Dream horror: camphor scent and humming; body splits and organs spill while she offers to restitch for stories of waking life — always keeps one organ, then demands more. Limbo bargaining predator.',
    'The Semblance': '[Beyond Madness] Alucinade: usually a person from the victim’s past who isn’t truly there — refugee/family haunt that suffocates toward madness. Memory-predator face.',
    'The Slumbering Predator': '[Elysium] Predator She was once a predator, a being from a world of thorns, ink-black lakes, and clear, starry skies deep inside Gaia’s wilderness. She was blessed with strong muscles, sharp senses, and an instinct for predicting her prey’s movements. She pinned her victims to the ground with her powerful claws and ate of them alive.',
    'The Swap Dealer': '[Elysium] The homeless, the poor, and the outcasts have heard rumors about him. In India, South America, and parts of Africa there are small temples and shrines erected in the shantytowns and slums. People burn incense and sprinkle liquor on primitive figurines, murmuring his many names in mantras, in the hope of garnering his favor.',
    'The Tomb Guardian': '[Metropolis] Silent vigil over the Empty Chapel in the City of the Dead — veiled, serene, rune-etched sword. Politely turns wanderers away, then fights; immune to known magic; if destroyed, resurrects near the Chapel. Home: Metropolis.',
    'The Wild Beast': '[Beyond Madness] Alucinade: inhuman Malkuth servant felt as pursuit/animal otherness while sleeper life (meds, suburb) cracks. Madness tear — not Astaroth’s beast.',
    'The Yearning': '[Beyond the Dream / Limbo] Spellbinding pale beauty that guides through Limbo — only a dream-fantasy craving to join the living; vapid repeated gestures once you look close. Lonely lure, not a Higher Power.',
    'The Zatars': '[The Underworld] Once the Zatars possessed wings, but they have since cut them off. Once they had clear eyes, but they are now dulled and milky. Once they had power and riches, but they have thrown all of this away. Clad in grey veils, they worship She Who Waits Below and help the pilgrims avoid the Labyrinth’s guards as they make their way down to Ktonor.',
    'Tiphany Reeder': '[Elysium] Lictor of Tiphareth — petite designer-clad influencer at premieres; true form gigantic/monstrous. Master of buy/seduce/intrigue with henchmen and Incarnate link. Ordinary face: celebrity manipulator; never name Archon lightly.',
    'Togarini’s Clergy': '[Inferno] Togarini’s clergy sing hymns as beautiful as they are unpleasant. The notes are distorted, dissonant, and worm their way into the deepest nooks of the soul. The ecclesiastics study peeling icons, mural paintings, and the odd patterns in stains of rust and mold.',
    'Weaver': '[Inferno] Nepharite of Gamichicoth — hunts hell-escapees and pact souls in Elysium; prefers magic/intelligence, ritual blades; holds victims alive while tearing out hearts and singing. Fear/paranoia clergy face.',
    'Wolven': '[Metropolis] Meter-tall four-legged pack carnivores hunting Metropolis vaults. Pack pursuit pressure for Eternal City nights.',
    'Yeoman – The Lost God': '[Metropolis] Yeoman, the Lost God, ruled over a world of sparkling purple seas, and multiple suns burning in the sky. It ruled its subjects from atop the magnificent machines towering over the purple waters. Yet its world crumbled, dismantled bit by bit by the old rulers of Metropolis.',
    'Yes, You Can Dance': '[Inferno] This Incarnate takes the form of a shoddy music video from MTV’s heyday. The unknown pop group dances around in an industrial landscape to a zippy song. Sometimes, the video is found on a VHS tape, or is uploaded on YouTube or Vimeo for a short time before being removed. The song and its catchy refrain lodge in your mind immediately, creating a relentless earworm.',
    'Yōko Sakai': '[Beyond the Dream / Limbo] Dream Princess — former 18th-c. geisha via opium; absolute ruler of a feverish desire-palace that opens onto red-light districts. Wants worship and fear; curious about dream wanderers. Home: Limbo. Hold her true title behind the Illusion.',
    'Zeloths': '[The Underworld] Skinned-alive sacrifices to the Gransangthir — screaming thralls of Underworld cults. Red Brotherhood summoning fodder; flayed horror, not Metropolis fauna.',
    'Zishan Bangial': '[The Underworld] A Pakistani ambulance driver and paramedic, Zishan works the night shift in the city’s worst neighborhoods. He grew up in the Underworld, but was sent topside to acquire genetic material for the Children of the Underworld.',
}

# Disambiguation for duplicate labels across creature groups.
CREATURE_DOSSIERS_BY_GROUP: dict[str, str] = {
    'Alucinades|The Wild Beast': '[Beyond Madness] Alucinade: inhuman Malkuth servant felt as pursuit/animal otherness while sleeper life (meds, suburb) cracks. Madness tear — not Astaroth’s beast.',
    'Astaroth’s Incarnates|The Wild Beast': '[Inferno] Astaroth Incarnate: bestial will in Elysium. Predatory omens and sudden violence; never casually name Astaroth.',
}

# --- Kult Cults ---

CULT_DOSSIERS: dict[str, str] = {
    'Atlantean Dreams': '[The Underworld] Ties: Children of the Underworld. Members: students, hipsters, backpackers, conspiracy theorists, myth/UFO readers — often online. Agenda: lost civilizations, conspiracy, Truth; Higher Beings may seize and steer them. Ordinary face: amateur archaeology / conspiracy forum.',
    'Black Sails': '[Beyond the Dream / Limbo] Ties: Dream Princes — strongest Aron Greenberg, Yōko Sakai, Nicolette Pasteur. Members: young hackers, programmers, bloggers, activists. Agenda: keep the net free; contact hidden entities; quasi-religious Internet-as-God. Ordinary face: Anonymous-adjacent whistleblowers.',
    'Coq Rouge': '[Beyond Passion] Ties: Gamaliel, Chagidiel, Dream Princess Yōko Sakai. Members: porn producers, escorts/brothels, traffickers, webcam stars, sex addicts/sadists. Agenda: forbidden desire, ensnare via porn, sell every service. Ordinary face: legal-seeming adult-industry network.',
    'Flakchatters': '[Metropolis] Ties: Malkuth. Members: urban explorers, alt youth, conspiracy theorists, occultists. Agenda: explore/understand Metropolis; stay quiet after real crossings. Ordinary face: urbex / cryptid Discord.',
    'Guardians of the Labyrinth': '[The Underworld] Ties: She Who Waits Below. Members: city seekers drawn by dreams — fanatic, seldom violent. Agenda: enlightenment via Achlys; sterilize/blind themselves as ‘readiness,’ then descend. Ordinary face: basement meditation / tunnel pilgrimage circle.',
    'The Liljenberg Institute': '[Beyond Madness] Ties: Geburah (contain madness); some worship Golab. Members: psychiatrists and hospital staff with public trust. Agenda: halt madness via meds, surgery, illegal experiments; commit, lobotomize, disappear bodies. Ordinary face: respected psychiatric institute.',
    'Prophets of theThird Temple': '[Metropolis] Ties: Angel of Archon Kether. Members: Orthodox Jews gathered by Rabbi Jochim since a WWII Metropolis vision. Agenda: exodus to the Holy Land (Metropolis) and erect the Third Temple. Ordinary face: devout synagogue network preparing sacred journey.',
    'The Realms of Madmen': '[Beyond Madness] Ties: temporary pacts with Archon/DA servants and madness-beings; worship dream princes and Crazed Dancers. Members: homeless, veterans, addicts, outcasts. Agenda: private societies in madness borderlands with incomprehensible laws. Ordinary face: street nest / abandoned-block commune.',
    'The Red Brotherhood': '[The Underworld] Ties: Gransangthir slaves; indirectly Archons. Members: slum/suburb families and crews. Agenda: protect the neighborhood from things rising below; can summon Zeloths/Cairath. Ordinary face: tight-knit neighborhood ‘watch.’',
    'The Sacred Brotherhood': '[Inferno] Ties: Hareb-Serap (+ Netzach). Members: fanatics, lost youth, veterans — many Middle Eastern Islamic hardliners. Agenda: terror to incite West–Islamic war. Led by razide Hafiz Wahidi; death-magic executions. Ordinary face: radical mosque / family-business network.',
    'Section': '[Metropolis] Section 11 — Ties: Geburah. Members: police, private security, prosecutors, judges. Agenda: protect Metropolis’s secret; purge outsiders with forged evidence, fake suicides, vanish vans. Ordinary face: quiet special unit inside law enforcement.',
    'The Sentinel Cults': '[Gaia] Ties: Gaia borderland beings; sometimes Nahemoth clergy. Members: rural hunters/fishers initiated young. Agenda: protect forest creatures and rural tradition; ambush, disappearances, invoke forest beings. Ordinary face: hunting club / parish men’s circle.',
    'The Sirens': '[Beyond Madness] Ties: Samael and Sathariel. Members: primarily girls/young women who were molested. Agenda: revenge for assaults via online networks, extortion, sacrificial punishment. Ordinary face: survivor support network.',
    'The Stillwater Collective': '[Beyond the Dream / Limbo] Ties: Dream Prince Friedrich Köpfel (+ Makarov, al-Sufi). Members: multi-gen bloodline and pamphlet converts. Agenda: escape forever into dream/God’s bosom; sleep rites; members may vanish into Limbo. Ordinary face: gentle New Age sleep cult.',
    'UE (Urban Elite)': '[Beyond Passion] Ties: Yesod/Netzach/Tiphareth — now heavy Gamaliel/Golab. Members: richest and most powerful (some lictors). Agenda: extreme indulgence, forbidden appetites, buy silence, climb pecking order. Ordinary face: exclusive finance/oligarch salon.',
    'White Eagle Conglomerate': '[Inferno] Ties: Thaumiel (+ Yesod). Members: billionaires and political tastemakers. Agenda: divide and conquer; buy rulers; dismantle law. Bachmann advances Thaumiel via luxury sacrifice rites. Ordinary face: ruthless multinational conglomerate.',
}


def creature_dossier(label: str, group: str | None = None) -> str:
    """Return GM dossier for a creature label; group disambiguates duplicates."""
    if group:
        g = group.rstrip(":")
        hit = CREATURE_DOSSIERS_BY_GROUP.get(f"{g}|{label}")
        if hit:
            return hit
    return CREATURE_DOSSIERS.get(label, "")


def cult_dossier(name: str) -> str:
    return CULT_DOSSIERS.get(name, "")


def archon_dossier(name: str) -> str:
    return ARCHON_DOSSIERS.get(name, "")


def death_angel_dossier(name: str) -> str:
    return DEATH_ANGEL_DOSSIERS.get(name, "")


def format_higher_power_dossiers(
    names: Sequence[str],
    *,
    kind: str,
) -> list[str]:
    """Locked Archon / Death Angel lines + dossiers + veil reminder."""
    if not names:
        none_msg = (
            "None — do not invent Archon presence unless evidence forces it."
            if kind == "archon"
            else "None — do not invent Death Angel presence unless evidence forces it."
        )
        return [f"Locked for this session: {none_msg}"]

    lines_out = [
        f"Locked for this session: {', '.join(names)}",
        "GM-ONLY DOSSIERS (from Beyond the Veil — summarize for your prep; never dump "
        "names/titles/cosmology into narration unless the player earned a rare tear):",
    ]
    for name in names:
        dossier = archon_dossier(name) if kind == "archon" else death_angel_dossier(name)
        if dossier:
            lines_out.append(f"- {name}: {dossier}")
        else:
            lines_out.append(
                f"- {name}: No dossier on file — ASK the user before inventing Principles, "
                "Disciples, or cosmology."
            )
    if kind == "archon":
        lines_out.append(
            "VEIL REMINDER: Prefer ordinary faces, symptoms, disciples/clergy, lures, and "
            "paperwork. The Principle almost never walks or is named."
        )
        lines_out.append(
            "Treat named Archons as distant Principles shaping the scene — not revealed lore."
        )
    else:
        lines_out.append(
            "VEIL REMINDER: Prefer clergy, lures, and victims over on-screen demigods; "
            "do not name or unveil Death Angels lightly."
        )
        lines_out.append(
            "Death Angels are Inferno's Principles. Hold the true name behind the Illusion."
        )
    return lines_out


def format_creature_dossiers(creatures: Sequence[dict]) -> list[str]:
    """creatures: dicts with label + group."""
    if not creatures:
        return [
            "Locked for this session: None — do not invent a creature sheet until the table asks."
        ]
    lines_out = [
        "Locked for this session:",
        "GM-ONLY DOSSIERS (realm PDFs — paraphrase for prep; never dump copyrighted text "
        "or casually unveil angels / Inferno clergy / Higher Beings):",
    ]
    for c in creatures:
        label = c["label"]
        group = c.get("group") or ""
        gshort = group.rstrip(":")
        dossier = creature_dossier(label, group)
        head = f"- {label} ({gshort})" if gshort else f"- {label}"
        if dossier:
            lines_out.append(f"{head}: {dossier}")
        else:
            lines_out.append(
                f"{head}: No dossier on file — ASK before inventing sheet details or cosmology."
            )
    lines_out.append(
        "VEIL REMINDER: Creatures tear the Illusion through bodies, dreams, and symptoms. "
        "If a pick implies Archons, Death Angels, or Astaroth, keep those names GM-only."
    )
    return lines_out


def format_cult_dossiers(names: Sequence[str]) -> list[str]:
    if not names:
        return [
            "Locked for this session: None — do not invent a named Kult cult unless the hook "
            "requires one."
        ]
    lines_out = [
        f"Locked for this session: {', '.join(names)}",
        "GM-ONLY DOSSIERS (cult blocks from realm PDFs — ordinary faces first):",
    ]
    for name in names:
        dossier = cult_dossier(name)
        if dossier:
            lines_out.append(f"- {name}: {dossier}")
        else:
            lines_out.append(
                f"- {name}: No dossier on file — ASK before inventing Ties, Agenda, or Powers."
            )
    lines_out.append(
        "Cults wear charity, club, firm, or faith faces. Keep true purpose and Higher Power "
        "ties for the table to uncover; veil Archon/Death Angel names."
    )
    return lines_out

