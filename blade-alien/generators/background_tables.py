"""Shared Character Creation background tables (Heinrich CoC Guide).

Dropdown catalog for Place of Birth, Birth Events, Childhood / Adolescence /
Adulthood tables, Personal Description, Traits, Ideologies & Beliefs,
Significant People, Relationships, and Meaningful Locations.

Each form field offers None, Random, and every row from the source PDF.
Resolved values are persisted onto character sheets and notes.
"""

from __future__ import annotations

import random
import re
from typing import Any

NONE = "__NONE__"
RANDOM = "__RANDOM__"

# Field id → table metadata + entries (range, name, summary).
TABLES: list[dict[str, Any]] = [
    {
        "id": "place_of_birth",
        "code": "2D",
        "title": "Place of Birth",
        "label": "Place of Birth",
        "entries": [
            {
                "range": "1-50",
                "name": "In a Hospital",
                "summary": "In a Hospital: Roll 1D12 to determine what type of hospital — (1)-(8) A medical hospital; (9)-(10) A military hospital; or (11)-(12) A prison hospital.",
            },
            {
                "range": "51-56",
                "name": "In Your Family’s Home",
                "summary": "In Your Family’s Home: Roll 1D4 to determine where — (1) in the Living or Family room; (2) in a bedroom; (3) in the attic; or (4) in the basement or cellar.",
            },
            {
                "range": "57-60",
                "name": "In a Field (e.g., wheat, wildflowers, meadow).",
                "summary": "In a Field (e.g., wheat, wildflowers, meadow).",
            },
            {
                "range": "61-62",
                "name": "In a Forest",
                "summary": "In a Forest",
            },
            {
                "range": "63",
                "name": "In a Barn",
                "summary": "In a Barn",
            },
            {
                "range": "64",
                "name": "An Empty House (possibly abandoned)",
                "summary": "An Empty House (possibly abandoned)",
            },
            {
                "range": "65",
                "name": "An Abandoned Building",
                "summary": "An Abandoned Building",
            },
            {
                "range": "66",
                "name": "A Cave",
                "summary": "A Cave",
            },
            {
                "range": "67",
                "name": "Abroad",
                "summary": "Abroad: Roll on Table 2A: Country of Origin to find out where, re-rolling any result that matches your actual country of origin.",
            },
            {
                "range": "68-70",
                "name": "In a Land Vehicle (e.g., automobile, bus, truck)",
                "summary": "In a Land Vehicle (e.g., automobile, bus, truck)",
            },
            {
                "range": "71-72",
                "name": "At Sea (e.g., yacht, cargo freighter, oil platform)",
                "summary": "At Sea (e.g., yacht, cargo freighter, oil platform)",
            },
            {
                "range": "73-75",
                "name": "In a Church",
                "summary": "In a Church",
            },
            {
                "range": "76-78",
                "name": "In a Prison Cell",
                "summary": "In a Prison Cell",
            },
            {
                "range": "80-81",
                "name": "In a Laboratory",
                "summary": "In a Laboratory",
            },
            {
                "range": "82-83",
                "name": "In a Corporate Building",
                "summary": "In a Corporate Building",
            },
            {
                "range": "84-85",
                "name": "A Castle",
                "summary": "A Castle",
            },
            {
                "range": "86-87",
                "name": "In a Back Alley",
                "summary": "In a Back Alley",
            },
            {
                "range": "88-89",
                "name": "In a Brothel",
                "summary": "In a Brothel",
            },
            {
                "range": "90-92",
                "name": "In a Bathroom",
                "summary": "In a Bathroom",
            },
            {
                "range": "93-96",
                "name": "In a Club (bar, speakeasy, nightclub)",
                "summary": "In a Club (bar, speakeasy, nightclub)",
            },
            {
                "range": "97-99",
                "name": "In the Lair of a Cult",
                "summary": "In the Lair of a Cult: Roll on Table 17I: Cults to determine what cult.",
            },
            {
                "range": "100",
                "name": "Another Dimension",
                "summary": "Another Dimension: Roll on Table 29A: Another Dimension, ignoring the associated event.",
            },
        ],
    },
    {
        "id": "birth_event",
        "code": "2E",
        "title": "Birth Events",
        "label": "Birth Events",
        "entries": [
            {
                "range": "1-2",
                "name": "Put up for Adoption",
                "summary": "Put up for Adoption: You were adopted at birth. If your previous result on Table 2C: Social Status was either “1: Destitute” or “2: Poor” change your result to “8-9: Affluent.” [T]",
            },
            {
                "range": "3-8",
                "name": "Bizarre Weather",
                "summary": "Bizarre Weather: Unusual weather patterns coincided with your birth (e.g., the most intense blizzard in 100 years; a great drought, flash-flood inducing rain).",
            },
            {
                "range": "9-10",
                "name": "Eclipse",
                "summary": "Eclipse: You were born during an eclipse. Roll High/ Low to determine whether it was Solar or Lunar.",
            },
            {
                "range": "11-15",
                "name": "Mysterious Inheritance",
                "summary": "Mysterious Inheritance: You were granted an inheritance by a mysterious stranger at birth. Roll 1D4 to learn more — (1) a letter (take Player Handout 15: Mysterious Letter); (2) A small fortune (assign highest or second highest Occupational Skill value to Credit Rating); (3) the deed to a property (refer to 53-60: The Deed to a Piece of Property” on Table 15B: Mundane Items; or (4) another kind of possession (refer to",
            },
            {
                "range": "16-18",
                "name": "Public Birth",
                "summary": "Public Birth: Your birth is publicized heavily in local and/or national newspapers. This may have been because of your family’s status, other unusual circumstances accompanying the birth, the results of a newspaper contest cynically organized to promote sales, or any other reason.",
            },
            {
                "range": "19-23",
                "name": "Death in Childbirth",
                "summary": "Death in Childbirth: Your birth mother or surrogate died in childbirth (e.g., natural causes, medical malpractice, family curse). If your birth was the result of a scientific experiment or magical ritual, the individual(s) most responsible for the birth perished.",
            },
            {
                "range": "24-25",
                "name": "Sickly Child",
                "summary": "Sickly Child: You were sickly at birth. Assign your lowest or second lowest Characteristic value to CON. [T]",
            },
            {
                "range": "26-27",
                "name": "Birth Defect",
                "summary": "Birth Defect: You suffer from a serious affliction at birth. Roll on Table 12B: Physical Injury. [IS]",
            },
            {
                "range": "28-29",
                "name": "Healthy Child",
                "summary": "Healthy Child: You are born particularly healthy. Assign your highest remaining Characteristic value to CON.",
            },
            {
                "range": "30-31",
                "name": "Under-Weight",
                "summary": "Under-Weight: You were under-sized at birth. Assign your lowest or second-lowest Characteristic value to SIZ.",
            },
            {
                "range": "32-33",
                "name": "Big-Boned",
                "summary": "Big-Boned: You were a big infant. Assign your highest remaining Characteristic value to SIZ.",
            },
            {
                "range": "34-35",
                "name": "Twins",
                "summary": "Twins: You are part of a set of twins. Roll High/ Low to determine whether you are an identical or fraternal twin. Do not roll on Table 3C: Siblings when prompted.",
            },
            {
                "range": "36",
                "name": "Triplets",
                "summary": "Triplets: You are part of a set of triplets. Roll High/Low to determine whether you are an identical or fraternal triplet. Do not roll on Table 3C: Siblings when prompted.",
            },
            {
                "range": "37-40",
                "name": "Death in the Family",
                "summary": "Death in the Family: Another member of your",
            },
            {
                "range": "41-42",
                "name": "Stolen",
                "summary": "Stolen: You are stolen away from your birth parents shortly after being born.",
            },
            {
                "range": "43-44",
                "name": "Infanticide",
                "summary": "Infanticide: Your birth parents tried to kill you shortly after you are born. Your parents are stopped and you are saved to be given into foster care or possibly adopted.",
            },
            {
                "range": "45",
                "name": "Later-in-Time",
                "summary": "Later-in-Time: Although not born at the same time, you are in all other respects the identical twin of one of your siblings (or all of them). Do not roll on Table 3C: Siblings when prompted and instead roll High/Low to determine if you have two or one siblings.",
            },
            {
                "range": "46-47",
                "name": "Strange Appearance",
                "summary": "Strange Appearance: You have an unusual appearance or other uncommon feature (roll on",
            },
            {
                "range": "48-50",
                "name": "Born Lucky",
                "summary": "Born Lucky: You are born lucky. Gain 20 Luck points.",
            },
            {
                "range": "51-53",
                "name": "Born Unlucky",
                "summary": "Born Unlucky: You are born under a bad sign. Lose 10 Luck points.",
            },
            {
                "range": "54-56",
                "name": "Bad Omens",
                "summary": "Bad Omens: Your birth is accompanied by bad omens (e.g., animals dying, foul weather, a blood moon).",
            },
            {
                "range": "57-58",
                "name": "Strong-Willed",
                "summary": "Strong-Willed: You are born with a powerful will. Assign your highest remaining Characteristic value to POW.",
            },
            {
                "range": "59-60",
                "name": "A Beautiful Infant",
                "summary": "A Beautiful Infant: …and not much has changed since. Assign your highest remaining Characteristic value to APP.",
            },
            {
                "range": "61-62",
                "name": "Physically Fit",
                "summary": "Physically Fit: You are genetically gifted with a strong physique. Assign a combination of your three remaining highest Characteristic values between STR, DEX, and CON.",
            },
            {
                "range": "63-64",
                "name": "Clever",
                "summary": "Clever: You are genetically gifted with a powerful intellect. Assign your highest remaining Characteristic value to INT.",
            },
            {
                "range": "65-66",
                "name": "Genetic Legacy",
                "summary": "Genetic Legacy: You are part of a particular and obvious genetic lineage. This could manifest in as subtle a manner as sharing the same shade and color hair with all you family members, or something more dramatic.",
            },
            {
                "range": "67-68",
                "name": "Heir to Wizards",
                "summary": "Heir to Wizards: You are the heir to a long line of sorcerers. Your current family may be wizards themselves, have relatives who practice witchcraft, or have other such individuals in their family tree.",
            },
            {
                "range": "69",
                "name": "Marked by The Great Old Ones",
                "summary": "Marked by The Great Old Ones: You bear some mark recognizable to individuals steeped in the Cthulhu Mythos (roll on Table 31B: Signs). [PD]",
            },
            {
                "range": "70-72",
                "name": "Blessed by the Elder Gods",
                "summary": "Blessed by the Elder Gods: Take Player Handout 8: The Blessed.",
            },
            {
                "range": "73-75",
                "name": "Family Curse",
                "summary": "Family Curse: You are born into a family that suffers from some kind of curse. Discuss with the Keeper how the curse may be incorporated into the campaign. Alternatively, roll 1D3 to learn more — (1) your blood is sought after by a cult to fuel a particular ritual (roll on Table 17I: Cults); (2) all members of your family die by their 37th birthday; or (3) your family has been cursed by a powerful individual. [ESE]",
            },
            {
                "range": "76-79",
                "name": "Destiny",
                "summary": "Destiny: Your family believes you are fated to fulfill some destiny. Discuss with the Keeper how such a destiny may be incorporated into the campaign. Alternatively, roll 1D4 to learn whether you are destined (1) to recover a particular artifact (roll on Table 16D: Artifacts); (2) be the world’s savior or its destroyer; (3) be a great warrior; or (4) be a great scholar. [ESE]",
            },
            {
                "range": "80-81",
                "name": "Reincarnated",
                "summary": "Reincarnated: You are believed to be a reincarnated in which the reincarnated spirit speaks to you, usually in prophecies and riddles. You may assign your second highest or second lowest Characteristic value to POW. [ESE]",
            },
            {
                "range": "82",
                "name": "Abducted",
                "summary": "Abducted: A cult abducts you at birth (roll on Table 17I: Cults). Roll 1D3 to learn more — (1) you are rescued by a guardian, or a mysterious stranger who raises you as their own; (2) a group of investigators rescues you; or (3) the cult does not sacrifice you, but raises you in their traditions. The cult becomes your Guardian (do not roll on Leader” under Potential Occupations). [SP]",
            },
            {
                "range": "83-84",
                "name": "Momentous Event",
                "summary": "Momentous Event: You are born in connection with some momentous event (e.g., start of the First World War; sinking of the Titanic; turn of the Millennium).",
            },
            {
                "range": "85-88",
                "name": "Unusual Birthmark",
                "summary": "Unusual Birthmark: You are born with an unusual birthmark. Roll on Table 31B: Signs. [PD]",
            },
            {
                "range": "89-91",
                "name": "Unnatural Weather",
                "summary": "Unnatural Weather: Your birth was accompanied by an unexplainable and seemingly unnatural weather event (e.g., blood rain, clouds coalescing into faces, a sky turned purple). [ESE]",
            },
            {
                "range": "92",
                "name": "Mutation",
                "summary": "Mutation: You are born with a strange ability. Roll on Table 17H: Preternatural Powers. [T]",
            },
            {
                "range": "93",
                "name": "Vanishing Twin",
                "summary": "Vanishing Twin: You had a twin that died in utero. Roll High/Low to determine whether the twin was fully or partially reabsorbed by you prior to you birth. [T]",
            },
            {
                "range": "94",
                "name": "Ancestral Ghost",
                "summary": "Ancestral Ghost: During your birth, there were multiple sightings of apparitions resembling deceased ancestors. [ESE]",
            },
            {
                "range": "95",
                "name": "Cursed Destiny",
                "summary": "Cursed Destiny: Take Player Handout 14: The Jade Amulet. [TP]",
            },
            {
                "range": "96",
                "name": "Lone Survivor",
                "summary": "Lone Survivor: You are the sole survivor of a natural or other disaster (e.g., flood, earthquake, train derailment, ship sinking), depending on your place of birth (gain 10 Luck points).",
            },
            {
                "range": "97-98",
                "name": "Letter to My Future Self",
                "summary": "Letter to My Future Self: A letter was delivered to you at birth purportedly written by your future self. Take Player Handout 15: Mysterious Letter. [ESE]",
            },
            {
                "range": "99",
                "name": "Inherited Destiny",
                "summary": "Inherited Destiny: You do not know who gifted it, but since birth you have been wearing one half of a pendant (take Player Handout 3: Pendant of the King). [TP]",
            },
            {
                "range": "100",
                "name": "Inhuman",
                "summary": "Inhuman: Even at birth it is clear that you are not fully human. Take Player Handout 16: The Innsmouth Look. [ESE]",
            },
        ],
    },
    {
        "id": "family_structure",
        "code": "3A",
        "title": "Family Structure",
        "label": "Family Structure",
        "entries": [
            {
                "range": "1-10",
                "name": "Two Parents",
                "summary": "Two Parents: You were raised by two parents (e.g., birth, adoptive, step-parents). Roll on Table 3B: Distinguishing Features for each of your two parents. [SP]",
            },
            {
                "range": "11-13",
                "name": "One Parent",
                "summary": "One Parent: You were raised in a one-parent household, the reasons for which may include death of a birth parent, divorce, adoption, etc. Roll for your one parent on Table 3B: Distinguishing Features. [SP]",
            },
            {
                "range": "14",
                "name": "Group Care",
                "summary": "Group Care: Shortly after being born, you were placed into an orphanage or lived with a series of foster parents, before eventually aging out of state care. Alternatively, depending on your country of origin, you may have been raised in a creche. Do not roll on Table 3B: Distinguishing Features.",
            },
            {
                "range": "15",
                "name": "Relatives",
                "summary": "Relatives: Roll 1D6 to find out what relatives raised you — (1) two grandparents; (2) one grandparent; (3) a couple of aunts/uncles; (4) a single aunt or uncle; (5) you were raised by large extended family, with multiple sets of aunts and uncles, and grandparents; (6) you were raised by distant family relatives, possibly in another country — roll High/Low to determine whether a single distant relative or a couple. Roll on Table 3B: Distinguishing Features for each relative, unless you were raised by a large extended family, in which case roll High/Low to determine whether the family was warm hearted, welcoming, and inclusive, or cool, intrigue-ridden, and controlling. [SP]",
            },
            {
                "range": "16",
                "name": "Sibling",
                "summary": "Sibling: One or more of your siblings was responsible for your upbringing. When rolling on Siblings” to mean you have only one sibling (i.e., the one who raised you). Roll on Table 3B: Distinguishing Features for each of the siblings who had primary responsibility for raising you. [SP]",
            },
            {
                "range": "17-18",
                "name": "Guardian(s)",
                "summary": "Guardian(s): One or more persons not biologically related to you were responsible for your upbringing. Roll 1D10 to find out who — (1)-(2) a court- or state- appointed guardian; (3)-(4) a godparent; (5)-(6) a couple of godparents; (7)-(9) a family friend; (10) a stranger who abducted you at birth (perhaps to raise you as their own; perhaps to utilize you in scientific experiments or occult rituals). Roll on",
            },
            {
                "range": "19-20",
                "name": "Unusual Circumstances",
                "summary": "Unusual Circumstances: Your family structure was very different from most children. Consult your Keeper or roll on Table 32D: Unusual Upbringing.",
            },
        ],
    },
    {
        "id": "distinguishing_features",
        "code": "3B",
        "title": "Distinguishing Features",
        "label": "Distinguishing Features",
        "entries": [
            {
                "range": "1",
                "name": "Memorable Personality",
                "summary": "Memorable Personality: The individual is known for a particular personality trait (roll on Table 9A: Traits).",
            },
            {
                "range": "2",
                "name": "Memorable Injury",
                "summary": "Memorable Injury: The individual suffers from a long-lasting injury. Roll High/Low to determine whether it was a mental health condition (roll on Table 13B: Mental Illness) or a physical injury (roll on Table 12B: Physical Injury).",
            },
            {
                "range": "3",
                "name": "Curious Coincidence",
                "summary": "Curious Coincidence: The individual’s birth was accompanied by one or more unusual circumstances identical to your own. Alternatively, you may roll once on Table 2E: Birth Events if you had no birth events of your own.",
            },
            {
                "range": "4",
                "name": "Hobbyist",
                "summary": "Hobbyist: The individual’s identity is closely connected with a craft, hobby, or unusual skill (roll on Table 19B: Crafts, Hobbies, & Unusual Skills).",
            },
            {
                "range": "5",
                "name": "Special Item",
                "summary": "Special Item: The individual’s identity is closely connected with a particular item. They may love it, or fear it, but in any event spend an inordinate amount of time caring for or fretting about it (refer to Chapter 15: Treasured Possessions).",
            },
            {
                "range": "6",
                "name": "Noteworthy Appearance",
                "summary": "Noteworthy Appearance: The individual is recognizable by a particular “look” (roll on Table 8A: Personal Description).",
            },
            {
                "range": "7",
                "name": "Zealot",
                "summary": "Zealot: The individual is a religious zealot. Roll High/Low to determine whether the particular religion to which they adhere matches your own (see Chapter 4: Adolescence) or differs dramatically (choose an appropriate religion based on their country-of-origin).",
            },
            {
                "range": "8",
                "name": "Military Service",
                "summary": "Military Service: The individual is a military veteran. Roll on Table 21A: Branch of Service to determine what branch and in what capacity they served.",
            },
            {
                "range": "9",
                "name": "(In)famy",
                "summary": "(In)famy: Roll High/Low to determine whether the parent or guardian is famous or infamous. Then re-roll on this table to determine the reason for their fame or infamy.",
            },
            {
                "range": "10",
                "name": "The Other Side",
                "summary": "The Other Side: The parent or guardian is originally from a different social class than your own (see Chapter 2: Origins). For example, if your upbringing was in wealthy circumstances, then their upbringing was originally poor. If you are middle class, roll High/Low to determine whether the individual was previously wealthy or poor.",
            },
            {
                "range": "11",
                "name": "Emotional Relationship",
                "summary": "Emotional Relationship: The individual has a strong relationship with you. Roll High/Low to determine whether the individual has a strong positive bond with you and cares for you deeply, or whether they actively dislike, hate, or resent you (or vice versa, or the feeling may have been mutual).",
            },
            {
                "range": "12",
                "name": "Breach of Trust",
                "summary": "Breach of Trust: Your relationship with the individual is defined by a breach of trust they committed. This might have been leaving the spouse), taking advantage of you (e.g., claiming credit for your accomplishments, physically or emotionally abusing you), or otherwise betraying your trust. Take Player Handout 2: The Disturbed.",
            },
            {
                "range": "13",
                "name": "Strong Belief",
                "summary": "Strong Belief: The individual is closely associated with a particular belief, philosophy, or system of ethics (roll on Table 10A: Ideologies & Beliefs).",
            },
            {
                "range": "14",
                "name": "Unusual Features",
                "summary": "Unusual Features: Roll High/Low to determine whether the individual is closely associated with an exotic taste (roll on Table 31E: Exotic Tastes) or possesses an uncommon feature (roll on Table 31D: Uncommon Features).",
            },
            {
                "range": "15-20",
                "name": "Professional",
                "summary": "Professional: The individual is closely associated with their occupation. Refer to Chapter 18: Occupations. You may record the occupation under your Potential Occupations.",
            },
        ],
    },
    {
        "id": "siblings",
        "code": "3C",
        "title": "Siblings",
        "label": "Siblings",
        "entries": [
            {
                "range": "1-5",
                "name": "No Siblings",
                "summary": "No Siblings: You were an only child.",
            },
            {
                "range": "6-10",
                "name": "One Sibling",
                "summary": "One Sibling: Roll High/Low to determine if you were firstborn or not.",
            },
            {
                "range": "11-15",
                "name": "Two Siblings",
                "summary": "Two Siblings: Roll 1D3 to determine your birth order (e.g., a result of 1 is firstborn).",
            },
            {
                "range": "12",
                "name": "Breach of Trust",
                "summary": "Breach of Trust: Your relationship with the individual is defined by a breach of trust they committed. This might have been leaving the spouse), taking advantage of you (e.g., claiming credit for your accomplishments, physically or emotionally abusing you), or otherwise betraying your trust. Take Player Handout 2: The Disturbed.",
            },
            {
                "range": "13",
                "name": "Strong Belief",
                "summary": "Strong Belief: The individual is closely associated with a particular belief, philosophy, or system of ethics (roll on Table 10A: Ideologies & Beliefs).",
            },
            {
                "range": "14",
                "name": "Unusual Features",
                "summary": "Unusual Features: Roll High/Low to determine whether the individual is closely associated with an exotic taste (roll on Table 31E: Exotic Tastes) or possesses an uncommon feature (roll on Table 31D: Uncommon Features).",
            },
            {
                "range": "15-20",
                "name": "Professional",
                "summary": "Professional: The individual is closely associated with their occupation. Refer to Chapter 18: Occupations. You may record the occupation under your Potential Occupations.",
            },
            {
                "range": "16",
                "name": "Three Siblings",
                "summary": "Three Siblings: Roll 1D4 to determine your birth order (e.g., a result of 1 is firstborn).",
            },
            {
                "range": "17",
                "name": "Four Siblings",
                "summary": "Four Siblings: Roll 1D6, rerolling 6s, to determine your birth order (e.g., a result of 1 is firstborn).",
            },
            {
                "range": "18",
                "name": "Many Siblings",
                "summary": "Many Siblings: Choose how many siblings you have or roll 1D4+4. Make a Luck roll. On a success, you were firstborn.",
            },
            {
                "range": "19",
                "name": "Consumed Sibling",
                "summary": "Consumed Sibling: You had a sibling in utero, but consumed it before it was born.",
            },
            {
                "range": "20",
                "name": "Twins and Triplets",
                "summary": "Twins and Triplets: Roll High/Low to determine whether you have fraternal or identical siblings. Then roll 1D6 to learn how many — (1)-(3) twins; (4-5) triplets; (6) quadruplets.",
            },
        ],
    },
    {
        "id": "childhood_event",
        "code": "3D",
        "title": "Childhood Events",
        "label": "Childhood Events",
        "entries": [
            {
                "range": "1-5",
                "name": "Childhood Toy",
                "summary": "Childhood Toy: You form an attachment with a childhood toy. This could be a stuffed animal, a doll, or some other toy. Take Player Handout 12: Good Luck Charm. [TP]",
            },
            {
                "range": "6-10",
                "name": "Best Friends Forever (Maybe)",
                "summary": "Best Friends Forever (Maybe): You make a childhood friend (even if they may not be entirely friendly). Roll on Table 11B: Relationship. [SP]",
            },
            {
                "range": "11-13",
                "name": "Hiding Place",
                "summary": "Hiding Place: You discover a place no one else knows about. This could be somewhere rural or in the wilderness or somewhere urban such as an abandoned factory or closed warehouse. Refer to Chapter 14: Meaningful Locations to find out more about your childhood haunt. [ML]",
            },
            {
                "range": "14-16",
                "name": "Child Prodigy",
                "summary": "Child Prodigy: You prove to be a child prodigy. Assign your highest remaining characteristic value to INT. Additionally, your genius expresses itself in a particular hobby that leads you to becoming proficient in an associated skill. Roll 1D8 to learn what the hobby is and mark the associated skill as a Non-Occupational Skill: (1) maths (Accounting); (2) lock picking (Locksmithing); (3) clock-making (Mechanical Repair); (4) coding (Computers); (5) chess (Spot Hidden); (6) bibliophile (Library Use); (7) transistor radios (Electrical Repair); or (8) historian (History).",
            },
            {
                "range": "17-18",
                "name": "Crime-Fighter or Accomplice",
                "summary": "Crime-Fighter or Accomplice: You are made complicit in a crime (e.g., served as lookout, provided an alibi). Decide whether you go along (willingly or not) with the crime, or whether you attempt to stop it. If you went along with it, roll Luck. On a failed roll, you are caught and spend several months in a juvenile detention facility. On a successful roll, you are rewarded by criminals for your “service” — refer to Table 15B: Mundane Items, and roll or choose an appropriate result on",
            },
            {
                "range": "19",
                "name": "Fascinated",
                "summary": "Fascinated: You develop a life-long fascination with a particular occupation. Roll 1D6 and record the result under Potential Occupations — (1) Archaeologist; (2) Explorer; (3) Lumberjack; (4) Aviator/Aviatrix; (5) Big Game Hunter; or (6) Zookeeper or Animal Trainer.",
            },
            {
                "range": "20",
                "name": "Physically Fit",
                "summary": "Physically Fit: You are a physically active child, perhaps playing sports or exploring the outdoors. Assign your highest remaining characteristic score to CON. Additionally, roll or select an appropriate result on Table 18B(12): Other Occupations and record the result under Potential Occupations. [PD]",
            },
            {
                "range": "21-22",
                "name": "Bookworm",
                "summary": "Bookworm: You are a studious child — a bookworm - always asking questions or with your nose in a book, destined to learn all you can. Assign your highest remaining characteristic score to EDU. Additionally, record “Book Dealer” and “Librarian” under Potential Occupations. [PD]",
            },
            {
                "range": "23",
                "name": "Growth Spurt",
                "summary": "Growth Spurt: You undergo a growth spurt. Assign your highest remaining characteristic score to SIZ and record “tall” or similar descriptor under Physical Description. Additionally, roll 1D4 or select one of the following to record under Potential Occupations — (1) Acrobat; (2) Athlete; (3) Boxer/Wrestler; or (4) Mountain Climber.",
            },
            {
                "range": "24",
                "name": "Dexterous",
                "summary": "Dexterous: You are a trim and fit child, always climbing whatever is around. Assign your highest remaining characteristic score to DEX. Additionally, record “Acrobat,” “Mountain Climber,” or “Outdoorsman/woman” under Potential Occupations. [PD]",
            },
            {
                "range": "25",
                "name": "Family Move",
                "summary": "Family Move: Your family moves to a new country (choose or roll on Table 2A: Country of Origin). Such a big change leads you to form a close attachment to a particular possession (take Player Handout 12: Good Luck Charm). [TP]",
            },
            {
                "range": "26",
                "name": "Death of a Loved One",
                "summary": "Death of a Loved One: An important person in your life, such as a parent, guardian, sibling, friend, or pet dies. Take Player Handout 2: The Disturbed. Roll on Table 15B: Mundane Possessions to identify one item of theirs that you retain (whether or not it should belong to you).",
            },
            {
                "range": "27-28",
                "name": "Secret Language",
                "summary": "Secret Language: You develop a secret language only you and a select few know, and record the details in a “Personal Code Book.” You may share your language with others (including later, fellow Investigators) to pass messages in secret. [TP]",
            },
            {
                "range": "29-30",
                "name": "Terrible Nightmares",
                "summary": "Terrible Nightmares: Your nights are wracked by terrible night terrors. Roll High/Low to determine whether they have a basis in reality or are entirely imaginary. If they are imaginary, take Player Handout 2: The Disturbed. Otherwise, roll on you saw that inspired the nightmares. [ESE]",
            },
            {
                "range": "31",
                "name": "The Most Beautiful Child",
                "summary": "The Most Beautiful Child: You are almost preternaturally beautiful, and remain that way as you grow up. Assign your highest remaining characteristic value to APP. Record one of the following under Potential Occupations — “Actor,” “Film Star,” or “Entertainer.” [PD]",
            },
            {
                "range": "32-33",
                "name": "Armed Conflict",
                "summary": "Armed Conflict: You experience some kind of armed conflict (e.g., a war, an armed uprising, gang fights). Roll POW. On a fail, take Player Handout 2: The Disturbed as a result of the stress you experience and roll 1D6 or select one of the following to record under Potential Occupations — (1) Soldier; (2) Sailor; (3) Uniformed Police Officer; (4) Agency or Police Detective; (5) Federal Agent; or (6) Doctor of Medicine. On a success, roll 1D6 or select one of the following to record under Potential Occupations instead — (1) Gangster; (2) Thug; (3) Sailor; (4) Soldier; (5) Spy; or (6) Smuggler.",
            },
            {
                "range": "34",
                "name": "Unusual Object",
                "summary": "Unusual Object: You discover something, maybe an object of power, maybe just a keepsake. In any event, you develop a close attachment to it. Refer to Chapter 15: Treasured Possessions. [TP]",
            },
            {
                "range": "35",
                "name": "(Mis)Fortune",
                "summary": "(Mis)Fortune: You encounter something good (or bad). Refer to Chapter 20: (Mis)Fortune.",
            },
            {
                "range": "36",
                "name": "Fame",
                "summary": "Fame: You become famous for doing something or",
            },
            {
                "range": "37-38",
                "name": "Runaway",
                "summary": "Runaway: You run away from home. Roll 1D4 to learn for how long — (1) you return home after 1D12 days; (2) you return home after 1D3+1 weeks, having acquired something (roll 1D6 to determine whether to take — (1) Player Handout 3: The Pendant of the King; (2) Player Handout 14: The Jade Amulet; or (3)-(6) Player Handout 2: The Disturbed); (3) you never return home (record “Drifter” and “Hobo” under Potential Occupations); or (4) you were actually kidnapped (roll on Table 32E: Kidnapped).",
            },
            {
                "range": "39-40",
                "name": "Financial Inheritance",
                "summary": "Financial Inheritance: You inherit a large sum of money. Roll High/Low to determine whether this inheritance is from a distant relative or a mysterious stranger. Assign your highest remaining Occupational Skill value to Credit Rating.",
            },
            {
                "range": "41-43",
                "name": "Bequeathment",
                "summary": "Bequeathment: You are bequeathed an object. Roll High/Low to determine whether this bequeathment is from a distant relation or a mysterious stranger. Then refer to Chapter 15: Treasured Possessions. [TP]",
            },
            {
                "range": "44-45",
                "name": "Upheaval in the Family",
                "summary": "Upheaval in the Family: Your family undergoes some great upheaval. Roll 1D4 to learn more — (1) financial misfortune (assign your lowest remaining Occupational skill to Credit Rating); (2) a family member leaves under mysterious circumstances; (3) a family member is imprisoned, rightly or wrongly (roll on Table 24A: Types of Crime to find out for what); or (4) family splits apart, e.g., parents may divorce, separate (succeed on a POW roll or take Player Handout 2: The Disturbed).",
            },
            {
                "range": "46-50",
                "name": "Hobby",
                "summary": "Hobby: You pick up a hobby. Roll on Table 19B: Crafts, Hobbies, and Unusual Skills.",
            },
            {
                "range": "51-52",
                "name": "Discovery",
                "summary": "Discovery: The circumstances under which you received this item are yours to determine, but roll 1D6 to learn what you receive — (1)-(2) Player Handout 12: The Good Luck Charm; (3) Player Handout 3: The Pendant of the King; or (4)-(6) refer to Chapter 15: Treasured Possessions. [TP]",
            },
            {
                "range": "53-54",
                "name": "Personality",
                "summary": "Personality: Your personality develops in connection with your childhood experiences (roll on Table 9A: Personality Traits). [T]",
            },
            {
                "range": "55",
                "name": "Significant People",
                "summary": "Significant People: A person in your life, possibly newly met, becomes important to you. Refer to",
            },
            {
                "range": "56",
                "name": "Mental Illness",
                "summary": "Mental Illness: You develop some kind of mental affliction. Roll on Table 12B: Mental Illness. [PM]",
            },
            {
                "range": "57-58",
                "name": "Cultural Exchange",
                "summary": "Cultural Exchange: You participate in a cultural exchange program. Choose a result or roll on country you study. Record the country’s language as Language (Other) under Non-Occupational Skills. [ML]",
            },
            {
                "range": "59-63",
                "name": "Sports",
                "summary": "Sports: You become proficient in a sport, though whether you enjoy playing it is up to you. Refer to “62-71: Sports” on Table 19B: Craft, Hobbies, and Unusual Skills. Record “Athlete” under Potential Occupations. Additionally, you may assign one of your remaining highest characteristic values to STR, CON, DEX, or SIZ.",
            },
            {
                "range": "64-66",
                "name": "Linguistics",
                "summary": "Linguistics: You learn to speak a foreign language. Record a foreign language of your choice (or roll on Table 2A: Country of Origin) as Language (Other) under your Non-Occupational Skills.",
            },
            {
                "range": "67-69",
                "name": "Kidnapped",
                "summary": "Kidnapped: You are kidnapped (roll on Table 32E: Kidnapped).",
            },
            {
                "range": "70-73",
                "name": "Allergies",
                "summary": "Allergies: You develop an allergy. Roll 1D3 to find out what allergy: (1) A common food (peanuts, wheat flour); (2) a common medicine; or (3) pollen. [T]",
            },
            {
                "range": "74-77",
                "name": "A Monster Hiding",
                "summary": "A Monster Hiding: You become convinced there is a monster stalking you. Take Player Handout 2: The Disturbed. Roll 1D10 to learn about your fear of the monster hiding — (1) under the bed; (2) in the closet; (3) in the attic; (4) in the woods; (5) in the sewers; (6) in the cellar; (7) in the walls; (8) in the garage; (9) in the well; or (10) in the bathroom. [ESE]",
            },
            {
                "range": "78-80",
                "name": "Curious Neighbor",
                "summary": "Curious Neighbor: You become convinced your neighbor is up to no good and investigate further. Roll 1D8 and refer to Table 32F: Curious Neighbors to find out what you (believe you) discover.",
            },
            {
                "range": "81-86",
                "name": "Imaginary Friend",
                "summary": "Imaginary Friend: You have an imaginary friend. Assign your highest or lowest remaining Characteristic value to POW. Then, roll on Table 32G: Imaginary Friends to find out more about your imaginary friend.",
            },
            {
                "range": "87",
                "name": "Feline Friend",
                "summary": "Feline Friend: You are gifted a kitten. Take Player Handout 7: A Friend to Cats. [TP]",
            },
            {
                "range": "88-89",
                "name": "Fascination with the Ancients",
                "summary": "Fascination with the Ancients: Some children develop a fascination with dinosaurs or astronauts. You became fascinated in a particular culture (roll on Table 31F: Ancient Cultures). [T]",
            },
            {
                "range": "90",
                "name": "Witness",
                "summary": "Witness: Refer to “13: Impossible Escape” on",
            },
            {
                "range": "91",
                "name": "Speak in Tongues",
                "summary": "Speak in Tongues: Refer to “9: Tongues” on Table 32A: Special Events.",
            },
            {
                "range": "92",
                "name": "Indoctrinated",
                "summary": "Indoctrinated: You are indoctrinated (some might say brainwashed) into a particular belief (roll on",
            },
            {
                "range": "93",
                "name": "Patronage",
                "summary": "Patronage: Although you did not understand why at the time, a particular patron began facilitating (and molding) your upbringing (roll on Table 31G: Patron). [SP]",
            },
            {
                "range": "94",
                "name": "Brothers & Sisters Unknown",
                "summary": "Brothers & Sisters Unknown: Refer to “15: Unknown Siblings” on Table 32A: Special Events. Destined” on Table 32A: Special Events instead.",
            },
            {
                "range": "95",
                "name": "Destiny",
                "summary": "Destiny: Refer to “16: Destined” on Table 32A: Special Events.",
            },
            {
                "range": "96",
                "name": "Heroic Ancestor",
                "summary": "Heroic Ancestor: Refer to “17: Heroic Ancestor” on",
            },
            {
                "range": "97",
                "name": "Children’s Theater Production",
                "summary": "Children’s Theater Production: You participate in a children’s play. Refer to “20: Children’s Production” on Table 32A: Special Events.",
            },
            {
                "range": "98-100",
                "name": "Cosmic Experiences",
                "summary": "Cosmic Experiences: You have a fantastical experience. This may involve discovering a portal to another world or going on a journey in your (possibly waking) dreams. Roll 1D6 and refer to the corresponding result — (1) refer to Chapter 28: Dreamlands; (2) roll on Table 17C: Supernatural Encounters; (3) roll on Table 17B: Paranormal Encounters; (4) roll on Table 17D: Cosmic Horror; (5) roll on Table 17E: Eldritch Horrors; or (6) refer to Chapter 29: Another Dimension.",
            },
        ],
    },
    {
        "id": "religiosity",
        "code": "4A",
        "title": "Religiosity",
        "label": "Religiosity",
        "entries": [
            {
                "range": "1-2",
                "name": "No Affiliation",
                "summary": "No Affiliation: You never developed religious beliefs, or abandoned them almost immediately. Alternatively, perhaps you never considered the question of religion, or perhaps it simply did not interest you, or perhaps you prefer to describe yourself as spiritual. Do not roll on Table 4B: Fervor, but proceed directly to Adolescent Events.",
            },
            {
                "range": "3-4",
                "name": "Atheism",
                "summary": "Atheism: You disbelieve or lack belief in the existence of gods. [BI]",
            },
            {
                "range": "5-6",
                "name": "Agnosticism",
                "summary": "Agnosticism: You believe that nothing is known or can be known of the existence or nature of the gods. Alternatively, you may claim neither faith nor disbelief in gods. [BI]",
            },
            {
                "range": "7-14",
                "name": "Major World Religion",
                "summary": "Major World Religion: You are part of one of the world’s major religions (e.g., Christianity, Hinduism, Islam, Judaism, Buddhism). Roll 1D10 to learn more — (1)-(8) You follow one of the major religions of your country of birth; or (9)-(10) you follow a major religion, although it is a minority religion in your country of birth. [BI]",
            },
            {
                "range": "15-17",
                "name": "Adopted Religion",
                "summary": "Adopted Religion: You adopt the religious beliefs of your parents or guardians. If you do not have any caretakers, roll again on this table. [BI]",
            },
            {
                "range": "18-19",
                "name": "Minority Religion",
                "summary": "Minority Religion: You are a member of one of the world’s minority religions. This could be a sub- sect of one of the world’s major religions (e.g., Sufism), a religion that is practiced widely only in a particular country or region (e.g., Shintoism), or a religion whose believers are comparatively few in number or widely dispersed (e.g., Neo- pagans, Wiccans). [BI]",
            },
            {
                "range": "20",
                "name": "Fringe",
                "summary": "Fringe: Your religious beliefs are not widely shared, and may arouse suspicion or persecution. Roll 1D4 and refer to Table 32H: Fringe Beliefs to learn from whom you derive your religious (or other) convictions. [BI]",
            },
        ],
    },
    {
        "id": "fervor",
        "code": "4B",
        "title": "Fervor",
        "label": "Fervor",
        "entries": [
            {
                "range": "1-4",
                "name": "Casual",
                "summary": "Casual: You keep your beliefs private and show no outward expression of your views, or otherwise do not demonstrate serious devotion. [BI]",
            },
            {
                "range": "5-8",
                "name": "Devoted",
                "summary": "Devoted: You attend services and organize your life around your religion’s principles, or are otherwise vocal about your beliefs. [BI]",
            },
            {
                "range": "9-11",
                "name": "Fervent",
                "summary": "Fervent: You actively seek to promote and spread your faith or beliefs. This may take the form of missionary work or passionate oratory. [BI]",
            },
            {
                "range": "12",
                "name": "Zealot",
                "summary": "Zealot: You actively seek to extinguish or suppress faiths or beliefs other than your own as incorrect and dangerous. [BI] Adolescent Events As with Childhood Events, roll 1D3 to determine the number of character-defining events of adolescence, and then roll that many times on Table 4C: Adolescent Events. Finish rolling each event, including any consequences resulting from that event, before returning to Table 4C: Adolescent Events and rolling the Investigator’s next adolescent event. The events rolled can occur anytime in the Investigator’s teenage years, between ages 13 and 19, and in any order. After you’ve finished rolling each of your adolescent events, pro- ceed to Chapter 5: Adulthood.",
            },
        ],
    },
    {
        "id": "adolescent_event",
        "code": "4C",
        "title": "Adolescent Events",
        "label": "Adolescent Events",
        "entries": [
            {
                "range": "1-3",
                "name": "Hangout Hideout",
                "summary": "Hangout Hideout: There is a particular place you go to, perhaps with friends, perhaps by yourself. Refer to Chapter 14: Meaningful Locations to find out more about your adolescent hangout spot. [ML]",
            },
            {
                "range": "4-5",
                "name": "Crime",
                "summary": "Crime: You become mixed up in a criminal act. Roll on Table 24A: Types of Crime and Table 24B: Criminal Reasons. Also record an appropriate result from Table 18B(6): Criminal Occupations under Potential Occupations.",
            },
            {
                "range": "6",
                "name": "Weights",
                "summary": "Weights: You exercise your physique whenever you can, and develop a lifelong passion for weightlifting. Assign your highest remaining characteristic score to STR. Roll 1D6 or select one of the following to record under Potential Occupations — (1) Boxer/Wrestler; (2) Athlete; (3) Mountain Climber; (4) Lumberjack; (5) Miner; or (6) Firefighter. [PD]",
            },
            {
                "range": "7",
                "name": "Agile",
                "summary": "Agile: Whether you were running from something or simply running for the love of running, you spend your teenage years with the world rushing past you. Assign your highest remaining characteristic score to DEX. Roll 1D4 or select one of the following to record under Potential Occupations — (1) Athlete; (2) Acrobat; (3) Stuntman; or (4) Aviator/Aviatrix. [PD]",
            },
            {
                "range": "8",
                "name": "All Grown Up",
                "summary": "All Grown Up: As you grow older, you begin to attract coy glances from your peers. Assign your highest remaining characteristic score to APP. Roll 1D4 or select one of the following to record under Potential Occupations — (1) Actor; (2) Film Star; (3) Entertainer; or (4) Conman. [PD]",
            },
            {
                "range": "9",
                "name": "Family Move",
                "summary": "Family Move: You and your family move to a new country. Choose or roll on Table 2A: Country of Origin. The move is a disturbing change in your life. Succeed at a POW roll or take Player Handout 2: The Disturbed.",
            },
            {
                "range": "10",
                "name": "Death of a Loved One",
                "summary": "Death of a Loved One: A person important to you, possibly a parent, guardian, sibling, or friend dies. Succeed at a POW roll or take Player Handout 2: The Disturbed.",
            },
            {
                "range": "11",
                "name": "Truancy",
                "summary": "Truancy: School was never for you. You were rarely in class, and even when you were, you weren’t paying attention, preferring to daydream, instead. Assign your lowest remaining characteristic score to EDU. [T]",
            },
            {
                "range": "12-13",
                "name": "In Their Footsteps",
                "summary": "In Their Footsteps: You learn a skill relating to the occupation of one of your parents or guardians. Record one Occupational Skill from those available to your parent or guardian as one of your Non-Occupational Skills. Re-roll on this table if you do not have any parents or guardians.",
            },
            {
                "range": "14-15",
                "name": "Religious Experience",
                "summary": "Religious Experience: You have a religious experience. Roll on Table 22A: Religious Experience.",
            },
            {
                "range": "16-17",
                "name": "Armed Conflict",
                "summary": "Armed Conflict: You are recruited (forcibly or otherwise) to participate in an armed conflict (e.g., war, uprising, gang warfare). Roll a combat event on Table 21D: Combat Events to find out what role you played and what happened to you. 18B(11): Military Occupations or Table 18B(6): Criminal Occupations.",
            },
            {
                "range": "18",
                "name": "Unusual Object",
                "summary": "Unusual Object: Perhaps you find it in the garbage, a storm drain, or draped over a gravestone. In any event, roll 1D8 and take — (1) Player Handout 14: The Jade Amulet; (2) Player Handout 3: The Pendant of the King; (3)-(5) Player Handout 7: A Friend to Cats; or (6)-(8) Player Handout 12: The Good Luck Charm. [TP]",
            },
            {
                "range": "19-21",
                "name": "(Mis)Fortune",
                "summary": "(Mis)Fortune: You encounter something good (or bad). Refer to Chapter 20: (Mis)Fortune.",
            },
            {
                "range": "22-23",
                "name": "Fame",
                "summary": "Fame: You become famous for doing something or having something happen to you. Re-roll on this",
            },
            {
                "range": "24-25",
                "name": "Financial Inheritance",
                "summary": "Financial Inheritance: You inherit a large sum of money. Roll High/Low to determine whether this inheritance is from a distant relative or a mysterious stranger. Assign your highest remaining Occupational Skill to Credit Rating.",
            },
            {
                "range": "26-27",
                "name": "Bequeathment",
                "summary": "Bequeathment: You are bequeathed an object. Roll High/Low to determine whether this bequeathment is from a distant relation or a mysterious stranger. Then make a Luck roll. On a success, take Player Handout 17: Bearer of the Silver Key. On a fail, refer to Chapter 15: Treasured Possessions.",
            },
            {
                "range": "28-29",
                "name": "Upheaval in the Family",
                "summary": "Upheaval in the Family: Your family undergoes some great upheaval. Roll 1D4 to learn what has occurred — (1) financial misfortune; (2) death in the family; (3) family member convicted of a crime (roll on Table 24A: Types of Crime to find out of for what, rightly or wrongly); or (4) your entire immediate family perishes under mysterious circumstances, and you have to go stay with a distant relative or family friend (roll on Table 3B: Distinguishing Features to learn more about them, and take Player Handout 2: The Disturbed).",
            },
            {
                "range": "30-31",
                "name": "Hobby",
                "summary": "Hobby: You pick up a hobby (roll on Table 19B: Crafts, Hobbies, and Unusual Skills).",
            },
            {
                "range": "32",
                "name": "A New Age",
                "summary": "A New Age: A stranger bumps into you in the middle of the sidewalk. You never learn their name, and never see them again, but they leave you with a seemingly innocuous trinket. Roll High/ Low to determine whether to take Player Handout 3: The Pendant of the King or Player Handout 17: Bearer of the Silver Key. [TP]",
            },
            {
                "range": "33-35",
                "name": "Cultural Exchange",
                "summary": "Cultural Exchange: You participate in a cultural exchange program. Choose or roll on Table 2A: Country of Origin to learn in what country you study. Record the language of the country as Language (Other) as a Non-Occupational Skill. [ML]",
            },
            {
                "range": "36-37",
                "name": "Sports",
                "summary": "Sports: You become proficient in a sport, though whether you enjoy playing it is up to you. Refer to “62-71: Sports” on Table 19B: Craft, Hobbies, and Unusual Skills. Record “Athlete” under Potential Occupations. Additionally, you may assign one of your remaining highest characteristic values to STR, CON, DEX, or SIZ.",
            },
            {
                "range": "38-39",
                "name": "Romance",
                "summary": "Romance: You fall in love (or lust). Refer to",
            },
            {
                "range": "40",
                "name": "Linguistics",
                "summary": "Linguistics: You learn to speak a foreign language. Record a foreign language of your choice (or roll on Table 2A: Country of Origin) as Language (Other) under Non-Occupational Skills.",
            },
            {
                "range": "41-46",
                "name": "Specialized Schooling",
                "summary": "Specialized Schooling: You attend a specialized educational institution (roll on Table 32I: Specialized Schooling).",
            },
            {
                "range": "47-48",
                "name": "Advanced Study",
                "summary": "Advanced Study: You have an opportunity to join an advanced study program at a university. teristic value to EDU. Then roll on Table 5B: Education Events.",
            },
            {
                "range": "49-50",
                "name": "Bad Habits",
                "summary": "Bad Habits: You develop a vice or addiction. Roll 1D3 to find out what substance you begin to use habitually — (1) smoking (cigarettes, pipes); (2) alcohol; (3) narcotics.",
            },
            {
                "range": "51",
                "name": "Exotic Tastes",
                "summary": "Exotic Tastes: You develop an exotic taste (roll on",
            },
            {
                "range": "52-56",
                "name": "Part-Time Job",
                "summary": "Part-Time Job: Roll 1D12 or select from the following part-time jobs to record under Potential Occupations (you may also record a skill associated with the occupation as a Non-Occupational Skill) — (1) Zookeeper (Science (Zoology)); (2) Animal Trainer (Jump); (3) Clerk (Accounting); (4) Student/Intern (Library Use); (5) Waitress/Waiter (Listen); (6) Secretary (Computer Use or Library Use); (7) Laborer, Unskilled (Mechanical Repair or Throw); (8) Book or Antique Dealer (Appraise); (9) Undertaker (Science (Chemistry) or (Biology), or Drive Auto); (10) Laboratory Assistant (Science (Any)); (11) Reporter (Art/Craft (Photography) or Psychology); or (12) Private Investigator (Spot Hidden).",
            },
            {
                "range": "57-58",
                "name": "Expulsion",
                "summary": "Expulsion: You are expelled from school. Assign your lowest remaining characteristic value to EDU. Roll 1D6 or select one of the following to record under Potential Occupations — (1) Hobo; (2) Drifter; (3) Laborer, Unskilled; or (4) Explorer; (5) Computer Programmer/Technician/Hacker; or (6) Executive.",
            },
            {
                "range": "59",
                "name": "Allergies",
                "summary": "Allergies: Roll 1D3 to find out what allergy you develop: (1) Animal dander (fur); (2) Dust; or (3) Insect bites. [T]",
            },
            {
                "range": "60-63",
                "name": "People in Your Life",
                "summary": "People in Your Life: You develop a significant relationship (for good or ill). Refer to Chapter 11: Significant People. [SP]",
            },
            {
                "range": "64",
                "name": "Cursed",
                "summary": "Cursed: You come to believe you have been cursed. Lose 10 Luck points. Take Player Handout 9: The Cursed.",
            },
            {
                "range": "65",
                "name": "Blessed",
                "summary": "Blessed: You come to believe you have been blessed. Gain 10 Luck points. Take Player Handout 8: The Blessed.",
            },
            {
                "range": "66",
                "name": "Magic",
                "summary": "Magic: You discover an old book, from which you learn “magical” spells and rituals. One of them turns out to be genuine, in part (refer to “14: Incomplete” on Table 32A: Special Events. [TSA]",
            },
            {
                "range": "67-68",
                "name": "Personality",
                "summary": "Personality: Your personality develops as you grow older. Roll on Table 9A: Traits. [T]",
            },
            {
                "range": "69",
                "name": "Turn of Faith",
                "summary": "Turn of Faith: You find (or lose) your faith. Roll again on Table 4A: Religiosity and then roll again on Table 4B: Fervor. [IB]",
            },
            {
                "range": "70-72",
                "name": "Appearance",
                "summary": "Appearance: As you grow older, your appearance changes, and you develop your own style. Roll on",
            },
            {
                "range": "73",
                "name": "Mental Illness",
                "summary": "Mental Illness: You suffer a psychological disorder. Roll on Table 13B: Mental Illness. [PM]",
            },
            {
                "range": "74",
                "name": "Physical Injury",
                "summary": "Physical Injury: You suffer a physical injury. Roll on Table 12B: Physical Injuries. [IS]",
            },
            {
                "range": "75-77",
                "name": "Scholarship",
                "summary": "Scholarship: You are awarded a scholarship, possibly earned legitimately, “arranged,” or been awarded under mysterious circumstances. Assign your highest or lowest remaining characteristic value to EDU.",
            },
            {
                "range": "78-79",
                "name": "Inked",
                "summary": "Inked: You get a tattoo. This might have been your own choice, a result of peer pressure, or the product of more overt coercion. Choose or roll on what the tattoo looks like. [PD]",
            },
            {
                "range": "80-81",
                "name": "Entrusted",
                "summary": "Entrusted: You are entrusted (by someone you know or a stranger) with protecting a particular item from a dangerous cult shortly before they die. Refer to Chapter 15: Treasured Possessions to find out what the item is, as well as on Table 17I: Cults to find out who is trying to get the item back. [TP]",
            },
            {
                "range": "82-83",
                "name": "Good Samaritan",
                "summary": "Good Samaritan: You help a stranger (e.g., a warm meal and shelter; financial support). They disappear suddenly thereafter, leaving behind a forgotten.” Discuss with the Keeper who the individual might be or roll on Table 32S: Strangest People for inspiration as to who this individual might be.",
            },
            {
                "range": "84-85",
                "name": "Magical Encounter",
                "summary": "Magical Encounter: You observe the casting of a magical ritual from afar. Choose whether to keep your distance or get closer, and attempt a hard DEX or Regular Stealth roll (if you kept your distance, gain a bonus die to this roll). If you succeed and kept your distance, you remain unseen and gain 1 point of Cthulhu Mythos. If you succeed and got closer, roll on Table 16A: Mythos Tomes to learn what magical text you stole. If you fail the roll, you are noticed, and beset on by a creature that appears in the midst of the ritual (roll on Table 17F Mythos Creatures). Take Player Handout 2: The Disturbed. Succeed on a Hard Characteristic/Regular Skill roll or also take Player Handout 1: The Injured.",
            },
            {
                "range": "86",
                "name": "The Wizard",
                "summary": "The Wizard: Little did you know that the part- time position you took up was actually under the tutelage of a self-professed wizard. Record “Occultist” or “Parapsychologist” under Potential Occupations. Then roll on Table 32K: The Wizard to learn what happens next. [SP]",
            },
            {
                "range": "87",
                "name": "Don’t Inhale",
                "summary": "Don’t Inhale: You experiment with illicit narcotics. Roll on Table 32O: Psychotropics.",
            },
            {
                "range": "88",
                "name": "Beliefs",
                "summary": "Beliefs: You develop a belief or embrace an ideology. Roll on Table 10A: Ideologies & Beliefs.",
            },
            {
                "range": "89",
                "name": "Wrongly Committed",
                "summary": "Wrongly Committed: Despite being otherwise well, you are committed (by your family, authorities, or other forces) to an asylum. Roll on",
            },
            {
                "range": "90",
                "name": "A Reward for Worthy Deeds",
                "summary": "A Reward for Worthy Deeds: You come across a stranger beset by some ghastly creature. Your intervention distracts the entity and allows the individual to escape. Roll on Table 17F: Mythos Creatures to learn what you think the creature was. Afterwards, the individual finds you again, and extends you an invitation for when you come of age. Take Player Handout 13: The Invitation and record that you may refer to Chapter 27: Secret Government Agency in connection with this Player Handout. Also succeed at a Hard Characteristic/Regular Skill roll or take Player Handout 1: The Injured as the creature you distracted does you harm. [SP] [ESE]",
            },
            {
                "range": "91",
                "name": "A Chance To Be Part of Something Great",
                "summary": "A Chance To Be Part of Something Great: A chance encounter with a professor of medieval metaphysics turns into a part-time position as a research assistant. Your interest in the field and your unique insights impress the professor. The professor extends you an invitation for when you come of age to join them on an expedition. Take Player Handout 13: The Invitation and record that you may refer to Chapter 26: Expeditions in connection with this Player Handout. Also succeed at a POW roll or take Player Handout 2: The Disturbed as the things you learn in the course of your research unsettle you. [SP]",
            },
            {
                "range": "92",
                "name": "The Perils of Art",
                "summary": "The Perils of Art: If you have any artistic inclinations (or have listed as a Potential Occupation “Stage Actor,” “Film Star,” “Artist,” “Entertainer,” “Musician”, “Designer,” “Computer Programmer/Technician/Hacker,” Architect,” “Photographer,” or “Photojournalist”) refer to “5: Cursed Instrument” on Table 32A: Special Events. Otherwise, refer to “100: Cosmic Experiences” on this table.",
            },
            {
                "range": "93",
                "name": "Fortune-Teller",
                "summary": "Fortune-Teller: Whether you meet them at a fair, in a dark alley, or by the roadside, you have your fortune told. Refer to “12: Fortune Told” on Table 32A: Special Events.",
            },
            {
                "range": "94",
                "name": "Witness the Impossible",
                "summary": "Witness the Impossible: You witness someone survive the impossible. Refer to “13: Impossible Escape” on Table 32A: Special Events.",
            },
            {
                "range": "95",
                "name": "A Party",
                "summary": "A Party: You attend a party, possibly of teenagers your age, possibly of older children. Alcohol or other narcotics are certainly involved. Things take an unexpected turn. Roll on Table 32N: Party Foul.",
            },
            {
                "range": "96",
                "name": "A Night to Remember",
                "summary": "A Night to Remember: If you have a Love Interest, refer to “23: Fertility Ritual” on Table 32A: Special Events. Otherwise, refer to Chapter 23: Romance, and take Player Handout 13: The Invitation, and record that you may refer to “23: Fertility Ritual” on Table 32A: Special Events in connection with this Player Handout.",
            },
            {
                "range": "97",
                "name": "Encounter with the Eldritch Divine",
                "summary": "Encounter with the Eldritch Divine: Roll High/ Low to determine whether to refer to “21: Drowning Dreams” or “24: Spontaneous Combustion” on Table 32A: Special Events.",
            },
            {
                "range": "98",
                "name": "Peeping Tom",
                "summary": "Peeping Tom: You spy on a neighbor’s business. Roll on Table 32F: Curious Neighbors.",
            },
            {
                "range": "99",
                "name": "You’ve Got Mail",
                "summary": "You’ve Got Mail: You receive the strangest letter. Take Player Handout 15: Mysterious Letter.",
            },
            {
                "range": "100",
                "name": "Cosmic Experiences",
                "summary": "Cosmic Experiences: You have a fantastical experience. This may involve discovering a portal to another world or going on a journey in your (possibly waking) dreams. Roll 1D6 and refer to the corresponding result — (1) refer to Chapter 28: Dreamlands; (2) roll on Table 17C: Supernatural Encounters; (3) roll on Table 17B: Paranormal Encounters; (4) roll on Table 17D: Cosmic Horror; (5) roll on Table 17E: Eldritch Horrors; or (6) refer to Chapter 29: Another Dimension.",
            },
        ],
    },
    {
        "id": "schooling",
        "code": "5A",
        "title": "Schooling",
        "label": "Schooling",
        "entries": [
            {
                "range": "1-2",
                "name": "No Higher Education",
                "summary": "No Higher Education: Either by choice or circumstance, you have not pursued a higher course of study. You may assign your lowest remaining characteristic value to EDU. Roll on After resolving the event, roll 1D4 twice or select two of the following tables: (1) Table 18B(6): Criminal Occupations; (2) Table 18B(7): Artistic Occupa- tions; (3) Table 18B(9): Worker Occupations; and (4) Table 18B(12): Other Occupations. Roll once on each of the two chosen tables, and record the results under Potential Occupations.",
            },
            {
                "range": "3-4",
                "name": "Some Higher Education",
                "summary": "Some Higher Education: Although you did not complete an advanced course of study, you took at least a few university courses, which may have inspired your career. Roll on Table 5B: Educa- tion Events. After resolving the event, roll twice on Table 18A: Occupational Categories, and the accompanying occupational tables (i.e., Tables 18B(1)-(12)). Record the two occupations rolled under Potential Occupations.",
            },
            {
                "range": "5-6",
                "name": "Military Academy",
                "summary": "Military Academy: Whether by circumstance or choice, you enrolled in a military academy for officer training. Roll on Table 5B: Education Events. After resolving the event, roll twice on Table 18B(11): Military Occupations and record the results under Potential Occupations.",
            },
            {
                "range": "7-8",
                "name": "Vocational College",
                "summary": "Vocational College: You enroll in a trade school, preparing you for a career in a specific profession. Roll on Table 5F: Adult Events. After resolving the event, roll once on Table 18B(9): Worker Occupations and once on Table 18B(10): Professional Occupations, and record the results under Potential Occupations.",
            },
            {
                "range": "9-10",
                "name": "Seminary",
                "summary": "Seminary: You enroll in a theological institution of higher learning. Roll on Table 22A: Religious Experience. After resolving the event, roll twice on Table 18B(8): Religious & Esoteric Occupations and record the results under Potential Occupations.",
            },
            {
                "range": "11-14",
                "name": "University",
                "summary": "University: You attend a traditional college or university. Roll on Table 5B: Educational Events. After resolving the event, roll 1D4 twice or select two of the following tables: (1) Table 18B(1): Intellectual Occupations; (2) Table 18B(2): Investigative Occupations; (3) Table 18B(3): Occupations in Law; and (4) Table 18B(10): Professional Occupations. Roll once on each of the two chosen tables, and record the results under Potential Occupations.",
            },
            {
                "range": "15-18",
                "name": "Advanced Studies",
                "summary": "Advanced Studies: You pursue a graduate program or other form of advanced degree (e.g., law school, medical school, doctoral studies). Roll on Table 5B: Educational Events. After resolving the event, roll 1D4 twice or select two of the following tables: (1) Table 18B(1): Intellectual Occupations; (2) Table 18B(3): Occupations in Law; (3) Table 18B(4): Occupations in Medicine; and (4) Table 18B(5): Occupations in Science. Roll once on each of the two tables. Record the results under Potential Occupations.",
            },
            {
                "range": "19",
                "name": "Self-Study",
                "summary": "Self-Study: You do not follow a traditional course of study, but pursue your own interests, including potentially studying under a mentor who takes you under their wing. Roll on Table 5B: Adult Events.",
            },
        ],
    },
    {
        "id": "education_event",
        "code": "5B",
        "title": "Education Events",
        "label": "Education Events",
        "entries": [
            {
                "range": "1-10",
                "name": "Choose a Major",
                "summary": "Choose a Major: You explore a field of study. Roll on Table 18A: Occupational Categories. Then choose or roll one occupation from the corresponding",
            },
            {
                "range": "11-12",
                "name": "Asleep in the Library",
                "summary": "Asleep in the Library: You fall asleep while studying in the library. You awaken in the middle of the night, only to have an unexpected encounter. Roll on Table 32J: Encounters in the Library. After resolving the result from that table, specify what book you were reading (or refer to Table 16B: Occult Texts for inspiration) when you fell asleep. [TP]",
            },
            {
                "range": "13-14",
                "name": "Something in the Boiler Room",
                "summary": "Something in the Boiler Room: You explore an abandoned part of your school that is closed to the public. There, you discover something unexpected. Roll on Table 32T: The Boiler Room.",
            },
            {
                "range": "15-16",
                "name": "Expedition",
                "summary": "Expedition: You have the opportunity to join an expedition sponsored by your educational institution. Refer to Chapter 26: Expeditions.",
            },
            {
                "range": "17-18",
                "name": "Expulsion",
                "summary": "Expulsion: You are expelled from school. Roll 1D4 to find out why — (1) misconduct (of which you were innocent); (2) misconduct (for which you were responsible); (3) you stopped attending classes; or (4) you could not meet the financial or emotional demands of study. You may assign your lowest remaining Characteristic value to EDU.",
            },
            {
                "range": "19-20",
                "name": "Truancy",
                "summary": "Truancy: You often skip classes or entire days of school. Your reasons for doing so are your own. Make a Luck roll to avoid expulsion. You may assign your lowest remaining Characteristic value to EDU.",
            },
            {
                "range": "20",
                "name": "Secret Society",
                "summary": "Secret Society: You are educated by a secret order, cult, or other clandestine organization. Refer to After resolving an event, roll 1D10 twice or select two of the following under Potential Occupations - (1) Assassin; (2) Cult Leader; (3) Gentleman/ Lady; (4) Occultist; (5) Zealot; (6) Spy; (7) Antiquarian; (8) Professor; (9) Archaeologist; and (10) Explorer.",
            },
            {
                "range": "21-22",
                "name": "Studies in the Occult",
                "summary": "Studies in the Occult: Whether or not “Medieval Metaphysics” is an official field of study offered by your University, you act as though it were. Record Occult as one of your Non-Occupation Skills, and roll on Table 16B: Occult Texts for what text you acquire in the course of your studies. Record “Occultist” under Potential Occupations. [TP]",
            },
            {
                "range": "23-24",
                "name": "Studies in Magic",
                "summary": "Studies in Magic: You come across an old, possibly ancient book, from which you learn many “magical” spells and rituals. Refer to “14: Incomplete” on",
            },
            {
                "range": "25-27",
                "name": "Academic Accolades",
                "summary": "Academic Accolades: You excel academically. value to EDU or INT. Roll on Table 18A: Occupational Categories, and roll or select a result from the corresponding table (Table B(1)-(12)) and record it under Potential Occupations. Additionally, roll High/Low to determine whether your academic focus earns you a friend or a rival among your fellow students. [SP]",
            },
            {
                "range": "28-31",
                "name": "The Fighting Cephalopods",
                "summary": "The Fighting Cephalopods: You become professionally competitive in a sport. Refer to “62- 71: Sports” on Table 19B: Craft, Hobbies, and Unusual Skills. Record “Athlete” under Potential Occupations. Additionally, you may assign one of your remaining highest characteristic values to STR, CON, DEX, or SIZ.",
            },
            {
                "range": "32-39",
                "name": "Part-Time Job",
                "summary": "Part-Time Job: You acquire a part-time job. Roll 1D12 or select from the following occupations to record under Potential Occupations, and you may also record a skill associated with the occupation as a Non-Occupational Skill — (1) Zookeeper (Science (Zoology)); (2) Animal Trainer (Jump); (3) Clerk (Accounting); (4) Student/Intern (Library Use); (5) Waitress/Waiter (Listen); (6) Secretary (Computer Use, Library Use, or Art/Craft (Typing) or (Short Hand)); (7) Laborer, Unskilled (Mechanical Repair or Throw); (8) Book Dealer or Antique Dealer (Appraise or Library Use); (9) Undertaker (Science (Chemistry) or (Biology), Drive Auto, or Psychology); (10) Laboratory Assistant (Science (Any)); (11) Reporter (Art/Craft (Photography) or Psychology); or (12) Private Investigator (Spot Hidden).",
            },
            {
                "range": "40-41",
                "name": "A Night to Remember",
                "summary": "A Night to Remember: If you have a Love Interest, refer to “23: Fertility Ritual” on Table 32A: Special Events. Otherwise, refer to Chapter 23: Romance, and take Player Handout 13: The Invitation, and record that you may refer to “23: Fertility Ritual” on Table 32A: Special Events in connection with this Player Handout.",
            },
            {
                "range": "42-44",
                "name": "Professors’ Conspiracy",
                "summary": "Professors’ Conspiracy: Refer to “8: Professors’ Conspiracy” on Table 32A: Special Events.",
            },
            {
                "range": "45-47",
                "name": "Extracurricular Activities",
                "summary": "Extracurricular Activities: You and a group of fellow students try your hand at a bit of magic. While this could be as “harmless” as a Ouija, it could be something more serious. Roll on Table 32L: Extracurricular Activities to learn what happens.",
            },
            {
                "range": "48",
                "name": "Unwanted Gift",
                "summary": "Unwanted Gift: One of your professors implores you to take an amulet from them “lest it become too late.” If you have Player Handout 3: Pendant of the King, take a second copy of that Handout (to the professor’s horror as they had not realized you already possessed one part of the artifact). Otherwise, roll Luck. On a success, take Player Handout 3: Pendant of the King. On a fail, take Player Handout 14: The Jade Amulet.",
            },
            {
                "range": "49-50",
                "name": "Secret Society",
                "summary": "Secret Society: You are inducted into a secret student order, similar to a fraternity or sorority. Roll on Table 32M: Secret Society to learn who they are (and what if anything happens).",
            },
            {
                "range": "51-53",
                "name": "Party Foul",
                "summary": "Party Foul: An ordinary college party takes an unexpected turn. Roll on Table 32N: Party Foul to discover what happens.",
            },
            {
                "range": "54-57",
                "name": "Experimenting",
                "summary": "Experimenting: Whether it was your idea or someone else’s, you experiment with psychotropics. Roll on",
            },
            {
                "range": "58-59",
                "name": "Stress",
                "summary": "Stress: The stress of your studies causes you to develop mental health issues. Roll on Table 13B: Mental Illness.",
            },
            {
                "range": "60-61",
                "name": "Campus Kidnappings",
                "summary": "Campus Kidnappings: Refer to “6: Campus Kidnappings” on Table 32A: Special Events.",
            },
            {
                "range": "62-63",
                "name": "Campus Murderer",
                "summary": "Campus Murderer: Refer to “7: Campus Murderer” on Table 32A: Special Events.",
            },
            {
                "range": "64-65",
                "name": "Career of Crime",
                "summary": "Career of Crime: You become involved in some kind of criminal enterprise connected to your studies, whether willingly or not. Roll on Table 24A: Types of Crimes. Afterwards, you may roll 1D8 or choose one of the following to record under Potential Occupations — (1) Burglar; (2) Conman; (3) Fence; (4) Forger/Counterfeiter; (5) Computer Programmer/Technician/Hacker (Modern); (6) Gambler; (7) Driver; or (8) Sex Worker.",
            },
            {
                "range": "66-68",
                "name": "Study Abroad",
                "summary": "Study Abroad: You have the opportunity to study abroad, whether to earn your degree or for just a semester. Roll on or choose from the results on Record as Language (Other) the language of the country where you study as a Non- Occupational Skill. [ML]",
            },
            {
                "range": "69-70",
                "name": "Protest",
                "summary": "Protest: You participate in some kind of protest (e.g., political issue, labor dispute). Maybe you are on the sidelines, or right in the thick of things. Roll on Table 32R: Popular Resistance to find out what happens.",
            },
            {
                "range": "71-72",
                "name": "Hobby",
                "summary": "Hobby: Many take classes to explore a particular passion or interest. Yours turned into a lifelong hobby. Roll on Table 19B: Crafts, Hobbies, & Unusual Skills to find out what.",
            },
            {
                "range": "73-74",
                "name": "Study Buddy",
                "summary": "Study Buddy: You make a friend while at University. Roll 1D3 and roll on the corresponding table to learn more about them — (1) Table 8A Personal Description; (2) Table 9A: Traits; or (3) Table 10A: Ideologies & Beliefs. [SP]",
            },
            {
                "range": "75-76",
                "name": "Nemesis",
                "summary": "Nemesis: You develop a rivalry with a fellow student. You may be studying the same subject, chasing the same academic accolades, or interviewing for the same internships. Roll 1D3 and roll on the corresponding table to learn more about them — (1) Table 8A Personal Description; (2) Table 9A: Traits; or (3) Table 10A: Ideologies & Beliefs. [SP]",
            },
            {
                "range": "77-78",
                "name": "The “Look”",
                "summary": "The “Look”: You adopt a particular appearance during your years of study. Roll on Table 8A: Personal Description. [PD]",
            },
            {
                "range": "79-80",
                "name": "Radical Thinker",
                "summary": "Radical Thinker: Your studies lead you to adopt ideas some might consider radical. Roll on Table 10A: Ideology & Beliefs. [IB]",
            },
            {
                "range": "81-82",
                "name": "Behind Lock and Key",
                "summary": "Behind Lock and Key: There is something the school does not want students to access, but they hadn’t accounted for you. Whether through direct or indirect means, you procure something secretly hidden away. Refer to Chapter 15A: Treasured Possessions. The item continues to be sought by the school, which may have charged a professor or hired a private investigator to help retrieve it. [TP] [SP]",
            },
            {
                "range": "83-84",
                "name": "Sports Injury",
                "summary": "Sports Injury: While playing a sport, you suffer a physical injury. Refer to “62-71: Sports” on Table 19B: Craft, Hobbies, and Unusual Skills. Then roll on Table 12B: Physical Injuries. Additionally, characteristic values to STR, CON, DEX, or SIZ. Occupations, or delete the entry if it is already listed under Potential Occupations. [T]",
            },
            {
                "range": "85-89",
                "name": "Dating",
                "summary": "Dating: Refer to Chapter 23: Romance.",
            },
            {
                "range": "90",
                "name": "This is a Book About You",
                "summary": "This is a Book About You: Refer to result “4: This is a book about you” on Table 32A: Special Events.",
            },
            {
                "range": "91",
                "name": "Dorm Neighbor",
                "summary": "Dorm Neighbor: You take an interest in the activities of a fellow dormitory member. Roll on Table 32F: Curious Neighbors.",
            },
            {
                "range": "92-95",
                "name": "Mentor",
                "summary": "Mentor: A mentor takes you under their wing, and teaches you something unexpected. Roll on Table 32C: Mentors to learn more.",
            },
            {
                "range": "96",
                "name": "Recruited",
                "summary": "Recruited: As a result of your studies, you are approached by a Secret Government Agency. Refer to Chapter 27: Secret Government Agency.",
            },
            {
                "range": "97",
                "name": "The Magician",
                "summary": "The Magician: Little did you know that the part- time position you took up was actually under the tutelage of a self-professed wizard. Roll on under Potential Occupations.",
            },
            {
                "range": "98-100",
                "name": "(Unsolicited) Invitation to Study",
                "summary": "(Unsolicited) Invitation to Study: You do not recall applying to the prestigious Miskatonic University in Arkham, Massachusetts. Nevertheless, the visibly aged envelope that appears on your doorstep contains a letter of admission. Miskatonic University will honor the letter should you choose to attend. If you attend, roll 1D10 or select one of the following to record under Potential Occupations — (1) Museum Curator; (2) Librarian; (3) Professor; (4) Doctor of Medicine; (5) Forensic Surgeon; (6) Parapsychologist; (7) Alienist; (8) Antiquarian; (9) Occultist; or (10) Explorer. If you attend, roll again on this table. [ML] Professional Career Your Investigator should now have one or more Potential Occupations, reflecting what they will generally do for a living or on what skills they will primarily rely on in life. Choose one of the Potential Occupations and mark the Occupational Skills listed on pages 40-41 of the Keeper’s Rulebook, or pages 68-93 of the Investigator’s Handbook associated with that occupation. NotethatitispossiblethatyoualreadyhavesomeOccupational Skills listed, or that some of the Occupational Skills you are instructed to record are already listed as Non-Occupational Skills. Follow the directions in Chapter 1: How to Play, marking any previous or new Occupational Skills as Non-Occupational Skills instead, or vice versa (with the exception of Credit Rating, which is always an Occupational Skill). After you have finished choosing an occupation and filling in any Occupational Skills, roll once on Table 5C: Occupational Events. Then proceed to Family Life.",
            },
        ],
    },
    {
        "id": "occupational_event",
        "code": "5C",
        "title": "Occupational Events",
        "label": "Occupational Events",
        "entries": [
            {
                "range": "1-50",
                "name": "Experience an Event Particular to your Occupation",
                "summary": "Experience an Event Particular to your Occupation: Refer to Table 18B: Occupation Lists and Table 18C: Occupation-Specific Events and roll on the corresponding table (Tables 18C(1)-(10)). For example, if you are a journalist, Table 18B: Occupational Categories would refer you to",
            },
            {
                "range": "51-53",
                "name": "Career Change",
                "summary": "Career Change: You change careers. Record one additional Potential Occupation by rolling on Table 18A: Occupational Categories and the corresponding occupation list table (Tables B(1)-(12)). Then choose a new occupation from your recorded Potential Occupations, replacing any existing Occupational Skills per the rules contained in Chapter 1: How to Play.",
            },
            {
                "range": "54-56",
                "name": "Unemployed",
                "summary": "Unemployed: You become unemployed. Choose or roll 1D4 to find out why you were terminated — (1) incompetence; (2) misconduct; (3) cutbacks; or (4) employer went out of business. You may retain your present occupation, adopt one of your other recorded Potential Occupations, or roll 1D4 or select a new Occupation from the following — (1) Drifter; (2) Hobo; (3) Bounty Hunter; (4) or Thug.",
            },
            {
                "range": "57-59",
                "name": "Crime",
                "summary": "Crime: In the course of your work, you become involved in a criminal enterprise. Refer to Chapter 24: Crime.",
            },
            {
                "range": "60-61",
                "name": "Hospitalized",
                "summary": "Hospitalized: You hurt yourself at work. Take Player Handout 1: The Injured, and roll on",
            },
            {
                "range": "62",
                "name": "Physical Injury",
                "summary": "Physical Injury: You suffer a physical injury while working. Refer to Table 12B: Physical Injuries. You may choose whether, as a result of this injury, you choose a different occupation from among your Potential Occupations.",
            },
            {
                "range": "63-65",
                "name": "Workplace",
                "summary": "Workplace: A location connected with your occupation takes on special significance (you may refer to Table 14A: Meaningful Locations for inspiration).",
            },
            {
                "range": "66-68",
                "name": "A Way of Thinking",
                "summary": "A Way of Thinking: You develop a particular belief in connection with your occupation. Roll on Table 10A: Ideology & Beliefs.",
            },
            {
                "range": "69-70",
                "name": "Hard Work",
                "summary": "Hard Work: You work hard and you develop a reputation for your good work ethic. You may assign one of your remaining Characteristic values to any Characteristic. [T]",
            },
            {
                "range": "71-73",
                "name": "Work Personality",
                "summary": "Work Personality: You develop particular habits in connection with your work. Roll on Table 9A: Traits.",
            },
            {
                "range": "74-76",
                "name": "Hobby",
                "summary": "Hobby: You fill your free time with a particular hobby. Roll on Table 19B: Crafts, Hobbies, & Unusual Skills.",
            },
            {
                "range": "77-79",
                "name": "Occupational Rival",
                "summary": "Occupational Rival: You develop a rivalry with another member of your profession. Roll High/ Low to determine whether they share your occupation or are in a closely-related occupation. Also roll 1D3 and roll on the corresponding Personal Description; (2) Table 9A: Traits; or (3) Table 10A: Ideologies & Beliefs. [SP]",
            },
            {
                "range": "80-82",
                "name": "Occupational Friend",
                "summary": "Occupational Friend: You make a friend in the course of your profession. Roll High/Low to determine whether they share your occupation or are in a closely-related occupation. Also roll 1D3 and roll on the corresponding table to learn more about them — (1) Table 8A Personal Description; (2) Table 9A: Traits; or (3) Table 10A: Ideologies & Beliefs. [SP]",
            },
            {
                "range": "83-85",
                "name": "Romantic Encounter",
                "summary": "Romantic Encounter: You develop an intimate relationship with a co-worker. Refer to “25-26: Co-Worker” on Table 23A: Love Interest and roll on Table 23B: Love to learn more about your relationship. [SP]",
            },
            {
                "range": "86-90",
                "name": "Promotion",
                "summary": "Promotion: You are promoted (re-roll if your occupation is one without promotions, e.g., “Drifter,” “Explorer”). You may assign one of your Occupational Skill values to Credit Rating.",
            },
            {
                "range": "91",
                "name": "Drafted",
                "summary": "Drafted: You become involved, willingly or not, in an armed conflict. Roll on Table 18B(11): Military Occupations under Potential Occupations, and roll on Table 21C: Military Events.",
            },
            {
                "range": "92-93",
                "name": "Fame",
                "summary": "Fame: You become famous for some act in connection with your occupation.",
            },
            {
                "range": "94",
                "name": "Patron",
                "summary": "Patron: For reasons beyond your understanding, a powerful individual takes a special interest in you. Roll on Table 32S: Strangest People to learn more about them. [SP]",
            },
            {
                "range": "95",
                "name": "Patronage",
                "summary": "Patronage: Although you do not fully understand why, an organization takes an interest in you. This may involve overt support (e.g., financial assistance, clients, jobs) if you are independently employed, or less obvious assistance (e.g., doors left unlocked, witnesses stepping forward more willingly to testify). Roll on Table 31G: Patron to learn who is supporting you. [SP]",
            },
            {
                "range": "96",
                "name": "Strange Find",
                "summary": "Strange Find: While working in your occupation, something strange comes into your possession. Refer to Chapter 15: Treasured Possessions. [TP]",
            },
            {
                "range": "97",
                "name": "Electable",
                "summary": "Electable: Whether through intentional effort or not, you have received attention as a potential candidate for political office. Record “Elected Official” under Potential Occupations. If you choose to run, make a Hard Characteristic/ Regular Skill roll to determine whether you are elected. On a success, you may replace your current occupation with “Elected Official” (though you are elected regardless of whether you adopt the profession).",
            },
            {
                "range": "98",
                "name": "Vetted",
                "summary": "Vetted: You are approached by a federal agent who explains that you have been monitored for some time, and that there may be the opportunity of a lifetime waiting for you. Take Player Handout 13: The Invitation and record that you have been invited to refer to Chapter 27: Secret Government Agency.",
            },
            {
                "range": "99",
                "name": "Recruited",
                "summary": "Recruited: You are approached by a Secret Government Agency in connection with your occupation. Refer to Chapter 27: Secret Government Agency.",
            },
            {
                "range": "100",
                "name": "The Unexplained",
                "summary": "The Unexplained: You have an unexplainable encounter in connection with your occupation. Refer to Chapter 17: Encounters with Strange Entities. [ESE] In addition to any parents, guardians, or siblings, your Investigator may have started a family of their own (or several) or avoided Events. After you have finished learning about the Investigator’s",
            },
        ],
    },
    {
        "id": "family_event",
        "code": "5D",
        "title": "Family Events",
        "label": "Family Events",
        "entries": [
            {
                "range": "1-4",
                "name": "Parents Separate",
                "summary": "Parents Separate: If your parents or guardians were in a relationship, they divorce, separate, or one of them becomes deceased or missing. If you only had one parent or guardian, re-roll on this table.",
            },
            {
                "range": "5-55",
                "name": "Love Grows",
                "summary": "Love Grows: You have a memorable experience with your Love Interest. Refer to Table 23C: Relationship Events. If you do not have an existing Love Interest, you instead develop a Love Interest (refer to Chapter 23: Romance). [SP]",
            },
            {
                "range": "56-60",
                "name": "Children",
                "summary": "Children: You may have children with an existing Love Interest; as a result of a past relationship; through adoption; or less foreseen circumstances (e.g., basket left at your doorstep, serving as godparent to a deceased friend’s children). Refer to Table 5E: Children to learn more about the children. [SP]",
            },
            {
                "range": "61-65",
                "name": "They Grow Up So Fast",
                "summary": "They Grow Up So Fast: One or more of your children grow older, possibly attending university. Roll on Table 5B: Education Events to learn what happens to your child. If you do not have any children, refer instead to result “56-60: Children” on this Table.",
            },
            {
                "range": "66-67",
                "name": "Arrested",
                "summary": "Arrested: A family member is arrested and found guilty of a crime. Roll on Table 24A: Types of Crime to find out what crime. Choose or roll High/ Low to determine whether they are in fact innocent or guilty (if you know).",
            },
            {
                "range": "68-70",
                "name": "Inheritance",
                "summary": "Inheritance: You inherit something from a family member who passed. Refer to Chapter 15: Treasures Possessions to learn what they leave you. [TP]",
            },
            {
                "range": "71-72",
                "name": "Favorite Spot",
                "summary": "Favorite Spot: You and a family member or Love Interest develop a special connection to a particular place. Roll on Table 14A: Meaningful Locations. [ML]",
            },
            {
                "range": "73-75",
                "name": "Family Vacation",
                "summary": "Family Vacation: You and one or more family members or Love Interests go on vacation. Roll High/Low to determine whether you go on an international or domestic vacation. If High, roll on or select a result from Table 2A: Country of Origin. If Low, choose an appropriate vacation destination within your country of residence. In either case, roll 1D4 to learn more about the vacation: (1) you experience a pleasant vacation, and form many fond memories of the places you visit; (2) during your vacation, a member of your on this table); (3) while on vacation you discover and come into possession of an item of potentially great value (refer to Chapter 15: Treasured Possessions); and (4) something strange happens (refer to Chapter 17: Encounters with Strange Entities). [ESE] [ML]",
            },
            {
                "range": "76",
                "name": "Mental Illness in the Family",
                "summary": "Mental Illness in the Family: A family member or Love Interest develops a mental illness, possibly inherited, the result of an accident, or something they witnessed (roll on Table 13B: Mental Illness). [SP]",
            },
            {
                "range": "77",
                "name": "Injured Family Member",
                "summary": "Injured Family Member: A family member or Love Interest suffers an injury, possibly as a result of an accident or because they were attacked. Roll on Table 12B: Physical Injury to learn what injury they suffered. [SP]",
            },
            {
                "range": "78-79",
                "name": "Indebted",
                "summary": "Indebted: You learn that a family member or Love Interest is deeply indebted (e.g., financially, by a life debt, a promise). Roll 1D4 to find out to whom — (1) a criminal syndicate; (2) a former relationships; (3)",
            },
            {
                "range": "80-81",
                "name": "Blackmailed",
                "summary": "Blackmailed: You learn that a family member or Love Interest is being blackmailed (e.g., damaging information, embarrassing photographs). Roll 1D4 to find out by whom: (1) a criminal syndicate; (2) one of their former relationships; (3) a cult (roll on Table 17I: Cults); or (4) a foreign government.",
            },
            {
                "range": "82-83",
                "name": "Missing",
                "summary": "Missing: A family member or Love Interest goes missing. They remain missing at the start of your Call of Cthulhu campaign, their fate unknown.",
            },
            {
                "range": "84",
                "name": "Kidnapped",
                "summary": "Kidnapped: A family member or Love Interest is kidnapped. Roll 1D4 to find out by whom — (1) a criminal syndicate; (2) a cult (roll on Table 17I: Cults); (3) terrorists; or (4) a group of occult investigators. If you choose to attempt to rescue them, make a Hard Characteristic/Regular Skill roll. If you fail, they remain missing at the start of your Call of Cthulhu campaign, their fate unknown. If you critically fail, you watch them die at the hands of their kidnappers (take Player Handout 2: The Disturbed). If you succeed, you rescue not only them, but also retrieve something the kidnappers may wish to get back (refer to",
            },
            {
                "range": "85",
                "name": "Taken Away",
                "summary": "Taken Away: A family member or Love Interest is stolen away to distant places. To retrieve them, you will need to successfully complete an expedition (refer to Chapter 26: Expeditions). On a failed expedition, the family member remains missing at the beginning of the Call of Cthulhu campaign. You may select who is responsible for the kidnapping (if you know) or roll 1D4 to find out by whom — (1) a criminal syndicate; (2) a cult (roll on Table 17I: Cults); (3) terrorists; or (4) a group of occult investigators.",
            },
            {
                "range": "86-88",
                "name": "Family Pet",
                "summary": "Family Pet: You get a pet. Choose or refer to “81- 85: A Pet” on Table 15B: Mundane Items to find out what kind of pet. [SP]",
            },
            {
                "range": "89-90",
                "name": "Surprise Sibling",
                "summary": "Surprise Sibling: A person introduces themselves to you as a before-unknown sibling. Roll on Table 3B: Distinguishing Features to learn more about who they are. [SP]",
            },
            {
                "range": "91-93",
                "name": "Lost Relative Returns",
                "summary": "Lost Relative Returns: A long lost distant relative returns with wild stories of the strange places they visited in their travels. They brought a gift for you from their travels (refer to Chapter 15: Treasured Possessions). [SP] ]TP]",
            },
            {
                "range": "94",
                "name": "Offspring Features",
                "summary": "Offspring Features: One of your children possesses an uncommon feature (roll on Table 31D: Uncom- mon Features). If you do not have a child, refer to “56-60: Children” on this table, and, when directed to Table 5E: Children, do not roll, but refer to “1-10: One”. Then roll on Table 31D: Uncommon Fea- tures for the child.",
            },
            {
                "range": "95",
                "name": "Loss of a Child",
                "summary": "Loss of a Child: The life of one of your children is tragically lost. You retain one of their childhood toys. This could be a stuffed animal, a doll, or some other toy. Take Player Handout 12: Good Luck Charm. Also take Player Handout 2: The Disturbed. If you do not have any children, refer to “97: Strange Birth” on this table instead. [TP]",
            },
            {
                "range": "96",
                "name": "Taking an Interest",
                "summary": "Taking an Interest: One of your children develops a hobby in which you first take an interest, and then take on yourself. Roll on Table 19B: Crafts, Hobbies, & Unusual Skills. If you do not have a child, refer to “94: Offspring Features” on this table instead.",
            },
            {
                "range": "97",
                "name": "Strange Birth",
                "summary": "Strange Birth: One of your children is born under strange circumstances. Roll once on Table 2E: Birth Events to learn what event accompanied their birth. If you do not have a child, refer to “56- 60: Children” on this table, and, when directed to One”. Then roll on Table 2E: Birth Events for the child.",
            },
            {
                "range": "98",
                "name": "The Family & The Strange",
                "summary": "The Family & The Strange: You and your family come into contact with The Strange. Refer to",
            },
            {
                "range": "99",
                "name": "Children’s Play",
                "summary": "Children’s Play: If you have one or more children, refer to “20: Children’s Production” on Table 32A: Special Events. Otherwise, refer to “56- 60: Children” on this table and, when directed to Table 5E: Children, do not roll, but refer to “20: Something’s off”.",
            },
            {
                "range": "100",
                "name": "Parents Died Young",
                "summary": "Parents Died Young: Your parents died while you were still young.",
            },
        ],
    },
    {
        "id": "children",
        "code": "5E",
        "title": "Children",
        "label": "Children",
        "entries": [
            {
                "range": "1-10",
                "name": "One",
                "summary": "One: A single child.",
            },
            {
                "range": "11-15",
                "name": "Siblings",
                "summary": "Siblings: Two children.",
            },
            {
                "range": "16",
                "name": "Multiple Children",
                "summary": "Multiple Children: Roll 1D3+1 to find out how many. Some or all may be siblings.",
            },
            {
                "range": "17",
                "name": "Twins",
                "summary": "Twins: Roll High/Low to determine whether they are identical or fraternal twins.",
            },
            {
                "range": "18",
                "name": "Triplets",
                "summary": "Triplets: Roll High/Low to determine whether they are identical or fraternal twins.",
            },
            {
                "range": "19",
                "name": "Unusual Birth",
                "summary": "Unusual Birth: You have a single child under unusual circumstances. Roll once on Table 2E: Birth Events to find out what strange occurrence accompanied the child’s birth.",
            },
            {
                "range": "20",
                "name": "Something’s Off",
                "summary": "Something’s Off: You have a single child, but something about them is strange. Roll 1D4 — (1) child appears to have memories from one or multiple former lives; (2) child is believed to be harbinger, incarnation, or avatar of an eldritch being; (3) child is plagued by ghosts; or (4) child appears to be only partly human. Take Player Handout 2: The Disturbed.",
            },
        ],
    },
    {
        "id": "adulthood_event",
        "code": "5F",
        "title": "Events of Adulthood",
        "label": "Events of Adulthood",
        "entries": [
            {
                "range": "1-10",
                "name": "Late Education",
                "summary": "Late Education: You return to continue your education, whether as a full-time student, or by auditing the occasional night course. Roll on",
            },
            {
                "range": "11-15",
                "name": "Career Focused",
                "summary": "Career Focused: You spend time focusing on your occupation. Roll an event on Table 5C: Occupational Events. You may choose to re-roll on this table if your Occupation is “Drifter,” “Gentleman/Lady,” or “Hobo.”",
            },
            {
                "range": "16-20",
                "name": "Occupation-Specific Event",
                "summary": "Occupation-Specific Event: You experience an event connected with your occupation. Refer to Occupation-Specific Events and roll an occupation- specific event on the appropriate table (Tables 18C(1)-(10)).",
            },
            {
                "range": "21-30",
                "name": "Family First",
                "summary": "Family First: You focus on your family and relationships. Roll an event on Table 5D: Family Events.",
            },
            {
                "range": "31",
                "name": "Crime",
                "summary": "Crime: You become complicit in a crime. Refer to",
            },
            {
                "range": "32",
                "name": "Death of a Loved One",
                "summary": "Death of a Loved One: Someone important to you, such as a guardian, sibling, friend, or Love Interest, dies. Roll on Table 9A: Traits to see how your personality evolves as a result. [T]",
            },
            {
                "range": "33",
                "name": "Terrible Nightmares",
                "summary": "Terrible Nightmares: You experience terrible nightmares. Roll High/Low to determine whether they have a basis in reality or are entirely imaginary. If they are imaginary, take Player Handout 2: The Disturbed. Otherwise, roll on Table 17F: Mythos Creatures to determine what you saw that inspired your nightmares. [ESE]",
            },
            {
                "range": "34",
                "name": "Attic Find",
                "summary": "Attic Find: While searching your attic or other out- of-the-way place, you come across an old map. Refer to “2: Old Map” on Table 32A:",
            },
            {
                "range": "35",
                "name": "Armed Conflict",
                "summary": "Armed Conflict: You are recruited into some kind of armed conflict, whether it is a war between nations, street gangs, or armed political factions. During this conflict you participate in a violent confrontation. Roll on Table 21D: Combat Events to learn what happens.",
            },
            {
                "range": "36",
                "name": "You’ve Got Mail",
                "summary": "You’ve Got Mail: You receive a letter, blackened by soot (take Player Handout 15: Mysterious Letter).",
            },
            {
                "range": "37",
                "name": "Unusual Object",
                "summary": "Unusual Object: You discover an item that becomes dear to you. Refer to Chapter 15: Treasured Possessions. [TP]",
            },
            {
                "range": "38",
                "name": "(Mis)Fortune",
                "summary": "(Mis)Fortune: You encounter good (or bad) fortune. Refer to Chapter 20: (Mis)Fortune.",
            },
            {
                "range": "39",
                "name": "Fame",
                "summary": "Fame: You become well-known for doing something or having something happen to you (possibly another character-defining event). Whether that fame portrays you in a positive light is up to you. Re-roll on this table to learn for what you become famous.",
            },
            {
                "range": "40",
                "name": "Religious Experience",
                "summary": "Religious Experience: You have a religious experience (roll on Table 22A: Religious Experience).",
            },
            {
                "range": "41",
                "name": "Financial Inheritance",
                "summary": "Financial Inheritance: You inherit a large sum of money. Roll High/Low to determine whether this inheritance is from a distant relation or a mysterious stranger. You may re-assign any Occupational Skill value to Credit Rating. [SP]",
            },
            {
                "range": "42",
                "name": "Bequeathment",
                "summary": "Bequeathment: You are bequeathed an object of power. Roll High/Low to determine whether this bequeathment is from a distant relation or a mysterious stranger. Then, roll on Table 16D: Artifacts. [TP]",
            },
            {
                "range": "43",
                "name": "Mysterious Journal",
                "summary": "Mysterious Journal: A journal comes into your possession containing never-before conceived realities. Refer to “1: Forbidden Knowledge” on",
            },
            {
                "range": "44",
                "name": "Friendship",
                "summary": "Friendship: You make a friend. Roll on Table 11A: Identity and then refer to result “30-31: Friends” on Table 11B: Relationship. [SP]",
            },
            {
                "range": "45",
                "name": "Rivalry",
                "summary": "Rivalry: You make a rival. Roll on Table 11A: Identity and then refer to result “15-17: Friendly Rivalry” on Table 11B: Relationship.",
            },
            {
                "range": "46",
                "name": "Divinely Touched",
                "summary": "Divinely Touched: You come to believe that you have been blessed, or cursed. Roll High/Low to determine whether to take Player Handout 8: The Blessed or Player Handout 9: The Cursed.",
            },
            {
                "range": "47-49",
                "name": "Hobby",
                "summary": "Hobby: You pick up a hobby. Roll on Table 19B: Hobbies, Crafts, & Unusual Skills.",
            },
            {
                "range": "50",
                "name": "How Did You Get Here?",
                "summary": "How Did You Get Here?: You aren’t sure how you ended up in the building’s boiler room, but when you enter, you find something most unexpected (roll on Table 32T: The Boiler Room).",
            },
            {
                "range": "51-52",
                "name": "Romance",
                "summary": "Romance: You have a romantic encounter. Refer to",
            },
            {
                "range": "53",
                "name": "Mental Health",
                "summary": "Mental Health: You develop a mental health condition. Roll on Table 13B: Mental Illness. [PM]",
            },
            {
                "range": "54",
                "name": "Regression",
                "summary": "Regression: Whether because you remember a previously suppressed memory, or relive part of your childhood, you have an event typically associated with childhood (roll on Table 3D: Childhood Events).",
            },
            {
                "range": "55",
                "name": "Personality",
                "summary": "Personality: Your personality develops with age (roll on Table 9A: Traits). [T]",
            },
            {
                "range": "56",
                "name": "Beliefs",
                "summary": "Beliefs: Your beliefs change (or perhaps solidify). Roll on Table 10A: Ideologies & Beliefs.",
            },
            {
                "range": "57",
                "name": "Appearance",
                "summary": "Appearance: Your appearance changes (or maybe solidifies). Roll on Table 8A: Personal Description. [PD]",
            },
            {
                "range": "58-59",
                "name": "Meaningful Location",
                "summary": "Meaningful Location: A location in your life becomes important. Refer to Chapter 14: Meaningful Locations. [ML]",
            },
            {
                "range": "60",
                "name": "Blasted Tome",
                "summary": "Blasted Tome: You come into possession of a book — possibly ancient, possibly cursed — containing forbidden knowledge. Unfortunately, it may be damaged. Make a Luck roll. On a success, refer to “14: Incomplete” on Table 32A: Special Events. On a fail, refer to “3: The Manuscript” on Table 32A: Special Events. [TP]",
            },
            {
                "range": "61",
                "name": "Physical Injury",
                "summary": "Physical Injury: You suffer a physical injury. Roll on Table 12B: Physical Injuries. [IS]",
            },
            {
                "range": "62-63",
                "name": "Tattoo",
                "summary": "Tattoo: Whether by choice, peer pressure, or more overt coercion, you get a tattoo. Roll on Table 31B: Signs and Table 31A: Colors to learn what the tattoo looks like. [PD]",
            },
            {
                "range": "64",
                "name": "Exotic Tastes",
                "summary": "Exotic Tastes: You develop an exotic taste. Roll on",
            },
            {
                "range": "65",
                "name": "Good Samaritan",
                "summary": "Good Samaritan: You help a stranger (e.g., a warm meal and shelter; financial support; medical care; rescue from a life-threatening situation), who disappears suddenly thereafter, leaving behind a note reading only “Your kindness will not be forgotten.” Consult with your Keeper as to the individual’s identity, or refer to “1: Benefactor” on Table 32S: Strangest People. [SP]",
            },
            {
                "range": "66",
                "name": "Career Change",
                "summary": "Career Change: You change careers. Record one additional Potential Occupation by rolling on corresponding occupation list table (Tables B(1)- (12)). Then choose a new occupation from your recorded Potential Occupations, replacing any existing Occupational Skills per the rules contained in Chapter 1: How to Play.",
            },
            {
                "range": "67",
                "name": "Drafted",
                "summary": "Drafted: You join (willingly, or otherwise) the military. Refer to Chapter 21: Military.",
            },
            {
                "range": "68",
                "name": "Foreign Travel",
                "summary": "Foreign Travel: You travel abroad. Select a result from or roll on Table 2A: Country of Origin to find out where. Roll 1D3 to find out what happens — (1) you make a friend (roll on Table 11A: Identity); (2) you bring back a “souvenir” (refer to Chapter 15: Treasured Possessions); or (3) you encounter something bizarre (refer to Chapter 17: Encounters with Strange Entities). [SP] [TP] [ESE]",
            },
            {
                "range": "69",
                "name": "The Magician",
                "summary": "The Magician: You encounter an individual who calls themselves a Magician. Roll on Table 32K: The Wizard to learn what happens. [SP]",
            },
            {
                "range": "70",
                "name": "Domestic Travel",
                "summary": "Domestic Travel: You travel extensively within your country of residence. Roll 1D3 to find out what happens — (1) you make a friend (roll on Table 11A: Identity); (2) you discover somewhere special (refer to Chapter 14: Meaningful Locations); or (3) you encounter something bizarre (refer to [SP] [ML] [ESE]",
            },
            {
                "range": "71",
                "name": "Popular Resistance",
                "summary": "Popular Resistance: You participate in a protest (e.g., political issue, labor dispute). Roll on Table 32R: Popular Resistance to learn what happens.",
            },
            {
                "range": "72",
                "name": "Caught in the Middle",
                "summary": "Caught in the Middle: You are caught in the middle of a violent confrontation (e.g., (between rival cults, gangs). Roll 1D4 to learn what happens — (1) you are injured (roll on Table 12B: Physical Injuries); (2) you rescue one of the participants who becomes a loyal friend (roll 1D3 and roll on the corresponding Personal Description; (2) Table 9A: Traits; or (3) Table 10A: Ideologies & Beliefs); (3) your experiences lead you to join one of the parties involved; or (4) one of the groups kidnaps you mistakenly believing you to belong to the other side (refer to Chapter 25: Confined). [SP] [IS]",
            },
            {
                "range": "73-74",
                "name": "Inherited Property",
                "summary": "Inherited Property: Roll High/Low to determine whether you inherit property in your country of residence or in another country, in which case select a result from or roll on Table 2A: Country of Origin. Then refer to “53-60: The Deed to a Piece of Property” on Table 15B: Mundane Items. [ML]",
            },
            {
                "range": "75",
                "name": "Mentor",
                "summary": "Mentor: Someone takes you under their wing. Roll 1D3 to find out who — (1) a university professor; (2) a senior work colleague who shares your occupation; or (3) a mysterious stranger who appears periodically with advice that sounds nonsensical, at least at first. Additionally, roll on Table 32C: Mentors to learn how else they help you. [SP]",
            },
            {
                "range": "76",
                "name": "Trained",
                "summary": "Trained: You focus on yourself. You may assign any Characteristic value to a Characteristic.",
            },
            {
                "range": "77",
                "name": "Skilled",
                "summary": "Skilled: You develop a particular talent. Choose or roll on Table 19A: Occupational & Non- Occupational Skills to determine a skill to record as a Non-Occupational skill.",
            },
            {
                "range": "78",
                "name": "Occult Studies",
                "summary": "Occult Studies: You come into possession of an occult text. Record “Occult” under Non-Occupational Skills and roll on Table 16B: Occult Texts.",
            },
            {
                "range": "79",
                "name": "Freaky Friday",
                "summary": "Freaky Friday: Whether because you remember a previously suppressed memory, or relive part of your teenage years, you have an event typically associated with adolescence (roll on Table 4C: Adolescent Events).",
            },
            {
                "range": "80",
                "name": "Falsely Imprisoned",
                "summary": "Falsely Imprisoned: You are falsely (or not) accused, prosecuted, and imprisoned for a crime. Roll on Table 24A: Types of Crime to learn why you have been imprisoned, and then refer to",
            },
            {
                "range": "81",
                "name": "Palm Reading",
                "summary": "Palm Reading: You may not remember where you had your fortune told, but you recall very well the fortune you received. Refer to “12: Fortune Told” on Table 32A: Special Events.",
            },
            {
                "range": "82",
                "name": "Near-Death Experience",
                "summary": "Near-Death Experience: You have a near-death experience. It causes you to re-evaluate some of your life decisions. Roll High/Low to determine whether to roll on Table 10A: Ideologies & Beliefs or Table 9A: Traits. [IB] [T]",
            },
            {
                "range": "83",
                "name": "Unemployed",
                "summary": "Unemployed: You become unemployed. Choose or roll 1D4 to find out why you were terminated — (1) incompetence; (2) misconduct; (3) cutbacks; or (4) employer went out of business. You may retain your present occupation, adopt one of your other recorded Potential Occupations, or roll 1D4 or select a new Occupation from the following — (1) Drifter; (2) Hobo; (3) Bounty Hunter; (4) or Thug.",
            },
            {
                "range": "84",
                "name": "Bad Habits",
                "summary": "Bad Habits: You develop a vice or addiction. Roll 1D3 to find out what substance you begin to use habitually — (1) smoking (cigarettes, pipes); (2) alcohol; or (3) narcotics. [T]",
            },
            {
                "range": "85",
                "name": "Expedition",
                "summary": "Expedition: You have the opportunity to join an expedition. You may be just the person for the job, or a last minute hire (i.e., replacement). Refer to",
            },
            {
                "range": "86",
                "name": "Animal Companion",
                "summary": "Animal Companion: You get a pet. Choose or refer to “81-85: A Pet” on Table 15B: Mundane Items to find out what kind of pet. [SP]",
            },
            {
                "range": "87",
                "name": "Sealed",
                "summary": "Sealed: You come into possession of a sealed box. Refer to “41-45: A Sealed Box” on Table 15: Mundane Items.",
            },
            {
                "range": "88",
                "name": "Entrusted",
                "summary": "Entrusted: Someone important comes to you on the verge of death. Shortly before they expire they entrust you with protecting a particular item from a dangerous cult. Roll on Table 16D: Artifact to find out what the item is, as well as on Table 17I: Cults to find out who is trying to get the item back. [TP]",
            },
            {
                "range": "89",
                "name": "Child",
                "summary": "Child: You unexpectedly come to have one or more children. Roll on Table 5E: Children. [SP]",
            },
            {
                "range": "90",
                "name": "Graveyard Shift",
                "summary": "Graveyard Shift: You tarry too long during a stroll through a local cemetery. As you try to find your way out, you encounter something bizarre. Refer to “6: The Tomb-Eater” on Table 17E: Eldritch Horrors.",
            },
            {
                "range": "91",
                "name": "A Great (?) Find",
                "summary": "A Great (?) Find: Make a Luck roll. On a fail, you are given a most curious heirloom (take Player Handout 3: Pendant of the King). On a fail, you come into possession (or are dubiously gifted) an artifact known as the Jade Amulet (take Player Handout 14: The Jade Amulet). [TP]",
            },
            {
                "range": "92",
                "name": "Theater Lover",
                "summary": "Theater Lover: You go out for an evening performance at the local theater. Refer to “18: A Night at the Theater” on Table 32A: Special Events. [ESE]",
            },
            {
                "range": "93",
                "name": "Recruited",
                "summary": "Recruited: You are approached by a Secret Government Agency. Refer to Chapter 27: Secret Government Agency.",
            },
            {
                "range": "94",
                "name": "Encounter with the Eldritch Divine",
                "summary": "Encounter with the Eldritch Divine: Roll High/ Low to determine whether to refer to “21: Drowning Dreams” or “24: Spontaneous Combustion” on Table 32A: Special Events.",
            },
            {
                "range": "95",
                "name": "(Non-)Occupational Event",
                "summary": "(Non-)Occupational Event: You have an occupation- specific event from outside your current occupation. Roll on Table 18A: Occupational Categories (re-rolling any result that includes your current occupation). Then roll on the corresponding occupation-specific events table (Table 18C(1)-(10)).",
            },
            {
                "range": "96",
                "name": "Not Afraid of No Ghosts",
                "summary": "Not Afraid of No Ghosts: You have an encounter with the supernatural. Refer to “4: Apparition” on",
            },
            {
                "range": "97",
                "name": "Don’t Say It’s Aliens",
                "summary": "Don’t Say It’s Aliens: You have an encounter with the paranormal. Refer to “3: Aliens” on Table 17B Paranormal Encounters.",
            },
            {
                "range": "98",
                "name": "Doctor…",
                "summary": "Doctor…: You encounter an individual who claims to be from another time. Refer to “2: Time Traveler” on Table 17E: Eldritch Horrors.",
            },
            {
                "range": "99-100",
                "name": "Grown-up Nightmares",
                "summary": "Grown-up Nightmares: You experience an encounter with strange entities (refer to Chapter 17: Encounters with Strange Entities). [ESE]",
            },
        ],
    },
    {
        "id": "personal_description",
        "code": "8A",
        "title": "Personal Description",
        "label": "Personal Description",
        "entries": [
            {
                "range": "1",
                "name": "Foppish Clothing",
                "summary": "Foppish Clothing: Your wardrobe is characterized by ostentatious and somewhat ridiculous attire. [PD]",
            },
            {
                "range": "2",
                "name": "Out-of-Date",
                "summary": "Out-of-Date: You wear clothing that clearly belongs to an earlier era. [PD]",
            },
            {
                "range": "3-4",
                "name": "Dress",
                "summary": "Dress: Roll 1D6 to learn whether you dress — (1) simply; (2) well; (3) poorly; (4) severely; (5) glamorously; or (6) elegantly. [PD]",
            },
            {
                "range": "5",
                "name": "Gendered",
                "summary": "Gendered: Roll High/Low to determine whether your attire might be described as effeminate, or overly masculine (e.g., “macho”). [PD]",
            },
            {
                "range": "6-7",
                "name": "Unusual Speech",
                "summary": "Unusual Speech: Roll 1D8 to learn your particular speech mannerism — (1) Lisping voice; (2) Loud voice; (3) Hissing voice; (4) Heavy accent; (5) High- pitched; (6) Deep, low, gravelly voice; (7) Raspy, wheezy voice; or (8) soft, whispery voice. [PD]",
            },
            {
                "range": "8-9",
                "name": "Size",
                "summary": "Size: Roll High/Low to determine whether you might be described as plump, massive, or stocky, or alternatively slim, petite, or mousy. You may assign a Characteristic value to SIZ. [PD]",
            },
            {
                "range": "11",
                "name": "Height",
                "summary": "Height: Roll High/Low to determine whether you are unusually tall (over 6’ 2’)’, or short (under 4’ 6’’).",
            },
            {
                "range": "12",
                "name": "Inconspicuous",
                "summary": "Inconspicuous: You easily disappear into a crowd. skill. [PD]",
            },
            {
                "range": "13-14",
                "name": "Notable Hair",
                "summary": "Notable Hair: You have notable hair; roll 1D4 to learn why — (1) you are entirely hairless; (2) you sport an unusual hair style (e.g., radical dye job, mohawk); (3) you have very close-cropped hair (e.g., military cut); or (4) you have very long hair (i.e., over two feet). [PD]",
            },
            {
                "range": "15",
                "name": "Build",
                "summary": "Build: Roll High/Low to determine whether you are particularly muscular or frail-looking. You may assign a Characteristic value to SIZ. [PD]",
            },
            {
                "range": "16",
                "name": "Skin",
                "summary": "Skin: Roll High/Low to determine whether you have remarkably smooth or wrinkled skin. [PD]",
            },
            {
                "range": "17-18",
                "name": "Face",
                "summary": "Face: You have a notable face; roll 1D4 to learn why — (1) hairy or scruff; (2) bookish (e.g., bifocals); (3) baby-faced; or (4) wrinkled. [PD]",
            },
            {
                "range": "19",
                "name": "Shade",
                "summary": "Shade: You are noted for the shade of your skin; roll High/Low to determine whether for your ethnicity you are very dark or very pale. [PD]",
            },
            {
                "range": "20",
                "name": "Gait",
                "summary": "Gait: Roll High/Low to determine whether you are marked by a straight-backed posture or naturally stoop. [PD]",
            },
        ],
    },
    {
        "id": "personality_trait",
        "code": "9A",
        "title": "Traits",
        "label": "Traits",
        "entries": [
            {
                "range": "1",
                "name": "Mature",
                "summary": "Mature [T]",
            },
            {
                "range": "2",
                "name": "Immature",
                "summary": "Immature [T]",
            },
            {
                "range": "3",
                "name": "Even-Tempered",
                "summary": "Even-Tempered [T]",
            },
            {
                "range": "4",
                "name": "Rash",
                "summary": "Rash [T]",
            },
            {
                "range": "5",
                "name": "Assertive",
                "summary": "Assertive [T]",
            },
            {
                "range": "6",
                "name": "Follower",
                "summary": "Follower [T]",
            },
            {
                "range": "7",
                "name": "Grim Demeanor",
                "summary": "Grim Demeanor [T]",
            },
            {
                "range": "8",
                "name": "Light-Hearted",
                "summary": "Light-Hearted [T]",
            },
            {
                "range": "9",
                "name": "Frivolous",
                "summary": "Frivolous [T]",
            },
            {
                "range": "10",
                "name": "Serious",
                "summary": "Serious [T]",
            },
            {
                "range": "11",
                "name": "Aloof",
                "summary": "Aloof [T]",
            },
            {
                "range": "12",
                "name": "Aggressive",
                "summary": "Aggressive [T]",
            },
            {
                "range": "13",
                "name": "Defensive",
                "summary": "Defensive [T]",
            },
            {
                "range": "14",
                "name": "Anxious",
                "summary": "Anxious [T]",
            },
            {
                "range": "15",
                "name": "Confident",
                "summary": "Confident [T]",
            },
            {
                "range": "16",
                "name": "Generous",
                "summary": "Generous [T]",
            },
            {
                "range": "17",
                "name": "Selfish",
                "summary": "Selfish [T]",
            },
            {
                "range": "18",
                "name": "Kind",
                "summary": "Kind [T]",
            },
            {
                "range": "19",
                "name": "Considerate",
                "summary": "Considerate [T]",
            },
            {
                "range": "20",
                "name": "Cruel",
                "summary": "Cruel [T]",
            },
            {
                "range": "21",
                "name": "Thoughtless",
                "summary": "Thoughtless [T]",
            },
            {
                "range": "22",
                "name": "Careful",
                "summary": "Careful [T]",
            },
            {
                "range": "23",
                "name": "Careless",
                "summary": "Careless [T]",
            },
            {
                "range": "24",
                "name": "Trusting",
                "summary": "Trusting [T]",
            },
            {
                "range": "25",
                "name": "Suspicious",
                "summary": "Suspicious [T]",
            },
            {
                "range": "26",
                "name": "Honest",
                "summary": "Honest [T]",
            },
            {
                "range": "27",
                "name": "Dishonest",
                "summary": "Dishonest [T]",
            },
            {
                "range": "28",
                "name": "Self-Confident",
                "summary": "Self-Confident [T]",
            },
            {
                "range": "29",
                "name": "Self-Doubting",
                "summary": "Self-Doubting [T]",
            },
            {
                "range": "30",
                "name": "Calm",
                "summary": "Calm [T]",
            },
            {
                "range": "31",
                "name": "Angry",
                "summary": "Angry [T]",
            },
            {
                "range": "32",
                "name": "Patient",
                "summary": "Patient [T]",
            },
            {
                "range": "33",
                "name": "Impatient",
                "summary": "Impatient [T]",
            },
            {
                "range": "34",
                "name": "Humble",
                "summary": "Humble [T]",
            },
            {
                "range": "35",
                "name": "Egotistic",
                "summary": "Egotistic [T]",
            },
            {
                "range": "36",
                "name": "Cheerful",
                "summary": "Cheerful [T]",
            },
            {
                "range": "37",
                "name": "Morose",
                "summary": "Morose [T]",
            },
            {
                "range": "38",
                "name": "Diplomatic",
                "summary": "Diplomatic [T]",
            },
            {
                "range": "39",
                "name": "Tactless",
                "summary": "Tactless [T]",
            },
            {
                "range": "40",
                "name": "Glutton",
                "summary": "Glutton [T]",
            },
            {
                "range": "41",
                "name": "Picky",
                "summary": "Picky [T]",
            },
            {
                "range": "42",
                "name": "Jealous",
                "summary": "Jealous [T]",
            },
            {
                "range": "43",
                "name": "Sullen",
                "summary": "Sullen [T]",
            },
            {
                "range": "44",
                "name": "Good with Animals",
                "summary": "Good with Animals [T]",
            },
            {
                "range": "45",
                "name": "Enthusiastic",
                "summary": "Enthusiastic [T]",
            },
            {
                "range": "46",
                "name": "Dreamer",
                "summary": "Dreamer [T]",
            },
            {
                "range": "47",
                "name": "Down-To-Earth",
                "summary": "Down-To-Earth [T]",
            },
            {
                "range": "48",
                "name": "Hedonist",
                "summary": "Hedonist [T]",
            },
            {
                "range": "49",
                "name": "Ascetic",
                "summary": "Ascetic [T]",
            },
            {
                "range": "50",
                "name": "Gambler",
                "summary": "Gambler [T]",
            },
            {
                "range": "51",
                "name": "Loyal",
                "summary": "Loyal [T]",
            },
            {
                "range": "52",
                "name": "Cowardly",
                "summary": "Cowardly [T]",
            },
            {
                "range": "53",
                "name": "Courageous",
                "summary": "Courageous [T]",
            },
            {
                "range": "54",
                "name": "Foolhardy",
                "summary": "Foolhardy [T]",
            },
            {
                "range": "55",
                "name": "Ambitious",
                "summary": "Ambitious [T]",
            },
            {
                "range": "56",
                "name": "Reserved",
                "summary": "Reserved [T]",
            },
            {
                "range": "57",
                "name": "Curious",
                "summary": "Curious [T]",
            },
            {
                "range": "58",
                "name": "Creative",
                "summary": "Creative [T]",
            },
            {
                "range": "59",
                "name": "Studious",
                "summary": "Studious [T]",
            },
            {
                "range": "60",
                "name": "Dull",
                "summary": "Dull [T]",
            },
            {
                "range": "61",
                "name": "Precise",
                "summary": "Precise [T]",
            },
            {
                "range": "62",
                "name": "Loquacious",
                "summary": "Loquacious [T]",
            },
            {
                "range": "63",
                "name": "Silent Or Quiet",
                "summary": "Silent Or Quiet [T]",
            },
            {
                "range": "64",
                "name": "Skeptical",
                "summary": "Skeptical [T]",
            },
            {
                "range": "65",
                "name": "Extroverted",
                "summary": "Extroverted [T]",
            },
            {
                "range": "66",
                "name": "Introverted",
                "summary": "Introverted [T]",
            },
            {
                "range": "67",
                "name": "Aesthetic",
                "summary": "Aesthetic [T]",
            },
            {
                "range": "68",
                "name": "Humorous",
                "summary": "Humorous [T]",
            },
            {
                "range": "69",
                "name": "Humorless",
                "summary": "Humorless [T]",
            },
            {
                "range": "70",
                "name": "Logical/Analytical",
                "summary": "Logical/Analytical [T]",
            },
            {
                "range": "71",
                "name": "Emotion-Driven",
                "summary": "Emotion-Driven [T]",
            },
            {
                "range": "72",
                "name": "Flirtatious",
                "summary": "Flirtatious [T]",
            },
            {
                "range": "73",
                "name": "Shy",
                "summary": "Shy [T]",
            },
            {
                "range": "74",
                "name": "Squeamish",
                "summary": "Squeamish [T]",
            },
            {
                "range": "75",
                "name": "Pet Lover",
                "summary": "Pet Lover [T]",
            },
            {
                "range": "76",
                "name": "Optimist",
                "summary": "Optimist [T]",
            },
            {
                "range": "77",
                "name": "Pessimist",
                "summary": "Pessimist [T]",
            },
            {
                "range": "78",
                "name": "Organized",
                "summary": "Organized [T]",
            },
            {
                "range": "79",
                "name": "Slovenly",
                "summary": "Slovenly [T]",
            },
            {
                "range": "80",
                "name": "Well-Mannered",
                "summary": "Well-Mannered [T]",
            },
            {
                "range": "81",
                "name": "Rude",
                "summary": "Rude [T]",
            },
            {
                "range": "82",
                "name": "Hardened",
                "summary": "Hardened [T]",
            },
            {
                "range": "83",
                "name": "Disciplinarian",
                "summary": "Disciplinarian [T]",
            },
            {
                "range": "84",
                "name": "Seducer",
                "summary": "Seducer [T]",
            },
            {
                "range": "85",
                "name": "Strict",
                "summary": "Strict [T]",
            },
            {
                "range": "86",
                "name": "Relaxed",
                "summary": "Relaxed [T]",
            },
            {
                "range": "87",
                "name": "Devoted",
                "summary": "Devoted [T]",
            },
            {
                "range": "88",
                "name": "Unfaithful",
                "summary": "Unfaithful [T]",
            },
            {
                "range": "89",
                "name": "Cooperative",
                "summary": "Cooperative [T]",
            },
            {
                "range": "90",
                "name": "Independent",
                "summary": "Independent [T]",
            },
            {
                "range": "91",
                "name": "Tolerant",
                "summary": "Tolerant [T]",
            },
            {
                "range": "92",
                "name": "Narrow-Minded",
                "summary": "Narrow-Minded [T]",
            },
            {
                "range": "93",
                "name": "Forgiving",
                "summary": "Forgiving [T]",
            },
            {
                "range": "94",
                "name": "Vengeful",
                "summary": "Vengeful [T]",
            },
            {
                "range": "95",
                "name": "Teetotaler",
                "summary": "Teetotaler [T]",
            },
            {
                "range": "96",
                "name": "Drunkard",
                "summary": "Drunkard [T]",
            },
            {
                "range": "97",
                "name": "Sadist",
                "summary": "Sadist [T]",
            },
            {
                "range": "98",
                "name": "Masochist",
                "summary": "Masochist [T]",
            },
            {
                "range": "99",
                "name": "Fetishist",
                "summary": "Fetishist [T]",
            },
            {
                "range": "100",
                "name": "Morbid Humor",
                "summary": "Morbid Humor [T]",
            },
        ],
    },
    {
        "id": "ideology_belief",
        "code": "10A",
        "title": "Ideologies & Beliefs",
        "label": "Ideologies & Beliefs",
        "entries": [
            {
                "range": "2",
                "name": "Religious",
                "summary": "Religious: Your religious beliefs (or lack thereof) evolve. Roll High/Low to determine whether you experience a change in religious belief (roll on Table 4A: Religiosity) or a change in the strength of your convictions (roll on Table 4B: Fervor). [IB]",
            },
            {
                "range": "3",
                "name": "Political",
                "summary": "Political: A political ideology. Roll 1D4 to learn more — (1) Progressive; (2) Conservative; (3) Authoritarian; or (4) Libertarian. [IB]",
            },
            {
                "range": "4",
                "name": "Economic",
                "summary": "Economic: An economic ideology. Roll 1D3 to learn more — (1) Capitalist/Free Market; (2) Communist/Socialist; or (3) Anarchoprimitivist/ Agrarian. [IB]",
            },
            {
                "range": "5",
                "name": "Philosophical",
                "summary": "Philosophical: A philosophical ideology. Roll 1D6 to learn more — (1) Cultural Relativism; (2) Moral Absolutism; (3) Skepticism; (4) Empiricism; (5) Determinism; or (6) Fated/Destiny. [IB]",
            },
            {
                "range": "6",
                "name": "Faith",
                "summary": "Faith: You are one of the “Faithful.” Modify your religion belief to “Motivated” or “Zealot”. You may re-roll if you do not have a religious belief, or choose a particular religious belief. [IB]",
            },
            {
                "range": "7",
                "name": "Greed",
                "summary": "Greed: You are “Greedy,” seeking to accumulate as much wealth as possible. [IB]",
            },
            {
                "range": "8",
                "name": "Reason",
                "summary": "Reason: You are an “Adherent to Reason,” firmly believing that science can provide an answer to any mystery. [IB]",
            },
            {
                "range": "9",
                "name": "Knowledge",
                "summary": "Knowledge: You are a “Seeker of Knowledge,” desirous to learn all you can. [IB]",
            },
            {
                "range": "10",
                "name": "Love",
                "summary": "Love: You are a “Romantic,” a true believer in the motto that love conquers all. [IB]",
            },
            {
                "range": "11",
                "name": "Pleasure",
                "summary": "Pleasure: You are a “Sensualist,” always on the lookout for a new experience. [IB]",
            },
            {
                "range": "12",
                "name": "Power",
                "summary": "Power: You are “Power Hungry” — while you may not have a firm idea of what you need the power for, you see it as a necessary antecedent to all other things. [IB]",
            },
            {
                "range": "13",
                "name": "Survival",
                "summary": "Survival: You believe in “Survival of the fittest,” whether in the jungle or on Wall Street.",
            },
            {
                "range": "14",
                "name": "Service",
                "summary": "Service: You are “In the Service of Humanity,” deriving value from the notion that you are serving a cause greater than your own, be it a cause, nation state, or humanity itself. [IB]",
            },
            {
                "range": "15",
                "name": "Iconoclast",
                "summary": "Iconoclast: You are a proud “Iconoclast,” putting the beliefs of others to the test and tearing them down if they prove wanting. [IB]",
            },
            {
                "range": "16",
                "name": "Environmentalism",
                "summary": "Environmentalism: You are an “Environmentalist,” the natural world and its creatures. [IB]",
            },
            {
                "range": "17",
                "name": "Discovery",
                "summary": "Discovery: You are an “Explorer” at heart — inspired by names like Shackleton, Scott, and Amundsen, seeking to explore unknown vistas heretofore untrod by humanity.",
            },
            {
                "range": "18",
                "name": "Patriot",
                "summary": "Patriot: You are among those who cry “For King and Country,” an ardent patriot and nationalist.",
            },
            {
                "range": "19",
                "name": "Altruist",
                "summary": "Altruist: You are a “Giver”, be it a philanthropist or an inmate willing to split their piece of bread.",
            },
            {
                "range": "20",
                "name": "Truth",
                "summary": "Truth: You are a “Seeker of Truth,” even if you may yourself have to lie from time to time in pursuit of a greater truth.",
            },
            {
                "range": "21",
                "name": "Equality",
                "summary": "Equality: You seek to remedy inequality in the world (as e.g., a “Political Rights Activist,” a “ Feminist,” or “Unionist”). [IB]",
            },
            {
                "range": "22",
                "name": "The Occult",
                "summary": "The Occult: Whether or not it matches your occupation, you are an “Occultist,” paying close attention to the signs hidden in astrology, numerology, and the tarot.",
            },
            {
                "range": "23-24",
                "name": "Thanatos",
                "summary": "Thanatos: You have beliefs that are widely reviled and may be inappropriate for your campaign. Discuss with your Keeper whether you should re-roll this result, and what would constitute an acceptable destructive ideology (e.g., “Racist,” “Sexist,” “Fascist,” etc.). [IB]",
            },
        ],
    },
    {
        "id": "significant_person",
        "code": "11A",
        "title": "Significant People (Identity)",
        "label": "Significant People (Identity)",
        "entries": [
            {
                "range": "1-19",
                "name": "Careerist",
                "summary": "Careerist: Someone closely associated with their occupation. Roll on Table 18A: Occupational Categories and the accompanying occupation list table (Table 18B: Occupation Lists) to determine their occupation.",
            },
            {
                "range": "20-21",
                "name": "One Percenter",
                "summary": "One Percenter: Someone fabulously wealthy, possibly listed among the world’s richest individuals.",
            },
            {
                "range": "22-25",
                "name": "A Guardian",
                "summary": "A Guardian: Someone responsible for raising you (e.g., parent, family member).",
            },
            {
                "range": "26-27",
                "name": "Relative",
                "summary": "Relative: One of your relatives (e.g., grandparent).",
            },
            {
                "range": "28-29",
                "name": "Sibling",
                "summary": "Sibling: One of your siblings. If you do not have any siblings, re-roll on this table.",
            },
            {
                "range": "30-31",
                "name": "Child",
                "summary": "Child: A child, possibly yours.",
            },
            {
                "range": "32-33",
                "name": "Childhood Friend",
                "summary": "Childhood Friend: A friend from childhood. You may have stayed in touch over the years or only recently reestablished contact.",
            },
            {
                "range": "34-35",
                "name": "Mentor",
                "summary": "Mentor: A teacher, professor, or someone else who taught or inspired you.",
            },
            {
                "range": "36-37",
                "name": "Neighbor",
                "summary": "Neighbor: A former or current neighbor.",
            },
            {
                "range": "38-39",
                "name": "Co-worker",
                "summary": "Co-worker: One of your co-workers. If you do not yet have an occupation, re-roll.",
            },
            {
                "range": "40",
                "name": "Foreigner",
                "summary": "Foreigner: A foreigner closely tied to their nationality. Roll on Table 2A: Country of Origins.",
            },
            {
                "range": "41",
                "name": "Criminal",
                "summary": "Criminal: A current or former criminal, or someone with existing criminal connections. You may roll on Table 24A: Types of Crime to learn what crime they engaged in.",
            },
            {
                "range": "42",
                "name": "Retiree",
                "summary": "Retiree: Someone who has retired from their profession. This may be a result of their occupation (e.g., police officer, firefighter, military veteran), prescient investments, injury, or other circumstances.",
            },
            {
                "range": "43",
                "name": "A Real Character",
                "summary": "A Real Character: Someone known for a particular personality trait. Roll on Table 9A: Traits.",
            },
            {
                "range": "44",
                "name": "Ideologue",
                "summary": "Ideologue: Someone known for a particular belief. Roll on Table 10A: Ideology & Beliefs.",
            },
            {
                "range": "45",
                "name": "Injured",
                "summary": "Injured: Someone who suffers from a defining long-lasting injury. Roll High/Low to determine whether it was a mental health condition (roll on Table 13B: Mental Health) or a physical injury (roll on Table 12B: Physical Injury).",
            },
            {
                "range": "46-47",
                "name": "Hobbyist",
                "summary": "Hobbyist: Someone closely connected with a hobby or unusual skill. Roll on Table 19B: Hobbies, Crafts, & Unusual Skills.",
            },
            {
                "range": "48",
                "name": "What We Own",
                "summary": "What We Own: Someone closely connected with their possessions. Roll High/Low to determine whether the item in question is an occult text (roll on Table 16B: Occult Texts) or something more mundane (roll on Table 15B: Mundane Items).",
            },
            {
                "range": "49-50",
                "name": "Appearances",
                "summary": "Appearances: Someone noteworthy for their appearance. Roll on Table 8A: Personal Description.",
            },
            {
                "range": "51",
                "name": "Unforgettable",
                "summary": "Unforgettable: Someone known for an uncommon appearance. Roll on Table 31D: Uncommon Features.",
            },
            {
                "range": "52",
                "name": "Nobility",
                "summary": "Nobility: Someone of noble birth who holds royal title either in your or their home country. The privileges and responsibilities that accompany their title define their identity.",
            },
            {
                "range": "53-54",
                "name": "Transient",
                "summary": "Transient: A transient individual. They may live on the street, in shelters, or in a vehicle.",
            },
            {
                "range": "55-56",
                "name": "Official",
                "summary": "Official: A local or national government worker, such as a civil servant.",
            },
            {
                "range": "57",
                "name": "Fed",
                "summary": "Fed: An agent with a governmental or government- sponsored investigative agency, such as the Federal Bureau of Investigation.",
            },
            {
                "range": "58",
                "name": "P.I.: A private investigator.",
                "summary": "P.I.: A private investigator.",
            },
            {
                "range": "59",
                "name": "Gumshoe",
                "summary": "Gumshoe: A detective with a local police agency.",
            },
            {
                "range": "60-61",
                "name": "Veteran",
                "summary": "Veteran: A current or former member of the military. Roll on Table 21A: Branch of Service to learn more.",
            },
            {
                "range": "62-63",
                "name": "Celebrity",
                "summary": "Celebrity: Someone well-known. Roll High/Low to determine whether the individual is famous or infamous.",
            },
            {
                "range": "64",
                "name": "Religious Leader",
                "summary": "Religious Leader: A religious leader, possibly ordained or leading a smaller sect or cult.",
            },
            {
                "range": "65-67",
                "name": "Expert",
                "summary": "Expert: An expert in a particular field. Roll on",
            },
            {
                "range": "68-70",
                "name": "Herodotus",
                "summary": "Herodotus: A historian. Roll on Table 31F: Ancient Cultures to learn their specialty.",
            },
            {
                "range": "71-72",
                "name": "Employer",
                "summary": "Employer: A supervisor or boss. Re-roll if you do not have an occupation yet or you have an occupation for which you would not ordinarily have an employer.",
            },
            {
                "range": "73-75",
                "name": "Band of Musicians",
                "summary": "Band of Musicians: A band or group of individuals who make music together, either professionally or casually. They may be famous or not, or known only within a particular subculture.",
            },
            {
                "range": "76-78",
                "name": "Immigrant Community",
                "summary": "Immigrant Community: A community of immigrants, possibly refugees, and likely minorities within their country of residence. Roll on Table 2A: Country of Origin to find out from where, or select a country neighboring your country of residence.",
            },
            {
                "range": "79-81",
                "name": "Marginalized Community",
                "summary": "Marginalized Community: A community that exists as a minority within the society and culture of their country of residence. This could be based on their ethnicity, religious affiliation, or other status.",
            },
            {
                "range": "82-84",
                "name": "Political Activists",
                "summary": "Political Activists: A group pursuing a political objective. This could include everything from a political lobbying group to terrorists.",
            },
            {
                "range": "85-87",
                "name": "Criminal Entity",
                "summary": "Criminal Entity: A group pursuing a criminal enterprise. This could include everything from a street gang, to an organized criminal syndicate, or a corrupt corporation.",
            },
            {
                "range": "88-89",
                "name": "Retired Villain",
                "summary": "Retired Villain: Someone who has retired from their life of villainy, but may still be reviled (or reformed). They could be, for example, a famous, but mundane, cat burglar living out their Golden Years, or a wizened sorcerer staving off death as long as possible.",
            },
            {
                "range": "89-90",
                "name": "Retired Hero",
                "summary": "Retired Hero: Someone who has retired from a life of great deeds, but may still be celebrated (or viewed as a has-been). They could be, for example, an emergency responder, admired for saving many lives, or a fellow investigator who battled eldritch horrors at the expense of their own sanity.",
            },
            {
                "range": "91-92",
                "name": "Spy",
                "summary": "Spy: A current, former, or “retired” spy. They refuse to say which, or what agency they work(ed) with, or even for what country, but you’re free to guess.",
            },
            {
                "range": "93-94",
                "name": "Investigator",
                "summary": "Investigator: A fellow investigator who opposes unseen forces and eldritch horrors.",
            },
            {
                "range": "95",
                "name": "Secret Order",
                "summary": "Secret Order: A member of a secret order or society.",
            },
            {
                "range": "96",
                "name": "Cult Member",
                "summary": "Cult Member: A member of a cult. Roll on Table 17I: Cults to learn which one.",
            },
            {
                "range": "97",
                "name": "Wizard",
                "summary": "Wizard: A practitioner of magic (genuine or not).",
            },
            {
                "range": "98",
                "name": "Psychic",
                "summary": "Psychic: A psychic who believes (and may in fact be capable of) predicting the future, reading minds or auras, or perceiving the paranormal. Decide how their psychic “gifts” manifest. The individual may be, for example, a police “consultant,” someone who suffers from crippling hallucinations, or answer a (pay-to-call) hotline.",
            },
            {
                "range": "99",
                "name": "Secret Government Agency",
                "summary": "Secret Government Agency: A member of a Secret Government Agency tasked with fighting indescribable horrors in the defense of humanity.",
            },
            {
                "range": "100",
                "name": "Inhuman",
                "summary": "Inhuman: Something not human (wholly or otherwise). Roll 1D6 to discover what — (1) Deep One Hybrid; (2) Ghoul; (3) Tcho-Tcho; (4); a spirit, ghost, or apparition; (5) a serpent person; or (6) an indescribable mass of changing flesh masquerading as human in a skin suit. Take Player Handout 2: The Disturbed.",
            },
        ],
    },
    {
        "id": "people_relationship",
        "code": "11B",
        "title": "Relationship",
        "label": "Relationship",
        "entries": [
            {
                "range": "1-5",
                "name": "Deadly Hatred",
                "summary": "Deadly Hatred: They despise you and view you as a threat. Not only will they take any opportunity to upset your plans, but they may actively scheme against you and seek to do you harm.",
            },
            {
                "range": "6-8",
                "name": "Blackmail",
                "summary": "Blackmail: They have some leverage over you (e.g., incriminating or embarrassing information about you or someone close to you). They may take advantage of this by asking for small favors to continue keeping the secret.",
            },
            {
                "range": "9-11",
                "name": "Intense Dislike",
                "summary": "Intense Dislike: While you don’t know why, they intensely dislike you, and may make your life difficult.",
            },
            {
                "range": "12-14",
                "name": "Jealousy",
                "summary": "Jealousy: They are jealous of something about you. It may be your accomplishments, possessions, opportunities, or other advantages. They will seize chances to humiliate you or attain the object of their desire.",
            },
            {
                "range": "15-17",
                "name": "Friendly Rivalry",
                "summary": "Friendly Rivalry: They are your friendly rival. While not exactly friends, you prefer to compete against each other rather than against others.",
            },
            {
                "range": "18-19",
                "name": "Prejudice",
                "summary": "Prejudice: They have a strong aversion to you because of some deep-seated prejudice (e.g., race, ethnicity, religion, or social class).",
            },
            {
                "range": "20-21",
                "name": "Family Rivals",
                "summary": "Family Rivals: They are a rival to your family. Roll 1D3 to determine the intensity of this rivalry — (1) casual; (2) committed; or (3) deadly.",
            },
            {
                "range": "22-23",
                "name": "Superiority Complex",
                "summary": "Superiority Complex: They desire to prove themselves superior to you (e.g., overall, in a specific field or skill), and will take opportunities to best you.",
            },
            {
                "range": "24-25",
                "name": "Incompatible Aim",
                "summary": "Incompatible Aim: Your rivalry is based on you both seeking something you cannot both possess, or the accomplishment of some goal incompatible with each other’s objectives.",
            },
            {
                "range": "26-27",
                "name": "Family Friends",
                "summary": "Family Friends: You have a friendship based on their friendship with your family. Roll 1D3 to determine the strength of your friendship — (1) casual; (2) committed; or (3) loyal.",
            },
            {
                "range": "28-29",
                "name": "Casual Friends",
                "summary": "Casual Friends: You will do small favors for one another if asked (with the expectation of reciprocity).",
            },
            {
                "range": "30-31",
                "name": "Friends",
                "summary": "Friends: Your friendship is based on shared interests (e.g., literature, music, games).",
            },
            {
                "range": "32-33",
                "name": "Shared Beliefs",
                "summary": "Shared Beliefs: You are friends on the basis of your shared outlook on life (e.g., political affiliation, values, ethics).",
            },
            {
                "range": "34-35",
                "name": "Protective",
                "summary": "Protective: Roll High/Low to determine whether you or they feel protective of the other, likely going out of their way to assist, even anticipating the other’s needs (on the basis of their — perceived — best interests).",
            },
            {
                "range": "36-37",
                "name": "Shared Experiences",
                "summary": "Shared Experiences: Your friendship is based on shared experiences (e.g., professional, personal, traumatic).",
            },
            {
                "range": "38-39",
                "name": "Affectionate",
                "summary": "Affectionate: Your relationship is built on mutual respect. You expect each of you to assist the other.",
            },
            {
                "range": "40-41",
                "name": "Role Model",
                "summary": "Role Model: Roll High/Low to determine whether they look up to you, or you to them. The admirer is likely to do small favors if asked.",
            },
            {
                "range": "42-43",
                "name": "Indebted",
                "summary": "Indebted: Roll High/Low to determine whether they are indebted to you, or you to them. The nature of this debt and the obligation to repay it is up to you.",
            },
            {
                "range": "44-45",
                "name": "Schooled",
                "summary": "Schooled: They taught you something, and a casual friendship has since developed between you. You may record a skill of your choice as a Non-Occupational Skill.",
            },
            {
                "range": "46-47",
                "name": "Meaning to Life",
                "summary": "Meaning to Life: They believe you give their life meaning. They may seek to emulate your accomplishments or mirror your beliefs. They are likely to defer to your judgment and assist if asked.",
            },
            {
                "range": "48-49",
                "name": "Wronged",
                "summary": "Wronged: Roll High/Low to determine whether they wronged you, or you them. As a result of this transgression, the guilty party seeks to make amends.",
            },
            {
                "range": "50-51",
                "name": "Idol",
                "summary": "Idol: They idolize you, causing them to interpret your actions in whatever light best supports their perceived vision of you. They are likely to assist with any request that furthers their image of who they think you are.",
            },
            {
                "range": "52-53",
                "name": "Regret",
                "summary": "Regret: They have feelings of regret towards you (e.g., did not help when they should; were not there for you). They are likely to assist you if asked to repair your relationship.",
            },
            {
                "range": "54-55",
                "name": "Groomed",
                "summary": "Groomed: They are grooming you for something. Whether you know what for is up to you. They assist you if doing so would further their objectives for you (while opposing anything that might undermine those efforts).",
            },
            {
                "range": "56-59",
                "name": "Destined",
                "summary": "Destined: They believe you are destined to be friends. They will go to great lengths to assist you, and may actively attempt to anticipate your needs.",
            },
            {
                "range": "60-63",
                "name": "Unrequited Love",
                "summary": "Unrequited Love: They are in love with you. You may choose to reciprocate these feelings, in which case record them as a Love Interest. Otherwise, they will remain devoted to you and go to great lengths to assist you.",
            },
            {
                "range": "64-67",
                "name": "Conversion",
                "summary": "Conversion: They desire to convert your thinking about a particular topic or belief, and will go to great lengths to persuade you or prove you wrong.",
            },
            {
                "range": "68-71",
                "name": "Saved Life",
                "summary": "Saved Life: Roll High/Low to determine whether you saved their life, or they yours. The one rescued owes a life debt to the other.",
            },
            {
                "range": "72-75",
                "name": "Retainer",
                "summary": "Retainer: Although you don’t know their ultimate motives, they routinely hire you to perform seemingly innocuous tasks for them.",
            },
            {
                "range": "76-80",
                "name": "Love Triangle",
                "summary": "Love Triangle: You, they, and a Love Interest are caught in a love triangle. You may determine who desires who, and how the three of you struggle to reconcile your feelings. Re-roll if the person is not an individual.",
            },
            {
                "range": "81-85",
                "name": "Ancestral Rivalry",
                "summary": "Ancestral Rivalry: You have an inherited rivalry from your ancient ancestors.",
            },
            {
                "range": "86-90",
                "name": "Inscrutable",
                "summary": "Inscrutable: Your relationship is ambiguous. Sometimes they assist you. Other times they try to thwart you. You do not know the nature of their agenda.",
            },
            {
                "range": "91-95",
                "name": "Under the Same Sign",
                "summary": "Under the Same Sign: They believe your close connection is the result of something arcane (e.g., being born under the same astrological sign, similar birthmarks, chosen by eldritch powers).",
            },
            {
                "range": "96-98",
                "name": "Complicated",
                "summary": "Complicated: Roll twice on this table and combine the results.",
            },
            {
                "range": "99-100",
                "name": "Magical Compulsion",
                "summary": "Magical Compulsion: They have a measure of control over you owing to magical or mystical force (e.g., a magical spell, totem, or artifact). While you are able to resist demands that would endanger you or be antithetical to your beliefs,",
            },
        ],
    },
    {
        "id": "meaningful_location",
        "code": "14A",
        "title": "Meaningful Locations",
        "label": "Meaningful Locations",
        "entries": [
            {
                "range": "1-4",
                "name": "A Medical Hospital",
                "summary": "A Medical Hospital [ML]",
            },
            {
                "range": "5-6",
                "name": "A Military Hospital",
                "summary": "A Military Hospital [ML]",
            },
            {
                "range": "7-8",
                "name": "A Prison Hospital",
                "summary": "A Prison Hospital [ML]",
            },
            {
                "range": "9-10",
                "name": "Your or Another Family’s Home",
                "summary": "Your or Another Family’s Home [ML]",
            },
            {
                "range": "11-13",
                "name": "An Institution of Higher Learning",
                "summary": "An Institution of Higher Learning [ML]",
            },
            {
                "range": "14-16",
                "name": "Your Hometown",
                "summary": "Your Hometown [ML]",
            },
            {
                "range": "17-19",
                "name": "Place You First Met a Love Interest (if you do not have a Love Interes",
                "summary": "Place You First Met a Love Interest (if you do not have a Love Interest, refer to Chapter 23: Romance) [ML]",
            },
            {
                "range": "20-22",
                "name": "Place for Quiet Contemplation (e.g., church, memorial, monument)",
                "summary": "Place for Quiet Contemplation (e.g., church, memorial, monument) [ML]",
            },
            {
                "range": "23-26",
                "name": "Place for Socializing (e.g., speakeasies, bar, wine club)",
                "summary": "Place for Socializing (e.g., speakeasies, bar, wine club) [ML]",
            },
            {
                "range": "27-30",
                "name": "A Grave or Cemetery (possibly containing a deceased loved one)",
                "summary": "A Grave or Cemetery (possibly containing a deceased loved one) [ML]",
            },
            {
                "range": "31-34",
                "name": "The Place you Are Happiest",
                "summary": "The Place you Are Happiest [ML]",
            },
            {
                "range": "35-40",
                "name": "A Workplace (yours or someone else’s)",
                "summary": "A Workplace (yours or someone else’s) [ML]",
            },
            {
                "range": "41-44",
                "name": "Field (e.g., meadow, wheat, corn)",
                "summary": "Field (e.g., meadow, wheat, corn) [ML]",
            },
            {
                "range": "45-46",
                "name": "Forest or Jungle (e.g., grove, opening, river)",
                "summary": "Forest or Jungle (e.g., grove, opening, river) [ML]",
            },
            {
                "range": "47-48",
                "name": "A Barn (possibly abandoned, purportedly or otherwise)",
                "summary": "A Barn (possibly abandoned, purportedly or otherwise) [ML]",
            },
            {
                "range": "49-51",
                "name": "A (Seemingly) Empty House",
                "summary": "A (Seemingly) Empty House [ML]",
            },
            {
                "range": "52-55",
                "name": "An Abandoned Building",
                "summary": "An Abandoned Building [ML]",
            },
            {
                "range": "56-60",
                "name": "A Secret Cave (possibly underwater depending on the tides)",
                "summary": "A Secret Cave (possibly underwater depending on the tides) [ML]",
            },
            {
                "range": "61-63",
                "name": "Somewhere You Vacationed (roll on Table 2A",
                "summary": "Somewhere You Vacationed (roll on Table 2A: Country of Origin to find out where, ignoring and re-rolling any result that matches your actual country of origin) [ML]",
            },
            {
                "range": "64-66",
                "name": "A Vehicle (e.g., automobile, bus, truck).",
                "summary": "A Vehicle (e.g., automobile, bus, truck). [ML]",
            },
            {
                "range": "67-68",
                "name": "A Sea-Going Vessel (e.g., yacht, cargo freighter, oil platform)",
                "summary": "A Sea-Going Vessel (e.g., yacht, cargo freighter, oil platform) [ML]",
            },
            {
                "range": "69-71",
                "name": "A Holy Building (e.g., church, mosque, temple).",
                "summary": "A Holy Building (e.g., church, mosque, temple). [ML]",
            },
            {
                "range": "72-73",
                "name": "A Prison or Prison Cell (possibly containing a loved one or rival) …",
                "summary": "A Prison or Prison Cell (possibly containing a loved one or rival) [ML]",
            },
            {
                "range": "74-75",
                "name": "A Laboratory",
                "summary": "A Laboratory [ML]",
            },
            {
                "range": "76-77",
                "name": "A Corporate Building or Headquarters",
                "summary": "A Corporate Building or Headquarters [ML]",
            },
            {
                "range": "78-80",
                "name": "A Castle or Country Estate",
                "summary": "A Castle or Country Estate [ML]",
            },
            {
                "range": "81-82",
                "name": "A Street or Alley (e.g., Red Light district, designer, neglected)",
                "summary": "A Street or Alley (e.g., Red Light district, designer, neglected) [ML]",
            },
            {
                "range": "83-84",
                "name": "A Brothel or Sex Club",
                "summary": "A Brothel or Sex Club [ML]",
            },
            {
                "range": "85-86",
                "name": "A Place That No Longer Exists (e.g., destroyed, temporary)",
                "summary": "A Place That No Longer Exists (e.g., destroyed, temporary) [ML]",
            },
            {
                "range": "87-89",
                "name": "Somewhere Imaginary (i.e., a place that has never existed in the mu…",
                "summary": "Somewhere Imaginary (i.e., a place that has never existed in the mundane world, possibly a place of fantasy, or a place from another time) [ML]",
            },
            {
                "range": "90-91",
                "name": "The Site of a Terrible Crime (e.g., murder, torture, worse).",
                "summary": "The Site of a Terrible Crime (e.g., murder, torture, worse). [ML]",
            },
            {
                "range": "92-93",
                "name": "An Occult Society Temple or Headquarters",
                "summary": "An Occult Society Temple or Headquarters [ML]",
            },
            {
                "range": "94-97",
                "name": "A Body of Water (e.g., reef, lake, river, ocean).",
                "summary": "A Body of Water (e.g., reef, lake, river, ocean). [ML]",
            },
            {
                "range": "98-99",
                "name": "A Place of Magical Potential (e.g., sacrificial circle, ley lines) …",
                "summary": "A Place of Magical Potential (e.g., sacrificial circle, ley lines) [ML]",
            },
            {
                "range": "100",
                "name": "Another Dimension (refer to Chapter 29A",
                "summary": "Another Dimension (refer to Chapter 29A: Other Dimensions). [ML] a connection with a particular place. Whether the connection is pleasant or not depends on the event that referred you here. Unless otherwise specified, roll on Table 14A: Meaningful Locations and record the result under Meaningful Locations.",
            },
        ],
    },
]

