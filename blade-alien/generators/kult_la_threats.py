"""Kult: Divinity Lost Story Generator — Latin American Threats catalog.

Organized by the Origins index (INDEX_GROUPS → dropdown optgroups).
Each entry injects sheet-derived GM info (folk lore + Kult: Illusion /
wounds / GM moves) into the Kult story / GM prompt when selected or Random.
"""

from __future__ import annotations

import random
from typing import Any, Dict, List, Optional, Sequence

THREAT_SLOTS = 4

# Origins index sections → threat ids (order matches index; first batch only).
INDEX_GROUPS: list[tuple[str, tuple[str, ...]]] = [
    (
        """Andes, Mapuche country, and the far south""",
        ("acalica", "amaru"),
    ),
    (
        """Colombia, Venezuela, and Central America""",
        ("sayona", "sihuanaba", "sombreron"),
    ),
    (
        """Gran Chaco and Guaraní country""",
        ("luison",),
    ),
    (
        """Mexico and the Maya lands""",
        ("alux", "llorona", "tlahuelpuchi", "xipe_totec"),
    ),
]

INDEX_GROUP_BY_ID: dict[str, str] = {
    cid: label for label, ids in INDEX_GROUPS for cid in ids
}

# Catalog: id, index-matching label, full GM sheet block.
THREATS: List[Dict[str, str]] = [
    {
        "id": 'llorona',
        "label": """La Llorona""",
        "also_called": """The Weeping Woman""",
        "gm_info": """THREAT SHEET: La Llorona

Also called: The Weeping Woman

ORIGIN:
- **Peoples and traditions:** Mexican folk tradition, with roots argued in Nahua mother-figures such as Cihuacōātl
- **Countries:** Mexico, Guatemala, United States
- **Where the stories live:** Told across Mexico, through much of Central America, and in Mexican and Chicano communities in the United States. Rivers, canals, ditches, and the edges of towns.
- **Kind of being:** Weeping woman of the water

LORE:
La Llorona is the woman in white by the water, crying for her children. People hear her before they see her. The cry is the net. Follow it and the bank is closer than you thought, or the canal has no ladder, or you have brought your own child out into the dark because the voice sounded like home.

Mexico is the heart of the legend. It travels wherever the language and the loss travel, which includes Guatemalan tellings and a long life in the United States. Some families tell it as a warning to keep children indoors. Some tell it as a crime a man committed and a woman was blamed for. Scholars point at Cihuacoatl, the Nahua woman who weeps as an omen, and at colonial violence, and both readings can be in the room without one erasing the other.

She is not a random ghost to be turned. The table has to pick a true telling, because the mother who did the drowning and the mother whose children were torn from her are not laid to rest the same way.

WHAT IT WANTS:
She wants the lost child, or the confession of whoever took a child, or simply to make the water repeat her. Which of those is true changes the ritual, so find out before you try to 'solve' her.

SIGNS IT IS NEAR:
- Weeping that stays the same volume no matter how far you walk.
- Wet footprints of a long skirt in a dry street, ending at a drain.
- Children who say a lady told them their mother was waiting by the water.

ABILITIES / GM MOVES (folk):
### The cry
Anyone who hears it clearly wants to go to her, especially parents and anyone who has lost a child. This is a pull, not a puppet-string. A friend can hold you back.

### White water
She can appear on the surface, or as a woman whose face is only clear up close, where it is wrong. She drags the one who reaches for her.

### Know the lost
She knows the name of at least one child tied to the listener's family, even a child who is not dead. Hearing your child's name in that mouth is the attack.

WEAKNESS:
She is not punched away. Salt, prayers, and bullets are local customs with local results; ask the telling you chose. The reliable wound is the truth: name what happened to the children, in front of the family, without turning it into a ghost story for tourists.

HOW PEOPLE LAY IT TO REST:
Depends on the telling you locked in. If she drowned them, the work is confession, names, and a burial the water does not get to keep. If the children were taken, the work is justice against the living, and she will not settle for a candle. If she is an omen of Cihuacoatl, you are in sacred history and 'banishing' her is the wrong verb.

AT THE TABLE:
- A city canal project advertises a night run. The route follows an old acequia. The posters use her name as a pun. She does not enjoy the pun.
- A child in a new housing block says the woman in the retention pond knows his sister's name. The sister is alive and in another state, in a custody fight.

KULT: DIVINITY LOST
**Where it stands relative to the Illusion:** grief that learned to walk. She is a person-shaped tear in Gaia, not a demon on a payroll.

**Wounds:** ● ● ● ● ● ● (6). Armor reduces physical harm by 0. Spirit-beings ignore harm that does not match their weakness, and the GM says when a blow qualifies.

**When it hurts someone:** 2 harm, plus a condition tied to the ability it used (shaken, drowning, marked, shamed, lost).

**Player-facing pressure:** Act Under Violence against it is an ugly roll. On a partial success the harm lands on both of you, or you lose something you needed for the ritual. See Through the Illusion while it is present and you may learn one true thing from its lore at the cost of looking too long.

**GM moves**
- **The cry.** Anyone who hears it clearly wants to go to her, especially parents and anyone who has lost a child. This is a pull, not a puppet-string. A friend can hold you back.
- **White water.** She can appear on the surface, or as a woman whose face is only clear up close, where it is wrong. She drags the one who reaches for her.
- **Know the lost.** She knows the name of at least one child tied to the listener's family, even a child who is not dead. Hearing your child's name in that mouth is the attack.
- **Work the taboo.** Offer the exact bargain the local story warns about.
- **Tear a seam.** A modern place (a hospital, a mine, a highway, a nightclub) shows the old ground underneath for a minute.
- **Leave a survivor who is wrong now.** They know the ritual and will do something unforgivable to finish it.

**To end it:** Depends on the telling you locked in. If she drowned them, the work is confession, names, and a burial the water does not get to keep. If the children were taken, the work is justice against the living, and she will not settle for a candle. If she is an omen of Cihuacoatl, you are in sacred history and 'banishing' her is the wrong verb.

Kult's Archons and Death Angels are one cosmology. This being does not automatically work for them. If you bind it to an Archon, that is your campaign's heresy, not the folklore.
""",
    },
    {
        "id": 'sihuanaba',
        "label": """Sihuanaba""",
        "also_called": """Siguanaba, Cigua, Cegua, Sucia""",
        "gm_info": """THREAT SHEET: Sihuanaba

Also called: Siguanaba, Cigua, Cegua, Sucia

ORIGIN:
- **Peoples and traditions:** Central American, with Nahua and Maya strands in different tellings
- **Countries:** El Salvador, Guatemala, Honduras, Costa Rica, Nicaragua
- **Where the stories live:** Rivers, horse troughs, and night roads. The name shifts: Sihuanaba or Siguanaba in El Salvador and Guatemala, Cegua in Costa Rica and Nicaragua, and other local words besides.
- **Kind of being:** Woman seen from behind, whose face is a horse's or a skull when you look

LORE:
From behind she is the woman a night traveler wants to see: long hair, a pool, a horse. The name depends on the country. Salvadorans and Guatemalans say Sihuanaba or Siguanaba. In Costa Rica and Nicaragua she is often the Cegua. The turn is the same. The face is a horse, or a skull, or something that used to be a face, and the man is lost, maddened, or thrown.

She belongs to the same night as the cadejo and is not him. Dogs and women on the road are not one monster. She is also not La Llorona, though both weep in some versions and both stand by water. The horse-face is the Sihuanaba's own wound.

Use the local name if the game is set in a real town. Using all the names at once is how a tourist talks.

WHAT IT WANTS:
To be followed, and then to be seen. She wants the man who rides out at night as if the roads were empty of women. In some tellings she is a specific cursed woman. In others she is the road's own trap. Pick one before the ritual.

SIGNS IT IS NEAR:
- A woman washing her hair in a horse trough at night, face hidden.
- Hoofbeats and bare feet in the same lane.
- A man who came back from the road and will not describe the face, only the hair.

ABILITIES / GM MOVES (folk):
### From behind
She is followed. The compulsion is the back, the hair, the polite request to walk her a little way. Looking early, by strategy, triggers the face at a distance and may save a life.

### The horse face
Revealed, the face panics animals and people. A rider is thrown. A truck leaves the road. The fright is the weapon; she does not need a sword.

### Water and horse
She can be at the trough, on the horse, or in the river road. Chasing her on horseback is how men in the stories are carried off.

WEAKNESS:
Do not follow a stranger's hair at night. Look from far away, with other people, and leave. A cigar, a prayer, a machete — local tellings have their tools, and they are not universal. Morning and company. She is a spirit; shooting the horse may kill a real horse.

HOW PEOPLE LAY IT TO REST:
If the telling is a cursed woman, the rite is for that curse's origin: the betrayal named, the dead buried, the men who made a sport of her stopped. If the telling is the road itself, the rite is to stop using the bad ford at night and to believe the first person who comes back shaken. Do not marry her. Do not unmask her for a photograph.

AT THE TABLE:
- A rural bus in Guatemala stops for a woman whose hair covers her face. The driver knows. The passengers, on phones, tell him to be a gentleman. The rearview mirror is the only one that will show the face, and he is trying not to angle it.
- A man has been thrown by his horse every night at the same ford. He says bandits. His wife has already stopped saying the name out loud in case it hears.

KULT: DIVINITY LOST
**Where it stands relative to the Illusion:** the crack between Gaia and the other side of the Illusion

**Wounds:** ● ● ● ● (4). Armor reduces physical harm by 0. Spirit-beings ignore harm that does not match their weakness, and the GM says when a blow qualifies.

**When it hurts someone:** 2 harm, plus a condition tied to the ability it used (shaken, drowning, marked, shamed, lost).

**Player-facing pressure:** Act Under Violence against it is an ugly roll. On a partial success the harm lands on both of you, or you lose something you needed for the ritual. See Through the Illusion while it is present and you may learn one true thing from its lore at the cost of looking too long.

**GM moves**
- **From behind.** She is followed. The compulsion is the back, the hair, the polite request to walk her a little way. Looking early, by strategy, triggers the face at a distance and may save a life.
- **The horse face.** Revealed, the face panics animals and people. A rider is thrown. A truck leaves the road. The fright is the weapon; she does not need a sword.
- **Water and horse.** She can be at the trough, on the horse, or in the river road. Chasing her on horseback is how men in the stories are carried off.
- **Work the taboo.** Offer the exact bargain the local story warns about.
- **Tear a seam.** A modern place (a hospital, a mine, a highway, a nightclub) shows the old ground underneath for a minute.
- **Leave a survivor who is wrong now.** They know the ritual and will do something unforgivable to finish it.

**To end it:** If the telling is a cursed woman, the rite is for that curse's origin: the betrayal named, the dead buried, the men who made a sport of her stopped. If the telling is the road itself, the rite is to stop using the bad ford at night and to believe the first person who comes back shaken. Do not marry her. Do not unmask her for a photograph.

Kult's Archons and Death Angels are one cosmology. This being does not automatically work for them. If you bind it to an Archon, that is your campaign's heresy, not the folklore.
""",
    },
    {
        "id": 'sombreron',
        "label": """Sombrerón""",
        "also_called": """Tzitzimite in some local confusions, which he is not""",
        "gm_info": """THREAT SHEET: Sombrerón

Also called: Tzitzimite in some local confusions, which he is not

ORIGIN:
- **Peoples and traditions:** Guatemalan, with tellings in neighboring Central America
- **Countries:** Guatemala, El Salvador, Mexico
- **Where the stories live:** Guatemalan towns especially. Under windows, in stables, on the streets where a girl is being courted too hard.
- **Kind of being:** Small man in a huge hat who braids manes and will not stop courting

LORE:
The Sombrerón is small, dressed in black, with a hat too big for the world and spurs that ring. In Guatemala he sits under a window with a guitar, braids a horse's mane in the night, and braids a girl's hair while she sleeps. He leaves offerings of dirt, or of inedible gifts, depending on the teller. The girl thins. The horses are useless in the morning, manes knotted like a signature.

He is a stalker with a legend's hat. Play him as that: scary because he will not stop, because the adults laugh until the braids are in a daughter's hair, because he is hard to keep out. He is not the tzitzimitl, not a star-demon, not a devil in the European sense, though a parish priest may say so.

Drive him off the way the houses in the story do: cut the hair, watch the stable, refuse the serenade, and do not send the girl out to be polite.

WHAT IT WANTS:
A girl he has chosen, the braid, the serenade, the horse. He wants the courtship to be endless. Consent is not his strong interest, which makes him a pest to be stopped, not a romantic lead.

SIGNS IT IS NEAR:
- A horse's mane in a hundred tiny braids.
- Guitar under a window at an hour with no fiesta.
- A girl waking with her hair braided and no memory of it, and a loss of appetite that is not a metaphor.

ABILITIES / GM MOVES (folk):
### The braid
He can braid a mane or a sleeping person's hair in minutes. The braid is a claim. Cut it and he is angry. Leave it and he is closer the next night.

### Serenade
The song keeps a household awake or puts only his target into a listening daze. Earplugs and company break it. Singing back invites him.

### Spurs in the lane
He is small and quick and can trip a pursuer with the theatrical excess of his own outfit. He is not a soldier. A caught Sombrerón is a small man. Catching him is the hard part.

WEAKNESS:
A watched stable, cut braids, a house that believes the girl, and physical refusal: he can be driven with noise, dogs, and a lack of awe. Some tellings give specific counters — a blessed object, a scatter of something he dislikes. Use what the town uses. Do not marry him off.

HOW PEOPLE LAY IT TO REST:
Cut the braids. Sit up with her. Find the hat, if you can, and keep him out of the stable until he leaves town. If a telling says he is bound to a particular gift, return the gift unopened. The girl's wasting stops when the visits stop, and then she needs food and to be believed, not an exorcism that treats her as the problem.

AT THE TABLE:
- A stable in Antigua is ruined every morning, and a teenager's hair is braided though she shaved it. Her father thinks she is doing it for attention. The groom has seen the hat.
- A tourism page sells a Sombrerón walking tour that stops under a real girl's window. The tour operator thinks the guitar on the recording is his. It is not.

KULT: DIVINITY LOST
**Where it stands relative to the Illusion:** the crack between Gaia and the other side of the Illusion

**Wounds:** ● ● (2). Armor reduces physical harm by 0. Spirit-beings ignore harm that does not match their weakness, and the GM says when a blow qualifies.

**When it hurts someone:** 1 harm, plus a condition tied to the ability it used (shaken, drowning, marked, shamed, lost).

**Player-facing pressure:** Act Under Violence against it is an ugly roll. On a partial success the harm lands on both of you, or you lose something you needed for the ritual. See Through the Illusion while it is present and you may learn one true thing from its lore at the cost of looking too long.

**GM moves**
- **The braid.** He can braid a mane or a sleeping person's hair in minutes. The braid is a claim. Cut it and he is angry. Leave it and he is closer the next night.
- **Serenade.** The song keeps a household awake or puts only his target into a listening daze. Earplugs and company break it. Singing back invites him.
- **Spurs in the lane.** He is small and quick and can trip a pursuer with the theatrical excess of his own outfit. He is not a soldier. A caught Sombrerón is a small man. Catching him is the hard part.
- **Work the taboo.** Offer the exact bargain the local story warns about.
- **Tear a seam.** A modern place (a hospital, a mine, a highway, a nightclub) shows the old ground underneath for a minute.
- **Leave a survivor who is wrong now.** They know the ritual and will do something unforgivable to finish it.

**To end it:** Cut the braids. Sit up with her. Find the hat, if you can, and keep him out of the stable until he leaves town. If a telling says he is bound to a particular gift, return the gift unopened. The girl's wasting stops when the visits stop, and then she needs food and to be believed, not an exorcism that treats her as the problem.

Kult's Archons and Death Angels are one cosmology. This being does not automatically work for them. If you bind it to an Archon, that is your campaign's heresy, not the folklore.
""",
    },
    {
        "id": 'acalica',
        "label": """Acalica""",
        "also_called": """Weather fairies""",
        "gm_info": """THREAT SHEET: Acalica

Also called: Weather fairies

ORIGIN:
- **Peoples and traditions:** Andean folk tradition of Bolivia, often linked in retellings to Quechua and Aymara country
- **Countries:** Bolivia
- **Where the stories live:** Caves and high country of Bolivia. They are rarely seen, and the literature on them is thinner than on the great Andean gods, so do not invent a temple system and attribute it to them.
- **Kind of being:** Small cave being who holds the weather

LORE:
Acalica are Bolivian cave beings, small and old when anyone claims to have seen them, which is rare. The power credited to them is weather: rain, hail, a snow that should not be on that slope. They are not pixies. They do not grant wishes for a riddle. They sit in the rock and the sky does what they have decided.

Because the written record is mostly short, this conversion stays short. They are reclusive, they look like little old men when they look like anything, and they are more often a reason the pass is closed than a villain to stab. Angry, they are a whiteout. Respected, they are rain at the right week.

Do not staple them to Pachamama as if every Andean spirit were one office of one goddess. Neighbors are not the same person.

WHAT IT WANTS:
To be left in the cave, and for the weather to be asked for rather than commanded. A mine, a road, or a drilling rig that opens the wrong cave gets a season of answers.

SIGNS IT IS NEAR:
- A cave mouth breathing mist in a dry week.
- Hail that falls on one field and not the next, with no cloud big enough.
- Little bare footprints in cave clay, deeper than a child's weight.

ABILITIES / GM MOVES (folk):
### Hold the weather
Over their valley they can call rain, hail, snow, or a killing dryness. It takes an hour, not a gesture, unless they are terrified.

### Cave body
In the cave they are nearly impossible to lay a hand on. Outside, under open sun, they are small and do not want to be there.

### Hide in plain stone
They can be a wrinkle in the rock until they speak. Speaking is rare and should be a scene, not a random bark.

WEAKNESS:
Open sun far from the cave mouth. More honestly: stopping the drilling, the dynamite, the road cut. Guns in a cave start a hailstorm. They are spirits when they choose and little bodies when they are dragged out.

HOW PEOPLE LAY IT TO REST:
Close the cave the way local people tell you to, leave the offering they name (often simple food or coca, and only if the people you asked use it), and cancel the work that broke the dark. A priest from the city who has never been on the mountain is not the specialist.

AT THE TABLE:
- A lithium or silver survey marks a cave as a storage adit. The first blast is answered by hail that ruins the camp and the company garden in town.
- Two villages argue over a rain. Only one of them still leaves anything at the cave. The other has a new chapel and a failing crop.

KULT: DIVINITY LOST
**Where it stands relative to the Illusion:** the crack between Gaia and the other side of the Illusion

**Wounds:** ● ● ● (3). Armor reduces physical harm by 0. Spirit-beings ignore harm that does not match their weakness, and the GM says when a blow qualifies.

**When it hurts someone:** 2 harm, plus a condition tied to the ability it used (shaken, drowning, marked, shamed, lost).

**Player-facing pressure:** Act Under Violence against it is an ugly roll. On a partial success the harm lands on both of you, or you lose something you needed for the ritual. See Through the Illusion while it is present and you may learn one true thing from its lore at the cost of looking too long.

**GM moves**
- **Hold the weather.** Over their valley they can call rain, hail, snow, or a killing dryness. It takes an hour, not a gesture, unless they are terrified.
- **Cave body.** In the cave they are nearly impossible to lay a hand on. Outside, under open sun, they are small and do not want to be there.
- **Hide in plain stone.** They can be a wrinkle in the rock until they speak. Speaking is rare and should be a scene, not a random bark.
- **Work the taboo.** Offer the exact bargain the local story warns about.
- **Tear a seam.** A modern place (a hospital, a mine, a highway, a nightclub) shows the old ground underneath for a minute.
- **Leave a survivor who is wrong now.** They know the ritual and will do something unforgivable to finish it.

**To end it:** Close the cave the way local people tell you to, leave the offering they name (often simple food or coca, and only if the people you asked use it), and cancel the work that broke the dark. A priest from the city who has never been on the mountain is not the specialist.

Kult's Archons and Death Angels are one cosmology. This being does not automatically work for them. If you bind it to an Archon, that is your campaign's heresy, not the folklore.
""",
    },
    {
        "id": 'alux',
        "label": """Alux""",
        "also_called": """Aluxo'ob (plural)""",
        "gm_info": """THREAT SHEET: Alux

Also called: Aluxo'ob (plural)

ORIGIN:
- **Peoples and traditions:** Yucatec Maya
- **Countries:** Mexico, Belize, Guatemala
- **Where the stories live:** The Yucatán Peninsula: milpas, village edges, and Maya ruins in Mexico (Yucatán, Campeche, Quintana Roo), Belize, and northern Guatemala.
- **Kind of being:** Small guardian of fields and old houses

LORE:
An alux is about knee-high, often described in traditional Maya dress, sometimes with a hat that makes the proportion even stranger. It is not a European fairy with the serial numbers filed off. It belongs to the milpa and to the ruins, and to the living agreement between a family and the land they work.

People still build tiny houses for them at the edge of fields and construction sites. The belief is practical. A watched field is a safer field, and a slighted watcher is an expensive enemy. Tour guides and night watchmen at archaeological sites trade stories of stones thrown by nobody and of whistles in the scrub.

An alux can be a guardian or a pest in the same week. The difference is whether anyone kept the promise.

WHAT IT WANTS:
An alux wants a contract. Build it a little house, bring a bit of food or pozole, and it watches the milpa. Forget the offering, laugh at it, or build on a place without asking, and tools break, sleep turns bad, and livestock go missing.

SIGNS IT IS NEAR:
- A knee-high house of stone or wood at the corner of a field, with a fresh offering.
- Footprints too small for a child, circling a new foundation.
- Tools moved, corn taken one ear at a time, dogs that will not enter a particular room.

ABILITIES / GM MOVES (folk):
### Contract of the little house
If it has been housed and fed, it warns of thieves, snakes, and fire, and may mislead trespassers out of the milpa. If the offering lapses, those same tricks turn on the household.

### Ruin-whistle
At a site or a half-built house it whistles, throws pebbles, and hides anything small. It rarely kills. It makes work impossible until someone apologizes correctly.

### Look like the land
It is easy to mistake for a child, a stump, or a tourist's shadow. It does not stay in a photograph the way a person does.

WEAKNESS:
It is bound by the agreement more than by weapons. A sincere restoration of the offering, made by someone from the household or with their permission, stops the harassment. Iron and guns are a category error and offend everyone watching.

HOW PEOPLE LAY IT TO REST:
Rebuild or repair the little house. Leave the food the family actually eats, not a tourist novelty. Ask in Yucatec Maya if anyone present can. Seven days of kept promises is a common shape for the truce; ask the people who live there before you invent a number.

AT THE TABLE:
- A resort pours concrete over a milpa path. Accidents stop only when a local mason is allowed to raise a small house at the property line.
- Two cousins inherited a field. One kept the offerings. The other sold the tree line. The alux has chosen a side.

KULT: DIVINITY LOST
**Where it stands relative to the Illusion:** the crack between Gaia and the other side of the Illusion

**Wounds:** ● ● (2). Armor reduces physical harm by 0. Spirit-beings ignore harm that does not match their weakness, and the GM says when a blow qualifies.

**When it hurts someone:** 1 harm, plus a condition tied to the ability it used (shaken, drowning, marked, shamed, lost).

**Player-facing pressure:** Act Under Violence against it is an ugly roll. On a partial success the harm lands on both of you, or you lose something you needed for the ritual. See Through the Illusion while it is present and you may learn one true thing from its lore at the cost of looking too long.

**GM moves**
- **Contract of the little house.** If it has been housed and fed, it warns of thieves, snakes, and fire, and may mislead trespassers out of the milpa. If the offering lapses, those same tricks turn on the household.
- **Ruin-whistle.** At a site or a half-built house it whistles, throws pebbles, and hides anything small. It rarely kills. It makes work impossible until someone apologizes correctly.
- **Look like the land.** It is easy to mistake for a child, a stump, or a tourist's shadow. It does not stay in a photograph the way a person does.
- **Work the taboo.** Offer the exact bargain the local story warns about.
- **Tear a seam.** A modern place (a hospital, a mine, a highway, a nightclub) shows the old ground underneath for a minute.
- **Leave a survivor who is wrong now.** They know the ritual and will do something unforgivable to finish it.

**To end it:** Rebuild or repair the little house. Leave the food the family actually eats, not a tourist novelty. Ask in Yucatec Maya if anyone present can. Seven days of kept promises is a common shape for the truce; ask the people who live there before you invent a number.

Kult's Archons and Death Angels are one cosmology. This being does not automatically work for them. If you bind it to an Archon, that is your campaign's heresy, not the folklore.
""",
    },
    {
        "id": 'amaru',
        "label": """Amaru""",
        "also_called": """Katari, Amaro""",
        "gm_info": """THREAT SHEET: Amaru

Also called: Katari, Amaro

ORIGIN:
- **Peoples and traditions:** Quechua, Aymara
- **Countries:** Peru, Bolivia, Ecuador, Chile, Argentina
- **Where the stories live:** The Andes. Springs, highland lakes, and the sky when a rainbow is also a serpent. Katari is a common Aymara name in the same family of beings.
- **Kind of being:** Great serpent of water, rainbow, and underworld passage

LORE:
Amaru is a Quechua name for a being like a vast serpent, sometimes two-headed, sometimes crested, tied to water that comes out of the mountain and to the rainbow that stands on a lake. Aymara country often says katari for a being in the same family. The Andes are long. A story in Cuzco and a story in the Bolivian altiplano and a story in Ecuador are relatives, not photocopies.

In many tellings the amaru is not evil. It is the power in the water and the quake, the thing a community negotiates with, the ancestor-shaped reason a spring is sacred. Colonial and later art sometimes gave it wings and a more European dragon outline. Under the paint, it is still the water's authority.

When it rises angry, fields slide, lakes leave their beds, and a mine shaft becomes a mouth. When it is kept, the terrace holds.

WHAT IT WANTS:
The watershed. It wants the spring kept, the lake not poisoned, the mountain not split for a vein without payment. Some amaru are ancestors of a place. Treating them as boss monsters is how towns get buried.

SIGNS IT IS NEAR:
- A rainbow that ends in a spring and does not fade when the rain stops.
- Two wakes on a lake, opposing, as if something turned under the surface.
- Terraces cracking in a spiral up a slope that has not felt a quake.

ABILITIES / GM MOVES (folk):
### Watershed body
In its own lake or spring system it can rise as a serpent the length of the valley, or as a crest and a rumor of scales. A fight with all of it is a natural disaster, not a round of combat.

### Rainbow road
It can travel between a storm and the spring the storm is feeding, appearing at either end. People who step into that arch are on its road.

### Two mouths
Where the telling gives it two heads, it can speak a blessing and a threat in the same hour, or strike at the dam and the village at once.

WEAKNESS:
It is a power of a place. Poison the place and you poison it, which is a genocide of a watershed, not a tactic to applaud. A specific body it sends up — a serpent you can actually see — can be wounded and driven back into the lake. The being remains.

HOW PEOPLE LAY IT TO REST:
Pay the water what the community says is owed: the offering, the halted mine, the repaired canal, the public apology from the company. Specialists are local, often in conversation with both the church and the mountain, and the table should not adjudicate that double practice as hypocrisy.

AT THE TABLE:
- A dam will raise a highland lake over three terraces and a shrine. Engineers dream of a crest of scales in the spillway.
- Two towns claim the same spring and the same serpent. The rainbow has been standing for a week, and the priests are hoarse.

KULT: DIVINITY LOST
**Where it stands relative to the Illusion:** the crack between Gaia and the other side of the Illusion

**Wounds:** ● ● ● ● ● ● ● ● ● ● ● (11). Armor reduces physical harm by 1. Spirit-beings ignore harm that does not match their weakness, and the GM says when a blow qualifies.

**When it hurts someone:** 3 harm, plus a condition tied to the ability it used (shaken, drowning, marked, shamed, lost).

**Player-facing pressure:** Act Under Violence against it is an ugly roll. On a partial success the harm lands on both of you, or you lose something you needed for the ritual. See Through the Illusion while it is present and you may learn one true thing from its lore at the cost of looking too long.

**GM moves**
- **Watershed body.** In its own lake or spring system it can rise as a serpent the length of the valley, or as a crest and a rumor of scales. A fight with all of it is a natural disaster, not a round of combat.
- **Rainbow road.** It can travel between a storm and the spring the storm is feeding, appearing at either end. People who step into that arch are on its road.
- **Two mouths.** Where the telling gives it two heads, it can speak a blessing and a threat in the same hour, or strike at the dam and the village at once.
- **Work the taboo.** Offer the exact bargain the local story warns about.
- **Tear a seam.** A modern place (a hospital, a mine, a highway, a nightclub) shows the old ground underneath for a minute.
- **Leave a survivor who is wrong now.** They know the ritual and will do something unforgivable to finish it.

**To end it:** Pay the water what the community says is owed: the offering, the halted mine, the repaired canal, the public apology from the company. Specialists are local, often in conversation with both the church and the mountain, and the table should not adjudicate that double practice as hypocrisy.

Kult's Archons and Death Angels are one cosmology. This being does not automatically work for them. If you bind it to an Archon, that is your campaign's heresy, not the folklore.
""",
    },
    {
        "id": 'luison',
        "label": """Luisón""",
        "also_called": """Luison, Lobizón""",
        "gm_info": """THREAT SHEET: Luisón

Also called: Luison, Lobizón

ORIGIN:
- **Peoples and traditions:** Guaraní
- **Countries:** Paraguay, Argentina, Brazil
- **Where the stories live:** Guaraní country: Paraguay especially, also northeastern Argentina and southern Brazil. The seventh of the seven monstrous children of Tau and Kerana.
- **Kind of being:** Death-omen, the seventh son, a wolf-thing that feeds on the dead

LORE:
Guaraní tradition names seven monstrous children of Tau and Kerana. The luisón is the last. He is the death one: a wolfish, hyena-like, or doglike man, told in Paraguay and across the Guaraní reach into Argentina and Brazil. Later stories mix him with the lobizón, the seventh son who becomes a beast, a belief that got strong enough in Argentina to push politics around godparenting a seventh son. The mixture is real in the way people talk. It is not a license to treat every seventh boy as a monster.

The luisón comes around death. He announces it. In the worst tellings he eats what the grave has not settled. A wake that hears him outside is a wake that must last until morning with the door kept.

He is not a werewolf imported from France. Silver is not the point. The point is the corpse, the night, and the family that refuses to leave the body alone with the yard.

WHAT IT WANTS:
The newly dead, and the moment of dying. He is a death-omen more than a hunter of the healthy. Graveyards, wakes, and a house where someone is slipping are his rooms. He wants the flesh of the dead or the fear that walks in front of a death.

SIGNS IT IS NEAR:
- A long-limbed dog-thing at the edge of a wake's firelight.
- Graves disturbed and a death in the family the same week, in that order or the reverse.
- A seventh son being joked about by people who have not earned the joke.

ABILITIES / GM MOVES (folk):
### Death-sense
He knows who in a house will die soon, and he lingers. His presence does not have to cause the death. The table should decide, and stick to it, whether he is omen or author.

### Grave hunger
He feeds on the dead. A body left unwatched can be taken. A living fighter smells less interesting than a corpse, unless the fighter stands between him and one.

### The seventh's shadow
In a lobizón-mixed telling, a living person may carry the curse. Play this as a social horror: godparents, fear, a boy locked up. Do not make the transformation a reward.

WEAKNESS:
A watched body, a wake that does not sleep, fire and company. He can be driven off or killed as a beast in a given night and still be the death that was coming. Silver is irrelevant. A seventh son is not automatically him.

HOW PEOPLE LAY IT TO REST:
Sit the wake. Bury properly, in the way the family holds. If a boy is being accused because of his birth order, the ritual is to protect the boy and find the actual thing in the graveyard. Do not 'cure' a child with violence. If the luisón is only the omen, no rite stops the death; the rite is how the living behave around it.

AT THE TABLE:
- A Paraguayan wake hears scratching. Half the family wants the door barred and the rosary. An uncle wants to open the door and shoot. The dead woman has not been washed yet.
- A town council revives an old fear of seventh sons after a grave is opened. The child they mean is six, and the count is being fudged by a neighbor who wants the house.

KULT: DIVINITY LOST
**Where it stands relative to the Illusion:** the crack between Gaia and the other side of the Illusion

**Wounds:** ● ● ● ● ● ● (6). Armor reduces physical harm by 0. Spirit-beings ignore harm that does not match their weakness, and the GM says when a blow qualifies.

**When it hurts someone:** 2 harm, plus a condition tied to the ability it used (shaken, drowning, marked, shamed, lost).

**Player-facing pressure:** Act Under Violence against it is an ugly roll. On a partial success the harm lands on both of you, or you lose something you needed for the ritual. See Through the Illusion while it is present and you may learn one true thing from its lore at the cost of looking too long.

**GM moves**
- **Death-sense.** He knows who in a house will die soon, and he lingers. His presence does not have to cause the death. The table should decide, and stick to it, whether he is omen or author.
- **Grave hunger.** He feeds on the dead. A body left unwatched can be taken. A living fighter smells less interesting than a corpse, unless the fighter stands between him and one.
- **The seventh's shadow.** In a lobizón-mixed telling, a living person may carry the curse. Play this as a social horror: godparents, fear, a boy locked up. Do not make the transformation a reward.
- **Work the taboo.** Offer the exact bargain the local story warns about.
- **Tear a seam.** A modern place (a hospital, a mine, a highway, a nightclub) shows the old ground underneath for a minute.
- **Leave a survivor who is wrong now.** They know the ritual and will do something unforgivable to finish it.

**To end it:** Sit the wake. Bury properly, in the way the family holds. If a boy is being accused because of his birth order, the ritual is to protect the boy and find the actual thing in the graveyard. Do not 'cure' a child with violence. If the luisón is only the omen, no rite stops the death; the rite is how the living behave around it.

Kult's Archons and Death Angels are one cosmology. This being does not automatically work for them. If you bind it to an Archon, that is your campaign's heresy, not the folklore.
""",
    },
    {
        "id": 'sayona',
        "label": """La Sayona""",
        "also_called": """Sayona""",
        "gm_info": """THREAT SHEET: La Sayona

Also called: Sayona

ORIGIN:
- **Peoples and traditions:** Venezuelan, especially llanos tradition
- **Countries:** Venezuela, Colombia
- **Where the stories live:** The Venezuelan llanos and, in later telling, towns and other parts of Venezuela and neighboring Colombia. Roads at night, and the beds of unfaithful men.
- **Kind of being:** Woman who punishes the unfaithful, beautiful until she is not

LORE:
La Sayona walks the roads of Venezuela, a beautiful woman in white, often at night, often asking a man whether he has been faithful. The wrong answer is any truth she can smell, and the face becomes a skull, a horror, a mouth. The llanos tell her most, and the cities have picked her up.

The origin story people repeat is a cruel chain: a curse born of betrayal and a murdered family, laid on a woman who then becomes the punishment for other betrayals. Playing her as a random jumpscare wastes the part where she is a moral weather. Playing her as a license to savor punishment of 'bad women' is the story's trap. She hunts the unfaithful man. The table should not aim her at a woman for sport.

She is kin to La Llorona and the Sihuanaba only in the way night roads and women in white get filed together by outsiders. The question she asks is hers.

WHAT IT WANTS:
The unfaithful man, especially the one who will not admit it. She wants the confession and then the punishment. Women who know the story are often the ones who can face her. She is not a general predator of travelers, though a dark road is where she asks the question.

SIGNS IT IS NEAR:
- A woman in white on a dark road, asking one question, very calmly.
- A man who will not ride alone and will not say why.
- A face in a window that is lovely at ten meters and bone at one.

ABILITIES / GM MOVES (folk):
### The question
She asks if you have been faithful, or the local equivalent that cuts. Lying does not help if the answer is a rot she can already see. The question is a scene. Play it.

### Show the face
When she drops the beauty, the shock is the wound. A man who runs may live. A man who grabs her does not.

### Road and bedside
She can be on the highway and then at the foot of the bed. Thresholds slow her if the household is honest. A cheat's locked door is not a threshold she respects.

WEAKNESS:
Fidelity is the old answer and it is not a tactic you can perform for one night. A person who is not her prey can stand between her and a stranger, at a cost. She is a spirit: the face can be faced down by someone who knows the name and is not guilty, long enough to get the guilty out of the kill. Morning ends the meeting. It does not end the marriage.

HOW PEOPLE LAY IT TO REST:
Tell the truth to the person owed the truth, in daylight, before she asks. If the origin curse is in play, the ritual is for that first crime, not for every man in the llanos: name the dead, stop the cycle of making her a weapon against whoever the town dislikes. A priest may help and may make it worse if he turns it into a hunt for women.

AT THE TABLE:
- A truck stop on the llanos has a woman in white at the diesel pumps asking one question of every driver. The faithful are bored. One man is screaming. His wife is in the cab and has not decided whether to open the door.
- A telenovela shoots a Sayona episode on location and the actress will not take the mask off. She says she didn't put a mask on.

KULT: DIVINITY LOST
**Where it stands relative to the Illusion:** the crack between Gaia and the other side of the Illusion

**Wounds:** ● ● ● ● (4). Armor reduces physical harm by 0. Spirit-beings ignore harm that does not match their weakness, and the GM says when a blow qualifies.

**When it hurts someone:** 2 harm, plus a condition tied to the ability it used (shaken, drowning, marked, shamed, lost).

**Player-facing pressure:** Act Under Violence against it is an ugly roll. On a partial success the harm lands on both of you, or you lose something you needed for the ritual. See Through the Illusion while it is present and you may learn one true thing from its lore at the cost of looking too long.

**GM moves**
- **The question.** She asks if you have been faithful, or the local equivalent that cuts. Lying does not help if the answer is a rot she can already see. The question is a scene. Play it.
- **Show the face.** When she drops the beauty, the shock is the wound. A man who runs may live. A man who grabs her does not.
- **Road and bedside.** She can be on the highway and then at the foot of the bed. Thresholds slow her if the household is honest. A cheat's locked door is not a threshold she respects.
- **Work the taboo.** Offer the exact bargain the local story warns about.
- **Tear a seam.** A modern place (a hospital, a mine, a highway, a nightclub) shows the old ground underneath for a minute.
- **Leave a survivor who is wrong now.** They know the ritual and will do something unforgivable to finish it.

**To end it:** Tell the truth to the person owed the truth, in daylight, before she asks. If the origin curse is in play, the ritual is for that first crime, not for every man in the llanos: name the dead, stop the cycle of making her a weapon against whoever the town dislikes. A priest may help and may make it worse if he turns it into a hunt for women.

Kult's Archons and Death Angels are one cosmology. This being does not automatically work for them. If you bind it to an Archon, that is your campaign's heresy, not the folklore.
""",
    },
    {
        "id": 'tlahuelpuchi',
        "label": """Tlahuelpuchi""",
        "also_called": """Tlahuelpocatl""",
        "gm_info": """THREAT SHEET: Tlahuelpuchi

Also called: Tlahuelpocatl

ORIGIN:
- **Peoples and traditions:** Nahua of Tlaxcala
- **Countries:** Mexico
- **Where the stories live:** Tlaxcala and the neighboring Puebla highlands. A specifically local witchcraft tradition, studied in twentieth-century ethnography and older than that study.
- **Kind of being:** Blood-bound witch who must feed

LORE:
In Tlaxcala the tlahuelpuchi is not a bat you meet in a ruin. She is a neighbor. The tradition describes a person who discovers, usually young, that they must drink blood or die, and that they can leave their body in the shape of a turkey, a cat, or a ball of light to take it. Families have been said to hide a tlahuelpuchi, or to kill one quietly, because the alternative is a child in the next house.

Keep her separate from the nagual. A nagual is a guardian animal or a specialist's other body, and the moral range is wide. A tlahuelpuchi is a curse that sits in a lineage and a kitchen. The horror is domestic.

Game vampires imported from Europe will eat this entry alive if you let them. Don't. No coffins, no invitations, no Carpathians. Light, garlic, and crosses are not the local kit. The local kit is knowing who she is and acting before the night she has to feed.

WHAT IT WANTS:
Hunger on a schedule. The tlahuelpuchi does not want to be this. The condition demands blood, often enough that a household lives around the secret. Some protect a relative. Some hunt one.

SIGNS IT IS NEAR:
- A turkey, a cat, or a dull light that moves against the wind toward a crib or a goat pen.
- A woman of the house who is never hungry at dinner and too tired at dawn.
- Animals drained, and a family that over-explains.

ABILITIES / GM MOVES (folk):
### Leave in a shape
At night the body that hunts is an animal or a light. The human body is somewhere, still and vulnerable, if the hunters can find it.

### Must drink
She needs blood on her cycle, not on a whim. The closer the deadline, the less she can choose a goat over a child.

### House-blind
People who love her look at the evidence and arrange it into innocence. This is not magic so much as the curse's social skin. An outsider sees faster and is believed later.

WEAKNESS:
The resting human body. Also the moment after feeding, when the shape is clumsy coming home. Community recognition, said out loud by someone the town trusts, strips the secrecy that protects her.

HOW PEOPLE LAY IT TO REST:
There is no kind version that keeps both the witch and the children unless the table invents a feeding practice the town will actually tolerate, and even then someone is choosing victims. The harsh traditional answer is to find the body and end it, then deal with the family. If you want mercy, the mercy is for the person she was, expressed as a guarded exile and a substitute blood the GM agrees exists. Do not import a European vampire cure and call it Tlaxcalan.

AT THE TABLE:
- A midwife asks the party to watch a house without telling the police. She will not say the word until they have seen the turkey.
- Two sisters accuse each other. Only one is out at night. The other is building an alibi out of love.

KULT: DIVINITY LOST
**Where it stands relative to the Illusion:** the crack between Gaia and the other side of the Illusion

**Wounds:** ● ● ● ● ● ● (6). Armor reduces physical harm by 0. Spirit-beings ignore harm that does not match their weakness, and the GM says when a blow qualifies.

**When it hurts someone:** 2 harm, plus a condition tied to the ability it used (shaken, drowning, marked, shamed, lost).

**Player-facing pressure:** Act Under Violence against it is an ugly roll. On a partial success the harm lands on both of you, or you lose something you needed for the ritual. See Through the Illusion while it is present and you may learn one true thing from its lore at the cost of looking too long.

**GM moves**
- **Leave in a shape.** At night the body that hunts is an animal or a light. The human body is somewhere, still and vulnerable, if the hunters can find it.
- **Must drink.** She needs blood on her cycle, not on a whim. The closer the deadline, the less she can choose a goat over a child.
- **House-blind.** People who love her look at the evidence and arrange it into innocence. This is not magic so much as the curse's social skin. An outsider sees faster and is believed later.
- **Work the taboo.** Offer the exact bargain the local story warns about.
- **Tear a seam.** A modern place (a hospital, a mine, a highway, a nightclub) shows the old ground underneath for a minute.
- **Leave a survivor who is wrong now.** They know the ritual and will do something unforgivable to finish it.

**To end it:** There is no kind version that keeps both the witch and the children unless the table invents a feeding practice the town will actually tolerate, and even then someone is choosing victims. The harsh traditional answer is to find the body and end it, then deal with the family. If you want mercy, the mercy is for the person she was, expressed as a guarded exile and a substitute blood the GM agrees exists. Do not import a European vampire cure and call it Tlaxcalan.

Kult's Archons and Death Angels are one cosmology. This being does not automatically work for them. If you bind it to an Archon, that is your campaign's heresy, not the folklore.
""",
    },
    {
        "id": 'xipe_totec',
        "label": """Xipe Totec""",
        "also_called": """Our Lord the Flayed One""",
        "gm_info": """THREAT SHEET: Xipe Totec

Also called: Our Lord the Flayed One

ORIGIN:
- **Peoples and traditions:** Nahua, and older Mesoamerican flaying rites
- **Countries:** Mexico
- **Where the stories live:** Mexica cult especially, with flaying and renewal rites attested more widely in Mesoamerica. Spring, goldsmiths, seed, and the terrible renewal of skin.
- **Kind of being:** Divine aspect of flaying and spring

LORE:
Xipe Totec is a god. The flayed skin in his images is not gore for its own sake. It is the husk of the maize, the year that has to come off so the next year can be planted, the goldsmith's art, the terrible intimacy of renewal. Mexica rite took that metaphor and made it literal. A game that uses him as a boss fight owes the metaphor more than a sack of hit points.

This block is an aspect: the god's attention wearing a body, or wearing someone else's. He moves like a man in a skin that does not quite fit, golden, damp, unbearably close to spring. Flowers and rot in the same breath.

If your table cannot handle the historical rite without turning real religious practice into a jump scare, do not use this entry. If you can, the horror is that renewal has a price and the god is not embarrassed by it.

WHAT IT WANTS:
Renewal. Skin off the year, seed into the ground, the old surface discarded. An aspect that walks is looking for a season that will not die when it should, or a person wearing authority like a hide they did not earn.

SIGNS IT IS NEAR:
- A figure in a skin that is not theirs, golden at the edges, smelling of both flowers and a tannery.
- Seed sprouting overnight from a floor that was concrete.
- Gold jewelry warm, as if just poured, on a morning no fire was lit.

ABILITIES / GM MOVES (folk):
### Wear the season
He can pull the 'skin' off a situation: a government, a marriage, a player's armor of lies. In a fight this is him flaying armor and clothing away in one gesture, leaving the person alive and exposed.

### Spring in the wound
Injuries he causes sprout. Grain, flowers, or gold wire. The beauty does not stop the bleeding. Healing that ignores the sprout fails.

### The second skin
He may wear a willing or freshly dead champion. Destroying that body drops the aspect for a scene. It does not kill the god. The wearer, if willing, believed they were planting themselves.

WEAKNESS:
He is not weak to silver or to speeches about how violence is bad. An aspect departs when the season actually turns: a real planting, a real abdication, a leader stepping down rather than being skinned by the party. Attacking the skin he wears can save a victim tonight.

HOW PEOPLE LAY IT TO REST:
Hand the rite back to people who hold it, or stop invoking him as set dressing. If an aspect was called by a cult of outsiders playing dress-up, the ritual is to strip that cult of the authority they were wearing, in public, without becoming them.

AT THE TABLE:
- A spring festival at a cultural center has hired a horror makeup artist to 'do Xipe.' The makeup will not come off the dancer, and the dancer is no longer the one moving.
- A dictator's double is killed and the skin is the wrong age. The fields outside the capital are suddenly, wrongly, green.

KULT: DIVINITY LOST
**Where it stands relative to the Illusion:** renewal wearing a stolen skin. A divinity of Gaia at its most agricultural and most cruel. Not a serial killer with a portfolio unless the campaign is that shallow.

**Wounds:** ● ● ● ● ● ● ● ● ● ● ● ● (12). Armor reduces physical harm by 0. Spirit-beings ignore harm that does not match their weakness, and the GM says when a blow qualifies.

**When it hurts someone:** 4 harm, plus a condition tied to the ability it used (shaken, drowning, marked, shamed, lost).

**Player-facing pressure:** Act Under Violence against it is an ugly roll. On a partial success the harm lands on both of you, or you lose something you needed for the ritual. See Through the Illusion while it is present and you may learn one true thing from its lore at the cost of looking too long.

**GM moves**
- **Wear the season.** He can pull the 'skin' off a situation: a government, a marriage, a player's armor of lies. In a fight this is him flaying armor and clothing away in one gesture, leaving the person alive and exposed.
- **Spring in the wound.** Injuries he causes sprout. Grain, flowers, or gold wire. The beauty does not stop the bleeding. Healing that ignores the sprout fails.
- **The second skin.** He may wear a willing or freshly dead champion. Destroying that body drops the aspect for a scene. It does not kill the god. The wearer, if willing, believed they were planting themselves.
- **Work the taboo.** Offer the exact bargain the local story warns about.
- **Tear a seam.** A modern place (a hospital, a mine, a highway, a nightclub) shows the old ground underneath for a minute.
- **Leave a survivor who is wrong now.** They know the ritual and will do something unforgivable to finish it.

**To end it:** Hand the rite back to people who hold it, or stop invoking him as set dressing. If an aspect was called by a cult of outsiders playing dress-up, the ritual is to strip that cult of the authority they were wearing, in public, without becoming them.

Kult's Archons and Death Angels are one cosmology. This being does not automatically work for them. If you bind it to an Archon, that is your campaign's heresy, not the folklore.
""",
    },
]


