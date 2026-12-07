"""Official Kult: Divinity Lost scenario catalog for Stories.

Short GM synopses only — not full scenario text. Prefer the published PDF
at the table for maps, pregens, and scene-by-scene beats.

16 entries: 10 full scenarios + 6 Quickplays.
"""

from __future__ import annotations

import random
from typing import Any, Optional

# kind: "scenario" (full) | "quickplay"
# Order matches the Stories dropdown (Full first, then Quickplay).
KULT_SCENARIOS: list[dict[str, Any]] = [
    # ── Full scenarios (10) ──────────────────────────────────────────────
    {
        "id": "it_started_and_ended_with_screams",
        "title": "It Started and Ended with Screams",
        "kind": "scenario",
        "author": "Matthew Dawkins et al.",
        "source": "KULT: Divinity Lost — It Started and Ended with Screams",
        "tagline": (
            "St. Jude’s Center for Troubled Youths is a battleground between Metropolis and Inferno."
        ),
        "synopsis": (
            "Trauma and the moral right to retribution. St. Jude’s Center for Troubled Youths is a "
            "battleground between a Seraphim of Geburah and a razide of Inferno, with inmates and "
            "staff caught between. PCs must choose a side — Metropolis or Inferno — with lives and "
            "souls in the middle. Horror Contract critical."
        ),
        "hooks": [
            "Open on the bus to St. Jude’s; flashbacks establish how each PC arrived.",
            "Keep adults’ sins opaque until the kids dig; Stability before combat.",
            "The radio’s ‘kindly’ voice is never neutral — every gift has a leash.",
        ],
        "pregens": [],
    },
    {
        "id": "judgement",
        "title": "Judgement",
        "kind": "scenario",
        "author": "Matthew Dawkins et al.",
        "source": "KULT: Divinity Lost — Judgement",
        "tagline": (
            "Phoenix heatwave, illegal clinics, and a family caught between a Death Magician and a lictor."
        ),
        "synopsis": (
            "Near-future Phoenix under heatwave and far-right surge. A young woman leaves an illegal "
            "clinic after an abortion; her family and lover are pregens. A Death Magician protégé "
            "seeks revenge for his mentor through that family — unaware the true killer is a lictor "
            "with claws deep in the household. Collision of agendas, no clean justice."
        ),
        "hooks": [
            "Open after a clinic procedure or a church ‘rescue’ that feels too clean.",
            "Lean into successes-with-complications; help from either side worsens the bind.",
            "Keep possession pressure personal and escalating.",
        ],
        "pregens": [
                {
                        "id": "angelica_caldwell",
                        "name": "Angelica Caldwell",
                        "role": "Art student at the center of the opening crisis",
                        "notes": "Suggested Archetypes: The Artist, The Occultist, The Seeker."
                },
                {
                        "id": "tyler_egerton",
                        "name": "Tyler Egerton",
                        "role": "Angelica’s lover; medical student and Wayne Mynatt’s apprentice",
                        "notes": "Suggested Archetypes: The Careerist, The Occultist, The Avenger."
                },
                {
                        "id": "jessica_caldwell",
                        "name": "Jessica Caldwell",
                        "role": "Angelica’s mother; Phoenix Police detective",
                        "notes": "Suggested Archetypes: The Agent, The Avenger, The Detective."
                },
                {
                        "id": "george_caldwell",
                        "name": "George Caldwell",
                        "role": "Angelica’s father; artist working for the Church of Heavenly Unity",
                        "notes": "Suggested Archetypes: The Artist, The Broken, The Careerist."
                },
                {
                        "id": "genesis_caldwell",
                        "name": "Genesis Caldwell",
                        "role": "Angelica’s sister; devoted member of the megachurch",
                        "notes": "Suggested Archetypes: The Artist, The Disciple, The Prophet."
                }
        ],
    },
    {
        "id": "an_echo_from_the_past",
        "title": "An Echo From the Past",
        "kind": "scenario",
        "author": "Gunilla Jonsson & Michael Petersén",
        "source": "KULT: Divinity Lost — An Echo From the Past (LinCon 91 classic)",
        "tagline": (
            "Four strangers on a late-night subway wake as Horsemen while the Dark Messiah breaks seals."
        ),
        "synopsis": (
            "Late-night subway. Three strangers opposite the PCs feel strangely familiar — then "
            "something terrible is about to happen. Classic Kult: Lictors keep the Illusion, while "
            "the Dark Messiah (once crucified under another name) works to tear it. Religious imagery "
            "as metaphor; objectionable for some tables — warn players."
        ),
        "hooks": [
            "Start mid-flicker on the subway as the first seal breaks elsewhere.",
            "Hand memory memos gradually; never dump the full past in scene one.",
            "Disasters hit news feeds — survivors call them weather, not revelation.",
        ],
        "pregens": [],
    },
    {
        "id": "seven_sisters",
        "title": "Seven Sisters",
        "kind": "scenario",
        "author": "Petter Nallo et al.",
        "source": "KULT: Divinity Lost — Seven Sisters",
        "tagline": (
            "Berlin, February 1945: extract or kill a compromised MI6 asset as Inferno bleeds through the ruins."
        ),
        "synopsis": (
            "Berlin, February 1945 — two months before the Red Army takes the city. Allied informants "
            "(six pregens) are sent to locate double agent Nick Laughton: extract him if possible, "
            "kill him if not. Bomb-scarred streets, Gestapo pressure, and occult rot under the "
            "collapsing Reich."
        ),
        "hooks": [
            "Open with parachute drop south of Teltow into blackout Berlin.",
            "Show Inferno in glimpses under bombing; do not over-explain early.",
            "Extraction preferred; execution if Laughton cannot be brought home.",
        ],
        "pregens": [
                {
                        "id": "george_patel",
                        "name": "George Patel",
                        "role": "French exile occultist / Metropolis extraction specialist",
                        "notes": "Alias in Berlin. Partially awakened; recommended always in the group."
                },
                {
                        "id": "felix_bauer",
                        "name": "Felix Bauer",
                        "role": "Berliner printworks owner; MI6 informant / Volkssturm cover",
                        "notes": "Local contacts and fuel. No alias — he is himself."
                },
                {
                        "id": "cecil_drummond",
                        "name": "Cecil Drummond",
                        "role": "MI6 desk officer leading the Berlin extraction",
                        "notes": "Cover: Anton Hoffman. Speaks impeccable German."
                },
                {
                        "id": "richard_farley",
                        "name": "Richard Farley",
                        "role": "SAS sergeant; anti-fascist combat veteran",
                        "notes": "Cover: Bruni Scarci. Languages and violence."
                },
                {
                        "id": "charlotte_weisz",
                        "name": "Charlotte Weisz",
                        "role": "Jewish nurse in hiding with Mrs. Isenburg",
                        "notes": "Cover: Natalie Schlossmann. Seeking escape and Isenburg."
                },
                {
                        "id": "erna_weisz",
                        "name": "Erna Weisz",
                        "role": "Charlotte’s sister; occult theory from Isenburg’s library",
                        "notes": "Cover: Hanne Schlossman. Enhanced Awareness."
                }
        ],
    },
    {
        "id": "the_downfall",
        "title": "The Downfall",
        "kind": "scenario",
        "author": "Petter Nallo et al.",
        "source": "KULT: Divinity Lost — The Downfall",
        "tagline": (
            "A missing writer, four hunters with secret agendas, and Passion as a path to divinity — or damnation."
        ),
        "synopsis": (
            "Search for missing young writer Noah, consumed by a strange sexual neurosis after a "
            "darthea possession. Erotic visions poured into text; then he fled into extreme pleasures. "
            "Theme: facets of Passion — love, lust, greed, enlightenment — with PC hidden agendas "
            "engineered to collide as the investigation deepens. Horror Contract mandatory."
        ),
        "hooks": [
            "Keep hidden agendas secret until the climax.",
            "Prefer one group path so suspicions bloom between PCs.",
            "Mundane help (cops, posters) costs something rotten; the city is biased.",
        ],
        "pregens": [
                {
                        "id": "twin_sister",
                        "name": "The Twin Sister",
                        "role": "Noah’s twin; determined to find him at any cost",
                        "notes": "Aware outline — light or dark version. Hidden agenda secret until climax."
                },
                {
                        "id": "girlfriend",
                        "name": "The Girlfriend",
                        "role": "Noah’s partner hunting him through the city",
                        "notes": "Aware outline — light or dark version. Hidden agenda secret until climax."
                },
                {
                        "id": "classmate",
                        "name": "The Classmate",
                        "role": "Foreign student tied to Noah’s university circle",
                        "notes": "Aware outline — light or dark version. Hidden agenda secret until climax."
                },
                {
                        "id": "professor",
                        "name": "The Professor",
                        "role": "Faculty contact with a colorful past and healing hands",
                        "notes": "Aware outline — light or dark version. Hidden agenda secret until climax."
                }
        ],
    },
    {
        "id": "the_driver",
        "title": "The Driver",
        "kind": "scenario",
        "author": "Petter Nallo et al.",
        "source": "KULT: Divinity Lost — The Driver (Horror Starter)",
        "tagline": (
            "Solo improv chase: empty tank, Nevada night, and three choices that invent the horror."
        ),
        "synopsis": (
            "Improv-heavy one-player (or small table) starter. A fugitive speeds through the Nevada "
            "desert night in a dying Dodge muscle car — fuel empty, AC broken, something in pursuit. "
            "Player chooses one Advantage (custom .45 rounds, WWI bayonet heirloom, or someone waiting "
            "in the desert) and what appears ahead (decayed hotel, retro gas station, sage-green house). "
            "Build from those picks. Horror Contract first."
        ),
        "hooks": [
            "Read the Driver setup aloud; force each choice before the next.",
            "End setup with: car dies short of the building — What do you do?",
            "Escalate pursuers and companion NPCs when improvisation stalls.",
        ],
        "pregens": [],
    },
    {
        "id": "the_shunned",
        "title": "The Shunned",
        "kind": "scenario",
        "author": "Petter Nallo et al.",
        "source": "KULT: Divinity Lost — The Shunned",
        "tagline": (
            "After a school shooting, Devonsport’s outcasts prepare a night when Inferno walks the streets."
        ),
        "synopsis": (
            "Port town Devonsport after a school shooting. Federal vans leave; healing never comes. "
            "For a century a lictor of Yesod ruled through greed — then grew complacent. Infernal "
            "whispers through Grace and lost youth Eric Switzer tear the town’s Illusion. Fear in "
            "every sideways look; power struggle between corporate Yesod grip and rising Inferno."
        ),
        "hooks": [
            "Open days after the feds leave — town wants to ‘heal’; something still listens.",
            "Sideways looks and unfinished hugs before any monster shows.",
            "Jessica recruits delicately; Grace recruits the already broken.",
        ],
        "pregens": [
                {
                        "id": "dwayne_mclean",
                        "name": "Dwayne Mclean",
                        "role": "Corrupt / semi-retired police chief",
                        "notes": "Hired by Jessica Inzeo to investigate the school shooting aftermath."
                },
                {
                        "id": "james_marra",
                        "name": "James Marra",
                        "role": "Nosy private investigator",
                        "notes": "Cash jobs for Inzeo Construction; brother Bill is a later victim."
                },
                {
                        "id": "toby_hoivok",
                        "name": "Toby Hoivok",
                        "role": "Broken Iraq War veteran",
                        "notes": "Helps uncle Phillip Dapperton; bad reputation in Devonsport."
                },
                {
                        "id": "sylvia_speers",
                        "name": "Sylvia Speers",
                        "role": "Ruthless corporate lawyer for Inzeo Construction",
                        "notes": "Destroys paperwork and drowns lawsuits before court."
                }
        ],
    },
    {
        "id": "desert_whispers",
        "title": "Desert Whispers",
        "kind": "scenario",
        "author": "Petter Nallo et al.",
        "source": "KULT: Divinity Lost — Desert Whispers",
        "tagline": (
            "Spring Break in Juárez: a free desert party that finishes the King of Slaughter’s offering."
        ),
        "synopsis": (
            "Four University of Texas students spend Spring Break in Ciudad Juárez looking for cheap "
            "thrills. They stumble into a desert party hosted by César Donaldo — the King of Slaughter "
            "— a Herald of Violence cultist who owes an Infernal crown two hundred souls. Short, "
            "intense modern slasher: isolation, gore, and no safe ride home once the killing starts."
        ),
        "hooks": [
            "Sell hedonism hard before the first kill; then isolate and confuse.",
            "Whispers in the desert wind tug each PC’s resentments and fears.",
            "When the Herald manifests, shatter the Illusion without mercy.",
        ],
        "pregens": [
                {
                        "id": "anabelle_dawson",
                        "name": "Anabelle Dawson",
                        "role": "UT sophomore — Women & Gender Studies; party organizer",
                        "notes": "Wants the others to relax; eyes on Buck."
                },
                {
                        "id": "raul_menendez",
                        "name": "Raul Menendez",
                        "role": "UT junior — art student hunting his ex at the desert party",
                        "notes": "Hoping Peter Paulson is there."
                },
                {
                        "id": "daisy_peterson",
                        "name": "Daisy Peterson",
                        "role": "UT junior — pre-med / conspiracy podcast wannabe",
                        "notes": "Chasing organ-theft rumors and missing friend Miguel."
                },
                {
                        "id": "buck_jones",
                        "name": "Buck Jones",
                        "role": "UT sophomore — athletic scholarship / business major",
                        "notes": "Hothead with a meth secret; came for Anabelle and a score."
                }
        ],
    },
    {
        "id": "hell_is_other_people",
        "title": "Hell is Other People",
        "kind": "scenario",
        "author": "Petter Nallo et al.",
        "source": "KULT: Divinity Lost — Hell is Other People",
        "tagline": (
            "A limousine ride with The Driver — Gamaliel’s servant — who knows every secret desire."
        ),
        "synopsis": (
            "The entire session happens in the back of a limousine. The GM plays The Driver — tall, "
            "androgynous, disturbing — who narrates to an invisible audience while revealing the three "
            "passengers’ buried truths. Under four hours; Isolation rules apply (no contact outside "
            "the car). Three loaded props wait in the backseat: a drill, a BDSM collar that will not "
            "come off, and a vial labeled sulphuric acid."
        ),
        "hooks": [
            "Only Driver speaks until each passenger is invited in.",
            "Play Iggy Pop’s ‘The Passenger’ as a recurring motif.",
            "Never leave the car’s social pressure; outside is always worse.",
        ],
        "pregens": [
                {
                        "id": "yves_saint_clair",
                        "name": "Yves Saint-Clair",
                        "role": "The Bishop — man of power in the limousine",
                        "notes": "Loves Laurent; blackmail and Gamaliel pressure."
                },
                {
                        "id": "sandra_black",
                        "name": "Sandra Black (Anette Saint-Clair)",
                        "role": "The Actress — Yves’s daughter / party-girl starlet",
                        "notes": "Needs father’s love and inheritance; stalker pressure."
                },
                {
                        "id": "laurent",
                        "name": "Laurent",
                        "role": "The Photographer — denim-wearing passenger",
                        "notes": "Torn between Sandra and destroying priests; works for Loretta."
                }
        ],
    },
    {
        "id": "his_last_hope",
        "title": "His Last Hope",
        "kind": "scenario",
        "author": "Petter Nallo et al.",
        "source": "KULT: Divinity Lost — His Last Hope",
        "tagline": (
            "Old friends pulled into Thomas Kristofferson’s last bid to escape Samael’s purgatory."
        ),
        "synopsis": (
            "A short one-shot / intro to Kult. The PCs are pulled into a desperate man’s final bid "
            "to escape eternal punishment under Samael’s shadow. Jackals, foster-home massacre "
            "echoes, and the PCs’ own terrors surface as Thomas’s last hope — the player characters "
            "— becomes the only coin left to spend. Heavy content — Horror Contract required."
        ),
        "hooks": [
            "Open with Thomas’s dying fire and footsteps in the house — then cut to the PCs’ call.",
            "Friendship history is the emotional core; Inferno is the pressure.",
            "Reveal Nepharite/purgatory truths late; keep early scenes personal.",
        ],
        "pregens": [
                {
                        "id": "gabrielle",
                        "name": "Gabrielle",
                        "role": "The Goth — studio musician / sound tech; childhood Angel",
                        "notes": "Age 32. Old friend of Thomas Kristofferson."
                },
                {
                        "id": "michael",
                        "name": "Michael",
                        "role": "Private security guard; childhood Angel",
                        "notes": "Age 32. Temper and underground fights."
                },
                {
                        "id": "ralph",
                        "name": "Ralph",
                        "role": "The Geek — programmer / conspiracy hoarder; childhood Angel",
                        "notes": "Age 32. Blackmail Dark Secret."
                },
                {
                        "id": "ursula",
                        "name": "Ursula",
                        "role": "The Freak — welder / outcast; childhood Angel",
                        "notes": "Age 32. Looking for hope and stability."
                }
        ],
    },
    # ── Quickplay scenarios (6) ──────────────────────────────────────────
    {
        "id": "qp_oakwood_heights",
        "title": "Oakwood Heights",
        "kind": "quickplay",
        "author": "Petter Nallo",
        "source": "KULT: Divinity Lost — Quickplay Scenario — Oakwood Heights",
        "tagline": (
            "Franklin Mills fled a devouring mother — then returned to sacrifice another family’s child."
        ),
        "synopsis": (
            "Franklin Mills fled a devouring mother and a cursed childhood — then returned decades "
            "later to Oakwood Heights to sacrifice another family’s child for his own liberation. "
            "PCs unconsciously tear down the barriers he built; as the Illusion crumbles, their own "
            "horrors awaken. Domestic dread, closet-Devil trauma, and a neighborhood that will not "
            "stay ordinary."
        ),
        "hooks": [
            "Open in a quiet suburban evening that feels one degree too still.",
            "Let domestic detail do the horror before any Devil shows.",
            "Franklin’s barriers fail when the PCs dig — reward investigation with Stability risk.",
        ],
        "pregens": [
                {
                        "id": "felicia_jenner",
                        "name": "Felicia Jenner",
                        "role": "Detroit homicide detective who arrested Franklin Mills",
                        "notes": "Partner Clark Glover died during the arrest."
                },
                {
                        "id": "joshua_katz",
                        "name": "Joshua Katz",
                        "role": "Prosecutor arranging the crime-scene tour",
                        "notes": "Careerist perfectionist from Washington, D.C."
                },
                {
                        "id": "caitlyn_dehamre",
                        "name": "Caitlyn Dehamre",
                        "role": "Psychologist evaluating Franklin; wants the book deal",
                        "notes": "Blog: Mazes of the Murderous Mind."
                },
                {
                        "id": "aidan_kostroff",
                        "name": "Aidan Kostroff",
                        "role": "Uniformed officer first on scene; traumatized by Franklin",
                        "notes": "On sick-leave; itching to prove he is still competent."
                }
        ],
    },
    {
        "id": "qp_atrocity_exhibition",
        "title": "The Atrocity Exhibition",
        "kind": "quickplay",
        "author": "Jason Fryer",
        "source": "KULT: Divinity Lost — Quickplay Scenario — The Atrocity Exhibition",
        "tagline": (
            "Midnight unveiling of Vauquelin’s Triumph De La Mort — and rumors the artist walked back."
        ),
        "synopsis": (
            "Midnight unveiling at the Cecil Throne Art Centre: Guy Vauquelin’s entire Triumph De La "
            "Mort — the Atrocity Exhibition — assembled for the first time in decades. Mad virtuoso "
            "rumored to have studied at Death’s feet; suicide left the paintings scattered until now. "
            "Ghostly sightings, possible returned artist, and an opening no one will forget. Fits most "
            "Archetypes; socialites and artists slot in cleanly."
        ),
        "hooks": [
            "Open at the velvet rope / invitation desk before the lights go down.",
            "Sell the paintings as beautiful and wrong; Stability before combat.",
            "Whispers of Vauquelin’s return stay rumors until the table forces a reveal.",
        ],
        "pregens": [],
    },
    {
        "id": "qp_island_of_the_dead",
        "title": "The Island of the Dead",
        "kind": "quickplay",
        "author": "Robin Liljenberg",
        "source": "KULT: Divinity Lost — Quickplay Scenario — The Island of the Dead",
        "tagline": (
            "Plane wreck survivors marooned on Babingepa — an island soaked in Golab’s suffering."
        ),
        "synopsis": (
            "Jumbo jet down in the Indian Ocean; survivors marooned on Babingepa. The island is soaked "
            "in Babi Ngepet — an Incarnation of Death Angel Golab — demanding drawn-out sacrificial "
            "suffering. Rival native tribes and a cult of earlier shipwrecked sailors; Illusion thin "
            "toward the realms of the dead. Themes: survival, sacrifice, guilt."
        ),
        "hooks": [
            "Open in the wreck / beach scramble; establish who still has water and who does not.",
            "Show the island’s wrongness in flora and sound before naming Golab.",
            "Force hard choices: who eats, who bleeds, who bargains with the island.",
        ],
        "pregens": [
                {
                        "id": "amber_wilson",
                        "name": "Amber Wilson",
                        "role": "Party-girl survivor on the Bangkok–New York flight",
                        "notes": "Hangover and a secret about Blondie."
                },
                {
                        "id": "simon_wilkes",
                        "name": "Simon Wilkes",
                        "role": "Technology engineer flying home to his fiancée",
                        "notes": "Anxiety over infidelity and an island side-trip."
                },
                {
                        "id": "wendy_lydon",
                        "name": "Wendy Lydon",
                        "role": "Business-class executive returning from a Yangzin trip",
                        "notes": "Colleague Bryan beside her; fuming under a smile."
                },
                {
                        "id": "adam_gaulin",
                        "name": "Adam Gaulin",
                        "role": "Twelve-year-old boy in business class with his father",
                        "notes": "Minecraft on the iPad; secrets with Gan in Bangkok."
                }
        ],
    },
    {
        "id": "qp_laraine_estate",
        "title": "The Laraine Estate",
        "kind": "quickplay",
        "author": "Sarah Richardson",
        "source": "KULT: Divinity Lost — Quickplay Scenario — The Laraine Estate",
        "tagline": (
            "Urban explorers hunt a missing peer in a swamp estate ruled by a Mad Angel of ‘love.’"
        ),
        "synopsis": (
            "Urban explorers hunt a missing peer who entered the swamp-side Laraine Estate and never "
            "left — footage shows her screaming about a beautiful fire. A Mad Angel that believes "
            "itself Archon of Love nests in the basement with devotees performing ‘acts of love.’ "
            "Theme: every shade of love twisted. Five pregens, map, southern backwater estate."
        ),
        "hooks": [
            "Open with the missing explorer’s last footage — beautiful fire, then static.",
            "Let the estate feel abandoned until the basement demands commitment.",
            "Twist every ‘act of love’ into a cost; never make the Angel’s dogma safe.",
        ],
        "pregens": [
                {
                        "id": "chen_wu",
                        "name": "Chen Wu",
                        "role": "Student / urban explorer; Popper Polly’s adrenaline rival",
                        "notes": "Dark Secret: Guilty of Crime (sister drowned under their care)."
                },
                {
                        "id": "paz_laraine_ortiz",
                        "name": "Paz Laraine-Ortiz",
                        "role": "Student / urban explorer; last Laraine descendant",
                        "notes": "Dark Secret: Family Curse. Occult Studies."
                },
                {
                        "id": "jona_jahani",
                        "name": "Jona Jahani",
                        "role": "Student / urban explorer; Maram’s younger sibling",
                        "notes": "Dark Secret: Family Secret (ritual sacrifice of Mariah)."
                },
                {
                        "id": "desi_reyes",
                        "name": "Desi Reyes",
                        "role": "Private investigator hired to find Popper Polly",
                        "notes": "Secretly romantically involved with Polly. Possessed and Haunted."
                },
                {
                        "id": "cassidy_devlin",
                        "name": "Cassidy Devlin",
                        "role": "Desi’s sidekick / researcher",
                        "notes": "Dark Secret: Pact with Dark Powers."
                }
        ],
    },
    {
        "id": "qp_the_summit",
        "title": "The Summit",
        "kind": "quickplay",
        "author": "Matthew Dawkins",
        "source": "KULT: Divinity Lost — Quickplay Scenario — The Summit",
        "tagline": (
            "Chase cultists into a condemned high-rise; climb through body horror to reclaim what was stolen."
        ),
        "synopsis": (
            "Isolation and what humans do when pushed past sanity. Something precious is taken into "
            "an abandoned luxury high-rise district; PCs chase thugs/cultists into geologically "
            "‘condemned’ blocks. Climb the tower through body horror and an Inferno cult to reclaim "
            "what was stolen. One- or two-session arc; parents, high-schoolers, or mob cohorts all "
            "work as hooks."
        ),
        "hooks": [
            "Open on the theft / abduction; give a reason the PCs must climb tonight.",
            "Each floor escalates isolation and body wrongness; do not rush the summit.",
            "The precious thing may not want to leave — or may not be what they thought.",
        ],
        "pregens": [],
    },
    {
        "id": "qp_la_cena",
        "title": "La Cena",
        "kind": "quickplay",
        "author": "Jacqueline Bryk",
        "source": "KULT: Divinity Lost — Quickplay Scenario — La Cena",
        "tagline": (
            "Miami / Little Havana, 1967: a seven-course Cruz family reunion dinner — too close."
        ),
        "synopsis": (
            "Miami / Little Havana, 1967. The Cruz family throws a seven-course welcome dinner for "
            "eldest son Eduardo, back on the last Freedom Flight of the month. Everyone in one humid "
            "dining room — too close. Three Acts, up to five PCs as family members (Rafael, Ana, "
            "Anton, twins, Sol…); unused pregens become NPCs. Hope they don’t find out, mijo."
        ),
        "hooks": [
            "Keep the whole night in the dining room / kitchen; Isolation by social pressure.",
            "Serve courses as act breaks; each course tightens a secret.",
            "Unused pregens are NPCs with agendas — never empty chairs.",
        ],
        "pregens": [
                {
                        "id": "rafael_cruz",
                        "name": "Rafael Cruz",
                        "role": "Cruz patriarch — bellowing provider",
                        "notes": "Unused pregens become NPCs at the table."
                },
                {
                        "id": "ana_cruz",
                        "name": "Ana Prieto y Cruz",
                        "role": "Cruz matriarch — alcoholic Catholic mother",
                        "notes": "Children are her everything; hates Rafael."
                },
                {
                        "id": "anton_cruz",
                        "name": "Anton Cruz",
                        "role": "Second son — medical resident at Mercy Hospital",
                        "notes": "Protects Sol; terrifying visions."
                },
                {
                        "id": "learco_cruz",
                        "name": "Learco Cruz",
                        "role": "Twin — high-school freshman",
                        "notes": "Shielded only by Ramira."
                },
                {
                        "id": "ramira_cruz",
                        "name": "Ramira Cruz",
                        "role": "Twin — high-school freshman (eldest by seconds)",
                        "notes": "Shielded only by Learco."
                },
                {
                        "id": "sol_cruz",
                        "name": "Sol Cruz",
                        "role": "Youngest Cruz — quiet seven-year-old",
                        "notes": "Hears thoughts; born on American soil."
                },
                {
                        "id": "novia_prieto",
                        "name": "Novia Prieto",
                        "role": "Ana’s younger sister — rent captive",
                        "notes": "Not a Cruz by name; coerced by Rafael."
                }
        ],
    },
]