TABLE_BY_ID: dict[str, dict[str, Any]] = {t["id"]: t for t in TABLES}
FIELD_IDS: tuple[str, ...] = tuple(t["id"] for t in TABLES)


def _entry_value(entry: dict[str, Any]) -> str:
    """Stable option value: name (unique within a table)."""
    return str(entry["name"])


def _entries_by_name(table: dict[str, Any]) -> dict[str, dict[str, Any]]:
    return {_entry_value(e): e for e in table["entries"]}


def public_lists() -> dict[str, Any]:
    """Catalog for templates / context processors."""
    tables = []
    for t in TABLES:
        tables.append(
            {
                "id": t["id"],
                "code": t["code"],
                "title": t["title"],
                "label": t["label"],
                "options": [
                    {
                        "value": _entry_value(e),
                        "label": f'[{e["range"]}] {e["name"]}',
                        "summary": e["summary"],
                    }
                    for e in t["entries"]
                ],
            }
        )
    return {
        "tables": tables,
        "none": NONE,
        "random": RANDOM,
    }


def resolve_field(field_id: str, choice: str | None, *, default: str = NONE) -> str:
    """Resolve one form value to an entry name, or '' for None."""
    table = TABLE_BY_ID.get(field_id)
    if not table:
        return ""
    by_name = _entries_by_name(table)
    names = list(by_name.keys())
    raw = (choice if choice is not None else default) or default
    raw = str(raw).strip()
    if raw in ("", NONE, "None", "none"):
        return ""
    if raw == RANDOM:
        return random.choice(names) if names else ""
    if raw in by_name:
        return raw
    # Allow "range|name" or "[range] name" pasted values
    m = re.match(r"^\[(?P<r>[^\]]+)\]\s*(?P<n>.+)$", raw)
    if m and m.group("n").strip() in by_name:
        return m.group("n").strip()
    if "|" in raw:
        tail = raw.split("|", 1)[-1].strip()
        if tail in by_name:
            return tail
    # Unknown → random so typos still save something usable
    return random.choice(names) if names else ""