def _expand_kult_with_full_origins() -> None:
    """Populate all 76 Origins Latin American Folklore creatures across all 6 regions."""
    from pathlib import Path
    import re
    from generators import mork_borg_la_beings

    existing_norm = {t["id"].replace("-", "_"): t["id"] for t in THREATS}
    beings_dir = Path(__file__).resolve().parent / "mork_borg_la_data" / "beings"
    mb_split = re.compile(r"\n---\s*\n+##\s*M[öo]rk\s+Borg\b|\n##\s*M[öo]rk\s+Borg\b", re.IGNORECASE)

    new_groups: list[tuple[str, tuple[str, ...]]] = []
    for grp_label, ids in mork_borg_la_beings.INDEX_GROUPS:
        grp_ids: list[str] = []
        for eid in ids:
            norm = eid.replace("-", "_")
            if norm in existing_norm:
                canonical_id = existing_norm[norm]
                grp_ids.append(canonical_id)
                INDEX_GROUP_BY_ID[canonical_id] = grp_label
                continue
            b_meta = mork_borg_la_beings.BEINGS_BY_ID.get(eid)
            if not b_meta:
                continue
            md_path = beings_dir / f"{eid}.md"
            raw_md = md_path.read_text(encoding="utf-8") if md_path.is_file() else b_meta.get("gm_info", "")
            folklore = mb_split.split(raw_md, maxsplit=1)[0].strip()
            label = b_meta["label"]
            kult_gm = (
                f"THREAT SHEET: {label}\n"
                f"Group: {grp_label}\n\n"
                f"{folklore}\n\n"
                "KULT: DIVINITY LOST\n"
                "**Where it stands relative to the Illusion:** A living tear or older presence in Gaia / the Borderlands — not an Archon's or Death Angel's Disciple on a payroll unless your custom scenario explicitly binds it.\n"
                "**Wounds:** ● ● ● ● ● ● (6). Ordinary firearms and blades rarely end a mythic being unless paired with its folkloric weakness or ritual.\n"
                "**When it hurts someone:** 2–3 harm plus a Condition tied to its folkloric sign or taboo; *See Through the Illusion* reveals one true detail from its lore at the cost of looking too long.\n"
                "**GM moves:** Work the local taboo · Tear a seam in a modern place · Press its folkloric sign · Demand the ritual truth rather than brute force.\n"
            )
            THREATS.append(
                {
                    "id": eid,
                    "label": label,
                    "also_called": "",
                    "gm_info": kult_gm,
                }
            )
            existing_norm[norm] = eid
            grp_ids.append(eid)
            INDEX_GROUP_BY_ID[eid] = grp_label
        if grp_ids:
            new_groups.append((grp_label, tuple(grp_ids)))
    if new_groups:
        INDEX_GROUPS[:] = new_groups