SCENARIO_BY_ID = {s["id"]: s for s in KULT_SCENARIOS}

# Flat index: pregen id → {…, scenario_id, scenario_title}
PREGEN_BY_ID: dict[str, dict[str, Any]] = {}
for _scen in KULT_SCENARIOS:
    for _pg in _scen.get("pregens") or []:
        PREGEN_BY_ID[_pg["id"]] = {
            **dict(_pg),
            "scenario_id": _scen["id"],
            "scenario_title": _scen["title"],
        }


def _dropdown_label(scen: dict[str, Any]) -> str:
    if scen.get("kind") == "quickplay":
        return f"[Quickplay] {scen['title']}"
    return scen["title"]


def _public_pregen(pg: dict[str, Any], scen: dict[str, Any]) -> dict[str, Any]:
    return {
        "id": pg["id"],
        "value": f"pregen:{pg['id']}",
        "name": pg["name"],
        "label": pg["name"],
        "role": pg.get("role") or "",
        "notes": pg.get("notes") or "",
        "scenario_id": scen["id"],
        "scenario_title": scen["title"],
    }


def public_scenario_lists() -> dict[str, Any]:
    full = [s for s in KULT_SCENARIOS if s.get("kind") == "scenario"]
    quick = [s for s in KULT_SCENARIOS if s.get("kind") == "quickplay"]

    def _row(s: dict[str, Any]) -> dict[str, Any]:
        pregens = [_public_pregen(p, s) for p in (s.get("pregens") or [])]
        return {
            "id": s["id"],
            "title": s["title"],
            "label": _dropdown_label(s),
            "kind": s["kind"],
            "author": s.get("author") or "",
            "source": s.get("source") or "",
            "tagline": s.get("tagline") or "",
            "synopsis": s.get("synopsis") or "",
            "hooks": list(s.get("hooks") or []),
            "pregens": pregens,
            "pregen_count": len(pregens),
        }

    scenarios = [_row(s) for s in KULT_SCENARIOS]
    with_pregens = [s for s in scenarios if s["pregen_count"]]
    return {
        "scenarios": scenarios,
        "scenario_groups": [
            {"label": "Full scenarios", "scenarios": [_row(s) for s in full]},
            {"label": "Quickplay scenarios", "scenarios": [_row(s) for s in quick]},
        ],
        "scenario_count": len(KULT_SCENARIOS),
        "scenarios_with_pregens": with_pregens,
        "pregen_scenario_count": len(with_pregens),
    }