def sheet_key(field_id: str) -> str:
    """Pascal_Snake sheet key, e.g. place_of_birth → Place_Of_Birth."""
    return "_".join(p.capitalize() for p in field_id.split("_"))


def apply_to_sheet(sheet: dict[str, Any], choices: dict[str, str | None] | None = None, **kwargs: str | None) -> dict[str, str]:
    """Resolve all background fields; write sheet keys; return {field_id: resolved}."""
    merged: dict[str, str | None] = {}
    if choices:
        merged.update(choices)
    merged.update(kwargs)
    resolved: dict[str, str] = {}
    background: dict[str, str] = {}
    for field_id in FIELD_IDS:
        name = resolve_field(field_id, merged.get(field_id), default=NONE)
        resolved[field_id] = name
        key = sheet_key(field_id)
        sheet[key] = name
        sheet[field_id] = name
        if name:
            table = TABLE_BY_ID[field_id]
            entry = _entries_by_name(table).get(name) or {}
            summary = str(entry.get("summary") or name)
            sheet[f"{key}_Summary"] = summary
            sheet[f"{field_id}_summary"] = summary
            background[table["label"]] = summary
        else:
            sheet[f"{key}_Summary"] = ""
            sheet[f"{field_id}_summary"] = ""
    sheet["Character_Creation"] = background
    sheet["character_creation"] = background
    return resolved