_expand_kult_with_full_origins()

THREATS_BY_ID: Dict[str, Dict[str, str]] = {t["id"]: t for t in THREATS}


def public_threat_options() -> List[Dict[str, str]]:
    """Dropdown-ready rows with Origins group label."""
    out: List[Dict[str, str]] = []
    for t in THREATS:
        tid = t["id"]
        out.append({
            "id": tid,
            "label": t["label"],
            "name": t["label"],
            "also_called": t.get("also_called") or "",
            "group": INDEX_GROUP_BY_ID.get(tid, "Other"),
        })
    return out


def public_threat_index_groups() -> List[Dict[str, Any]]:
    """Ordered optgroup labels that currently have at least one catalog entry."""
    have = {t["id"] for t in THREATS}
    groups: List[Dict[str, Any]] = []
    for label, ids in INDEX_GROUPS:
        present = [i for i in ids if i in have]
        if present:
            groups.append({"label": label, "ids": present})
    indexed = {i for _, ids in INDEX_GROUPS for i in ids}
    other = sorted(have - indexed)
    if other:
        groups.append({"label": "Other", "ids": other})
    return groups


def _resolve_one(choice: Optional[str], *, avoid: Optional[set] = None) -> Optional[Dict[str, str]]:
    """Resolve one dropdown. __NONE__/empty → None; __RANDOM__ → full catalog; else by id."""
    avoid = avoid or set()
    if choice in (None, "", "__NONE__", "none"):
        return None
    if choice == "__RANDOM__":
        pool = [t for t in THREATS if t["id"] not in avoid]
        if not pool:
            pool = list(THREATS)
        return random.choice(pool) if pool else None
    return THREATS_BY_ID.get(choice)