def get_scenario_by_id(scen_id: str | None) -> Optional[dict[str, Any]]:
    if not scen_id or scen_id in ("", "__NONE__", "none"):
        return None
    return dict(SCENARIO_BY_ID[scen_id]) if scen_id in SCENARIO_BY_ID else None


def resolve_scenario(scen_id: str | None) -> Optional[dict[str, Any]]:
    """Resolve dropdown value: None, Random, or a catalog id / title."""
    if not scen_id or scen_id in ("", "__NONE__", "none"):
        return None
    if scen_id == "__RANDOM__":
        return dict(random.choice(KULT_SCENARIOS))
    hit = get_scenario_by_id(scen_id)
    if hit:
        return hit
    for s in KULT_SCENARIOS:
        if s["title"].lower() == scen_id.lower():
            return dict(s)
    return None


def resolve_pregen(pregen_id: str | None) -> Optional[dict[str, Any]]:
    """Resolve a Stories dropdown value: pregen:<id> or bare catalog id."""
    if not pregen_id or pregen_id in ("", "__NONE__", "none", "__RANDOM__"):
        return None
    raw = str(pregen_id).strip()
    if raw.startswith("pregen:"):
        raw = raw.split(":", 1)[1].strip()
    hit = PREGEN_BY_ID.get(raw)
    return dict(hit) if hit else None