def notes_lines(resolved: dict[str, str]) -> list[str]:
    """Human-readable dossier lines for non-empty background fields."""
    lines_out: list[str] = []
    for field_id in FIELD_IDS:
        name = (resolved.get(field_id) or "").strip()
        if not name:
            continue
        table = TABLE_BY_ID[field_id]
        entry = _entries_by_name(table).get(name) or {}
        summary = str(entry.get("summary") or name)
        rng = entry.get("range")
        label = table["label"]
        if rng:
            lines_out.append(f"{label}: [{rng}] {summary}")
        else:
            lines_out.append(f"{label}: {summary}")
    return lines_out


def append_notes(notes: str | list[str], resolved: dict[str, str]) -> str | list[str]:
    """Append background lines to notes; preserve type."""
    extra = notes_lines(resolved)
    if not extra:
        return notes
    block_lines = ["Character Creation:"] + [f"  • {ln}" for ln in extra]
    if isinstance(notes, list):
        return list(notes) + block_lines
    block = "\n".join(block_lines)
    if not notes:
        return block
    return notes.rstrip() + "\n" + block


def form_kwargs_from_request(form_get) -> dict[str, str]:
    """Pull background_* / bare field ids from a Flask request.form.get."""
    out: dict[str, str] = {}
    for field_id in FIELD_IDS:
        val = form_get(field_id) or form_get(f"bg_{field_id}") or ""
        out[field_id] = val
    return out


def sync_sheet_from_form(sheet: dict[str, Any]) -> None:
    """Re-apply summaries after a sheet edit posts background fields."""
    choices: dict[str, str | None] = {}
    for field_id in FIELD_IDS:
        key = sheet_key(field_id)
        raw = sheet.get(key) or sheet.get(field_id) or ""
        choices[field_id] = str(raw) if raw is not None else NONE
    apply_to_sheet(sheet, choices)


def stamp_built(built: dict[str, Any], choices: dict[str, str | None] | None) -> dict[str, Any]:
    """Apply background choices onto a generator result dict (sheet + notes)."""
    if not isinstance(built, dict):
        return built
    sheet = built.get("sheet")
    if not isinstance(sheet, dict):
        sheet = {}
        built["sheet"] = sheet
    resolved = apply_to_sheet(sheet, choices or {})
    notes = built.get("notes")
    if notes is None:
        notes = ""
    built["notes"] = append_notes(notes, resolved)
    return built