def resolve_threats(choices: Sequence[Optional[str]] | None = None) -> List[Dict[str, str]]:
    """Resolve up to THREAT_SLOTS dropdowns. Random prefers unique picks."""
    raw = list(choices or [])[:THREAT_SLOTS]
    while len(raw) < THREAT_SLOTS:
        raw.append("__NONE__")
    used: set = set()
    out: List[Dict[str, str]] = []
    for choice in raw:
        hit = _resolve_one(choice, avoid=used)
        if hit:
            used.add(hit["id"])
            out.append(hit)
    return out


def resolve_threat_slots(
    threat_1: str | None = None,
    threat_2: str | None = None,
    threat_3: str | None = None,
    threat_4: str | None = None,
) -> list[dict[str, Any]]:
    """Named-slot wrapper for resolve_threats."""
    return resolve_threats([threat_1, threat_2, threat_3, threat_4])


def format_threats_for_prompt(resolved: Sequence[Dict[str, str]]) -> str:
    """Build the GM prompt section for selected/random Latin American threats."""
    if not resolved:
        return (
            "LATIN AMERICAN THREATS (optional):\n"
            "  None selected — use only the scenario's native pressure unless the custom notes say otherwise."
        )
    lines = [
        "LATIN AMERICAN THREATS (selected / rolled for this session):",
        "Inject these beings into the Kult story as living tears in the Illusion / Gaia.",
        "Prefer their sheet lore, weaknesses, wounds, and GM moves below.",
        "Do not auto-bind them to Archons or Death Angels unless the custom scenario says so.",
        "They are not Disciples on a payroll by default.",
        "",
    ]
    for i, t in enumerate(resolved, start=1):
        lines.append("=" * 72)
        lines.append(f"THREAT SLOT {i}: {t['label']}")
        lines.append("=" * 72)
        lines.append(t["gm_info"])
        lines.append("")
    return "\n".join(lines)