def format_pregen_for_prompt(pg: dict[str, Any], *, slot: int | None = None) -> str:
    head = (
        f"- MAIN PLAYER CHARACTER {slot} — OFFICIAL SCENARIO PREGEN "
        f"from {pg.get('scenario_title') or 'published scenario'} "
        "(use this sheet outline; do not invent a different PC):"
        if slot
        else (
            f"- OFFICIAL SCENARIO PREGEN from {pg.get('scenario_title') or 'published scenario'} "
            "(use this sheet outline; do not invent a different PC):"
        )
    )
    return "\n".join([
        head,
        f"- Name: {pg.get('name') or '—'}",
        f"  * Role: {pg.get('role') or '—'}",
        f"  * Notes: {pg.get('notes') or '—'}",
        "  * Prefer the published PDF character sheet for full Attributes, "
        "Dark Secrets, Advantages, and Relations.",
    ])


def format_scenario_for_prompt(scen: dict[str, Any] | None) -> str:
    if not scen:
        return (
            "None locked — build from city / hook / catalog picks below. "
            "Do not invent an official published scenario title."
        )
    kind = "Quickplay" if scen.get("kind") == "quickplay" else "Full scenario"
    hooks = scen.get("hooks") or []
    hook_lines = "\n".join(f"  * {h}" for h in hooks) if hooks else (
        "  * Open in the ordinary world; tear the Illusion late."
    )
    pregens = scen.get("pregens") or []
    if pregens:
        preg_lines = "\n".join(
            f"  * {p.get('name')}: {p.get('role') or ''}".rstrip()
            for p in pregens
        )
        preg_block = (
            "\nOFFICIAL PREGENERATED CHARACTERS (offer / lock these when selected "
            "in Stories; unused may become NPCs):\n" + preg_lines + "\n"
        )
    else:
        preg_block = (
            "\nNo fixed named pregens in the published booklet — use made Characters "
            "or build Archetypes at the table.\n"
        )
    return "\n".join([
        f"**{scen['title']}** ({kind})",
        f"Author / source: {scen.get('author') or '—'} — {scen.get('source') or '—'}",
        f"Tagline: {scen.get('tagline') or '—'}",
        "",
        "GM SYNOPSIS (spoilers for the table — do not dump this to players in scene one):",
        scen.get("synopsis") or "",
        "",
        "SESSION HOOKS:",
        hook_lines,
        preg_block,
        "Prefer the published PDF for maps, pregens, and full beats. "
        "Reveal clues a piece at a time. Keep unrevealed GM knowledge as GM knowledge.",
    ])