def format_threat_for_prompt(threat: dict[str, Any], slot: int) -> str:
    """Single-slot GM block."""
    label = threat.get("label") or threat.get("name") or threat.get("id") or "?"
    gm = threat.get("gm_info") or ""
    return f"THREAT SLOT {slot}: {label}\n{gm}"


def public_lists() -> Dict[str, Any]:
    return {
        "threats": public_threat_options(),
        "threat_index_groups": public_threat_index_groups(),
        "threat_slots": THREAT_SLOTS,
    }


def inject_threats_into_story(
    built: dict[str, Any],
    choices: Sequence[Optional[str]] | None = None,
) -> dict[str, Any]:
    """Append resolved threats to a Kult story dict's text / gm prompt."""
    if not isinstance(built, dict):
        return built
    resolved = resolve_threats(choices)
    block = format_threats_for_prompt(resolved)
    marker = "LATIN AMERICAN THREATS"

    def _with_block(val: str) -> str:
        if marker in val:
            return val
        voice = "=== TABLE VOICE (EVERY GAME) ==="
        if voice in val:
            return val.replace(voice, block.rstrip() + "\n\n" + voice, 1)
        return val.rstrip() + "\n\n" + block

    base = ""
    for key in ("text", "gm_prompt", "prompt"):
        val = built.get(key)
        if isinstance(val, str) and val.strip():
            base = val
            break
    new_text = _with_block(base) if base else block
    built["text"] = new_text
    built["gm_prompt"] = new_text
    if isinstance(built.get("prompt"), str) and built["prompt"].strip() and marker not in built["prompt"]:
        built["prompt"] = _with_block(built["prompt"])
    built["la_threats"] = [{"id": t["id"], "label": t["label"]} for t in resolved]
    return built
