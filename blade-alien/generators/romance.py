"""Romance catalog for Story Generators — shared across every game.

Source: Heinrich's Call of Cthulhu Guide to Character Creation, Chapter 23
(Romance.pdf). Tables 23A Love Interest, 23B Love, 23C Relationship Events,
plus enumerated sub-choices that appear fully inside that chapter.
"""

from __future__ import annotations

import random
from typing import Any

NONE = "__NONE__"
RANDOM = "__RANDOM__"

# ---------------------------------------------------------------------------
# Table 23A: Love Interest (1D100)
# ---------------------------------------------------------------------------
LOVE_INTERESTS: list[dict[str, Any]] = [
    {
        "id": "li_professional",
        "name": "A Professional",
        "range": "1-20",
        "summary": (
            "An individual closely associated with their occupation. Roll 1D12 for "
            "occupational category (Intellectual, Investigative, Law, Medicine, Science, "
            "Criminal, Artistic, Religious & Esoteric, Worker, Professional, Military, Other)."
        ),
    },
    {
        "id": "li_mentor",
        "name": "A Mentor",
        "range": "21-22",
        "summary": (
            "A teacher, professor, or someone who has helped educate, inspire, and support you."
        ),
    },
    {
        "id": "li_neighbor",
        "name": "A Neighbor",
        "range": "23-24",
        "summary": "Lives, or lived, near you (possibly next door).",
    },
    {
        "id": "li_coworker",
        "name": "A Co-Worker",
        "range": "25-26",
        "summary": (
            "Shares your occupation and works alongside you. Re-roll if you do not have "
            "an Occupation."
        ),
    },
    {
        "id": "li_ally",
        "name": "An Ally",
        "range": "27-28",
        "summary": "Someone allied to you and your cause.",
    },
    {
        "id": "li_enemy",
        "name": "An Enemy",
        "range": "29-31",
        "summary": "Someone antagonistic to you.",
    },
    {
        "id": "li_family_friend",
        "name": "A Family Friend",
        "range": "32-33",
        "summary": "Friends with your family, and by extension you.",
    },
    {
        "id": "li_family_rival",
        "name": "A Family Rival",
        "range": "34-35",
        "summary": (
            "Someone who (or whose family) has an antagonistic relationship with your family."
        ),
    },
    {
        "id": "li_foreigner",
        "name": "A Foreigner",
        "range": "36-37",
        "summary": "Closely tied to their nationality (Country of Origin).",
    },
    {
        "id": "li_criminal",
        "name": "A Criminal",
        "range": "38",
        "summary": "Engages in criminal activity (Type of Crime).",
    },
    {
        "id": "li_retiree",
        "name": "A Retiree",
        "range": "39",
        "summary": (
            "Retired from professional life (occupation, investments, or other circumstances). "
            "May involve a significant age gap."
        ),
    },
    {
        "id": "li_age_difference",
        "name": "Age Difference",
        "range": "40",
        "summary": (
            "Someone of a significantly different age than you — significantly older or younger."
        ),
    },
    {
        "id": "li_professional_rival",
        "name": "A Professional Rival",
        "range": "41-42",
        "summary": (
            "Shares your occupation but competes for favor, assignments, awards, etc. "
            "Re-roll if you do not presently have an Occupation."
        ),
    },
    {
        "id": "li_real_character",
        "name": "A Real Character",
        "range": "43-44",
        "summary": (
            "Known for a particular personality trait. You may share the same trait or hold "
            "its opposite."
        ),
    },
    {
        "id": "li_scarred",
        "name": "Scarred",
        "range": "45-46",
        "summary": (
            "Suffers from a long-lasting injury that has become part of their identity — "
            "mental or physical."
        ),
    },
    {
        "id": "li_hobbyist",
        "name": "Hobbyist",
        "range": "47-48",
        "summary": "Identity closely connected with a hobby or unusual skill.",
    },
    {
        "id": "li_materialist",
        "name": "Materialist",
        "range": "49-50",
        "summary": "Identity closely connected with a particular treasured possession.",
    },
    {
        "id": "li_appearances",
        "name": "Appearances",
        "range": "51-52",
        "summary": "Noteworthy for their appearance (personal description).",
    },
    {
        "id": "li_noble",
        "name": "A Noble",
        "range": "53-54",
        "summary": (
            "Of noble birth, holding royal title; privileges and responsibilities partly "
            "define their identity."
        ),
    },
    {
        "id": "li_transient",
        "name": "Transient",
        "range": "55-56",
        "summary": "Transient — may live on the street, in shelters, or in a vehicle.",
    },
    {
        "id": "li_bureaucrat",
        "name": "Bureaucrat",
        "range": "57-58",
        "summary": "Local or national government worker, such as a civil servant.",
    },
    {
        "id": "li_badged",
        "name": "Badged",
        "range": "59-60",
        "summary": (
            "Agent with a governmental investigative agency (e.g. Federal Bureau of Investigation)."
        ),
    },
    {
        "id": "li_pi",
        "name": "P.I.",
        "range": "61-62",
        "summary": (
            "Private investigator — independent, or running / working in a private agency."
        ),
    },
    {
        "id": "li_gumshoe",
        "name": "Gumshoe",
        "range": "63-64",
        "summary": "Detective with a local police agency.",
    },
    {
        "id": "li_childhood_friend",
        "name": "A Childhood Friend",
        "range": "65-66",
        "summary": "Someone you befriended when you were both children.",
    },
    {
        "id": "li_reservist",
        "name": "Reservist",
        "range": "67",
        "summary": (
            "Military veteran in addition to their occupation; identity remains aligned "
            "with their service (Branch of Service)."
        ),
    },
    {
        "id": "li_existing_relationship",
        "name": "Existing Relationship",
        "range": "68-69",
        "summary": "Already married, or in a lasting relationship.",
    },
    {
        "id": "li_widowed",
        "name": "Widowed",
        "range": "70-71",
        "summary": "A widowed spouse.",
    },
    {
        "id": "li_celebrity",
        "name": "Celebrity",
        "range": "72-74",
        "summary": "Well-known — famous or infamous.",
    },
    {
        "id": "li_faith_leader",
        "name": "Faith Leader",
        "range": "75-76",
        "summary": (
            "Religious leader, possibly titled in an established religion or a smaller sect/cult."
        ),
    },
    {
        "id": "li_historian",
        "name": "A Historian",
        "range": "77-78",
        "summary": "Expert in an ancient civilization.",
    },
    {
        "id": "li_institutionalized",
        "name": "Institutionalized",
        "range": "79-80",
        "summary": (
            "Previously institutionalized for a psychiatric disorder — medical cause or "
            "something very real."
        ),
    },
    {
        "id": "li_convict",
        "name": "Convict",
        "range": "81-82",
        "summary": (
            "Former criminal who spent years in a penitentiary after confessing or plea bargain "
            "(or may still be incarcerated)."
        ),
    },
    {
        "id": "li_faithful",
        "name": "Faithful",
        "range": "83-84",
        "summary": "Closely connected to their religion.",
    },
    {
        "id": "li_parent",
        "name": "Parent",
        "range": "85-87",
        "summary": (
            "Already has one or more children with whom their identity is strongly connected."
        ),
    },
    {
        "id": "li_body_double",
        "name": "Body Double",
        "range": "88",
        "summary": (
            "Apparent duplicate of someone you have met previously, with their own separate "
            "personality and history. [ESE]"
        ),
    },
    {
        "id": "li_spy",
        "name": "Spy",
        "range": "89-90",
        "summary": (
            "Covert operative first met while seeing them in action. Mission may be "
            "assassination, corporate/industrial theft or espionage, surveillance, rendezvous, "
            "smuggling, or sabotage."
        ),
    },
    {
        "id": "li_defender",
        "name": "Defender of Humanity",
        "range": "91-92",
        "summary": (
            "Member of a secret order dedicated to researching and opposing indescribable "
            "horrors in defense of humanity."
        ),
    },
    {
        "id": "li_cultist",
        "name": "Cultist",
        "range": "93-94",
        "summary": "Member of a cult — willing or unwilling. [ESE]",
    },
    {
        "id": "li_corporate_rep",
        "name": "Corporate Rep",
        "range": "95",
        "summary": (
            "Represents a large, well-financed, highly secretive corporation with an uncertain "
            "agenda."
        ),
    },
    {
        "id": "li_psychic",
        "name": "A Psychic",
        "range": "96",
        "summary": (
            "Believes (and may be capable of) seeing the future, reading minds or auras, or "
            "perceiving the paranormal. [ESE]"
        ),
    },
    {
        "id": "li_troubled",
        "name": "Troubled",
        "range": "97",
        "summary": "Suffering from severe hallucinations (possibly real, or prophetic).",
    },
    {
        "id": "li_secret_agent",
        "name": "Secret Agent",
        "range": "98",
        "summary": "Member of a Secret Government Agency with an uncertain agenda.",
    },
    {
        "id": "li_time_traveler",
        "name": "Time Traveler",
        "range": "99",
        "summary": (
            "Claims to be a time traveler from the future; carefully guards information about "
            "your or the world's \"future,\" including why they are here."
        ),
    },
    {
        "id": "li_interspecies",
        "name": "Interspecies",
        "range": "100",
        "summary": (
            "Not fully human — descends from genetic hybrids destined to transform into an "
            "aquatic being; signs of heritage (enlarged eyes, wide mouth, premature balding, "
            "or ethereal inhuman beauty). [ESE]"
        ),
    },
]

# ---------------------------------------------------------------------------
# Table 23B: Love (1D100) — how a new relationship develops
# ---------------------------------------------------------------------------
LOVES: list[dict[str, Any]] = [
    {
        "id": "love_unrequited",
        "name": "Unrequited Love",
        "range": "1-10",
        "summary": (
            "Either you or the Love Interest's love is unrequited; you may instead remain friends."
        ),
    },
    {
        "id": "love_committed",
        "name": "Committed",
        "range": "11-55",
        "summary": (
            "Committed relationship (e.g. marriage, civil union). May or may not result in "
            "children. [SP]"
        ),
    },
    {
        "id": "love_children",
        "name": "Children",
        "range": "56-60",
        "summary": (
            "You and the Love Interest have a child together (natural birth, surrogate, or "
            "adoption). Decide whether intended, and whether you enter a committed relationship "
            "or remain friends/acquaintances. [SP]"
        ),
    },
    {
        "id": "love_disapproval",
        "name": "Disapproval",
        "range": "61-66",
        "summary": (
            "Your or your Love Interest's friends and/or family disapprove of the relationship."
        ),
    },
    {
        "id": "love_trust_betrayed",
        "name": "Trust Betrayed",
        "range": "67-70",
        "summary": (
            "You or the Love Interest betrays the other's trust. Relationship may continue or "
            "end (Love Interest potentially becoming a rival or enemy)."
        ),
    },
    {
        "id": "love_one_night",
        "name": "One-Night Stand",
        "range": "71-75",
        "summary": "Limited to a memorable one-night stand; you may meet again.",
    },
    {
        "id": "love_seasonal",
        "name": "Seasonal Fling",
        "range": "76-80",
        "summary": (
            "You share a season together after which the Love Interest exits your life "
            "(possibly moved away); you may keep in touch or attempt long-distance."
        ),
    },
    {
        "id": "love_misfortune",
        "name": "Misfortune",
        "range": "81-83",
        "summary": "Tragedy befalls the Love Interest (Misfortune table applied to them).",
    },
    {
        "id": "love_better_together",
        "name": "Better Together",
        "range": "84-86",
        "summary": (
            "Love Interest helps you become a better person — skill growth, discard Injured/"
            "Disturbed handouts, gain a positive trait. [T]"
        ),
    },
    {
        "id": "love_hobby_buddy",
        "name": "Hobby Buddy",
        "range": "87-89",
        "summary": "You and the Love Interest develop a shared hobby.",
    },
    {
        "id": "love_tragedy",
        "name": "Tragedy",
        "range": "90-91",
        "summary": (
            "Love Interest dies after an intense relationship — accident, natural causes, "
            "mysterious circumstances, or Mythos creature attack. [ESE]"
        ),
    },
    {
        "id": "love_polyamory",
        "name": "Polyamory",
        "range": "92-93",
        "summary": (
            "Love Interest seeks a polyamorous relationship. End and remain friends, or add "
            "another Love Interest into a committed triad. [SP]"
        ),
    },
    {
        "id": "love_nonexclusive",
        "name": "Nonexclusive",
        "range": "94-95",
        "summary": "Committed, but not monogamous relationship. [T]",
    },
    {
        "id": "love_mysterious_disappearance",
        "name": "Mysterious Disappearance",
        "range": "96-97",
        "summary": (
            "You share a season with the Love Interest who thereafter vanishes under mysterious "
            "circumstances (Winter, Spring, Summer, or Autumn). [ESE]"
        ),
    },
    {
        "id": "love_soulmate",
        "name": "Soulmate",
        "range": "98-100",
        "summary": (
            "Love Interest is your soulmate. Future developments that would dissolve the "
            "relationship (other than death) should be re-rolled. Discard Disturbed. [T] [SP]"
        ),
    },
]

# ---------------------------------------------------------------------------
# Table 23C: Relationship Events (1D100) — ongoing Love Interest
# ---------------------------------------------------------------------------
RELATIONSHIP_EVENTS: list[dict[str, Any]] = [
    {
        "id": "re_better_not_ask",
        "name": "Better Not Ask…",
        "range": "1-3",
        "summary": (
            "Relationship ends bitterly (separation, divorce); you become intense rivals. [SP]"
        ),
    },
    {
        "id": "re_better_apart",
        "name": "Better Apart",
        "range": "4-5",
        "summary": "Relationship ends amicably; you remain good friends. [SP]",
    },
    {
        "id": "re_child",
        "name": "Child",
        "range": "6-36",
        "summary": "One or more children in partnership with an existing Love Interest. [SP]",
    },
    {
        "id": "re_partner_of_means",
        "name": "Partner of Means",
        "range": "37-39",
        "summary": (
            "Existing Love Interest is or becomes a person of means; Credit Rating may rise "
            "from association."
        ),
    },
    {
        "id": "re_new_opportunities",
        "name": "New Opportunities",
        "range": "40-41",
        "summary": (
            "Love Interest inspires or provides opportunity to change occupations "
            "(Other Occupations / Potential Occupations)."
        ),
    },
    {
        "id": "re_better_self",
        "name": "A Better Self",
        "range": "42-44",
        "summary": (
            "Love Interest helps you become a better person — skill, discard Injured/Disturbed, "
            "gain a trait. [T]"
        ),
    },
    {
        "id": "re_special_gift",
        "name": "Special Gift",
        "range": "45-46",
        "summary": (
            "Love Interest trusts you with a gift of great value (Pendant of the King or "
            "Treasured Possession). [TP]"
        ),
    },
    {
        "id": "re_partner_excels",
        "name": "Partner Excels",
        "range": "47-48",
        "summary": (
            "Love Interest's professional dedication is infectious; record an appropriate "
            "Non-Occupational Skill based on their occupation."
        ),
    },
    {
        "id": "re_soulmate",
        "name": "Soulmate",
        "range": "49-50",
        "summary": (
            "Love Interest proves to be your soulmate. Re-roll dissolving developments "
            "(other than death). Discard Disturbed. If already soulmates, roll again. [SP] [T]"
        ),
    },
    {
        "id": "re_family_pet",
        "name": "Family Pet",
        "range": "51-53",
        "summary": "Love Interest gets you a pet.",
    },
    {
        "id": "re_favorite_spot",
        "name": "Favorite Spot",
        "range": "54-56",
        "summary": (
            "You and your Love Interest develop a special connection to a place "
            "(Meaningful Location). [ML]"
        ),
    },
    {
        "id": "re_family_vacation",
        "name": "Family Vacation",
        "range": "57-59",
        "summary": (
            "Vacation with Love Interest — international or domestic — developing a special "
            "connection to a place. [ML]"
        ),
    },
    {
        "id": "re_troubled_loved_one",
        "name": "Troubled Loved One",
        "range": "60",
        "summary": (
            "Love Interest develops a mental illness (inherited, accident, or something they saw)."
        ),
    },
    {
        "id": "re_gift",
        "name": "Gift",
        "range": "61-64",
        "summary": "Love Interest gives you a gift (Mundane Item). [TP]",
    },
    {
        "id": "re_dark_secret",
        "name": "Dark Secret",
        "range": "65-67",
        "summary": (
            "You realize your Love Interest has a dark secret (odd hours, scholarly "
            "correspondence, musings about extraterrestrials, etc.). [ESE]"
        ),
    },
    {
        "id": "re_partners_dark_legacy",
        "name": "Partner's Dark Legacy",
        "range": "68",
        "summary": (
            "Existing Love Interest is not fully human — genetic hybrid destined for aquatic "
            "transformation. [ESE]"
        ),
    },
    {
        "id": "re_breach_of_trust",
        "name": "Breach of Trust",
        "range": "69-70",
        "summary": (
            "Affair with another partner. Relationship may end (Love Interest may become "
            "enemy or rival). [T] [SP]"
        ),
    },
    {
        "id": "re_relationship_troubles",
        "name": "Relationship Troubles",
        "range": "71-73",
        "summary": "You end the relationship — amicable or contentious. [SP]",
    },
    {
        "id": "re_polyamorous",
        "name": "Polyamorous Relationship",
        "range": "74-75",
        "summary": (
            "Committed polyamorous relationship with a third person (roll another Love Interest). "
            "[SP]"
        ),
    },
    {
        "id": "re_long_distance",
        "name": "Long-Distance Relationship",
        "range": "76-78",
        "summary": (
            "You or your Love Interest are called away for a substantial time apart "
            "(Country of Origin). [ML]"
        ),
    },
    {
        "id": "re_foreign_agent",
        "name": "Foreign Agent",
        "range": "79",
        "summary": (
            "Love Interest is a spy for a foreign government — either truly loves you, or you "
            "are merely a cover (Disturbed; may end / become enemy). [SP]"
        ),
    },
    {
        "id": "re_secret_agent",
        "name": "Secret Agent",
        "range": "80",
        "summary": (
            "Love Interest works with a Secret Government Agency and invites you to apply. "
            "End or continue (they remain a friend)."
        ),
    },
    {
        "id": "re_vanished",
        "name": "Vanished",
        "range": "81-82",
        "summary": "Love Interest vanishes; fate remains a mystery. Take Disturbed.",
    },
    {
        "id": "re_not_who_you_thought",
        "name": "Not Who You Thought",
        "range": "83-85",
        "summary": (
            "Love Interest leads a second life with other relationships and a different family. "
            "Take Disturbed; may end (enemy/rival)."
        ),
    },
    {
        "id": "re_secret_wizard",
        "name": "Secret Wizard",
        "range": "86",
        "summary": (
            "Offers to teach secret knowledge (spell if accepted; Disturbed). Occult as "
            "Non-Occupational Skill either way. [ESE]"
        ),
    },
    {
        "id": "re_death",
        "name": "Death",
        "range": "87-89",
        "summary": (
            "Love Interest dies — murdered by unknown assailants, or accident (possibly your "
            "negligence → Disturbed)."
        ),
    },
    {
        "id": "re_past_lover",
        "name": "Past Lover",
        "range": "90-91",
        "summary": (
            "One of the Love Interest's previous relationships returns and takes a dislike to "
            "you. [SP]"
        ),
    },
    {
        "id": "re_rescued",
        "name": "Rescued",
        "range": "92-93",
        "summary": (
            "Love Interest rescues you from great danger — crime, natural disaster/accident, "
            "financial crisis, or otherworldly (cults / Mythos creatures). [ESE]"
        ),
    },
    {
        "id": "re_open_relationship",
        "name": "Open Relationship",
        "range": "94-95",
        "summary": (
            "Love Interest seeks an open relationship. End and remain friends, or continue."
        ),
    },
    {
        "id": "re_kidnapped",
        "name": "Kidnapped",
        "range": "96",
        "summary": (
            "Love Interest is kidnapped; expedition to rescue them. Success rescues them; "
            "failure → Luck for self-rescue or unknown fate."
        ),
    },
    {
        "id": "re_in_distress",
        "name": "In Distress",
        "range": "97",
        "summary": (
            "You are kidnapped; Love Interest must rescue you. Luck: success rescued; fail → "
            "Love Interest injured and you must escape or remain captive."
        ),
    },
    {
        "id": "re_dreamlands",
        "name": "Dreamlands Adventures",
        "range": "98",
        "summary": (
            "Adventure together in the Dreamlands, or Love Interest teaches you to enter them. "
            "[ESE]"
        ),
    },
    {
        "id": "re_unremembered",
        "name": "Unremembered",
        "range": "99",
        "summary": (
            "Love Interest vanishes; existence erased from the world except your memories; "
            "effects fade. Take Disturbed. [ESE]"
        ),
    },
    {
        "id": "re_lost_dimension",
        "name": "Lost to Another Dimension",
        "range": "100",
        "summary": (
            "Love Interest lost to another dimension (own doing, accident, or purposeful act). "
            "Remains lost at campaign start. [ESE]"
        ),
    },
]

# ---------------------------------------------------------------------------
# Enumerated sub-choices fully listed inside Romance.pdf
# ---------------------------------------------------------------------------
PROFESSIONAL_CATEGORIES: list[dict[str, str]] = [
    {"id": "pc_intellectual", "name": "Intellectual"},
    {"id": "pc_investigative", "name": "Investigative"},
    {"id": "pc_law", "name": "Law"},
    {"id": "pc_medicine", "name": "Medicine"},
    {"id": "pc_science", "name": "Science"},
    {"id": "pc_criminal", "name": "Criminal"},
    {"id": "pc_artistic", "name": "Artistic"},
    {"id": "pc_religious", "name": "Religious & Esoteric"},
    {"id": "pc_worker", "name": "Worker"},
    {"id": "pc_professional", "name": "Professional"},
    {"id": "pc_military", "name": "Military"},
    {"id": "pc_other", "name": "Other"},
]

SPY_MISSIONS: list[dict[str, str]] = [
    {"id": "spy_assassination", "name": "Assassination"},
    {"id": "spy_espionage", "name": "Corporate or industrial theft / espionage"},
    {"id": "spy_surveillance", "name": "Target or location surveillance"},
    {"id": "spy_rendezvous", "name": "Rendezvous with an operative or informant"},
    {"id": "spy_smuggling", "name": "Smuggling"},
    {"id": "spy_sabotage", "name": "Sabotage"},
]

AGE_DIFFERENCES: list[dict[str, str]] = [
    {"id": "age_older", "name": "Significantly older"},
    {"id": "age_younger", "name": "Significantly younger"},
]

CELEBRITY_FAME: list[dict[str, str]] = [
    {"id": "fame_famous", "name": "Famous"},
    {"id": "fame_infamous", "name": "Infamous"},
]

SCAR_TYPES: list[dict[str, str]] = [
    {"id": "scar_mental", "name": "Mental injury / illness"},
    {"id": "scar_physical", "name": "Physical injury"},
]

TRAIT_ALIGNMENTS: list[dict[str, str]] = [
    {"id": "trait_same", "name": "You share the same trait"},
    {"id": "trait_opposite", "name": "You have the opposite trait"},
]

UNREQUITED_WHO: list[dict[str, str]] = [
    {"id": "unreq_you", "name": "Your love is unrequited"},
    {"id": "unreq_theirs", "name": "Love Interest's love is unrequited"},
]

COMMITTED_CHILDREN: list[dict[str, str]] = [
    {"id": "kids_yes", "name": "Relationship results in children"},
    {"id": "kids_no", "name": "No children"},
]

DISAPPROVAL_WHO: list[dict[str, str]] = [
    {"id": "dis_your", "name": "Your friends/family disapprove"},
    {"id": "dis_theirs", "name": "Love Interest's friends/family disapprove"},
]

TRUST_BETRAYER: list[dict[str, str]] = [
    {"id": "betray_you", "name": "You betray their trust"},
    {"id": "betray_them", "name": "Love Interest betrays your trust"},
]

TRAGEDY_CAUSES: list[dict[str, str]] = [
    {"id": "trag_accident", "name": "Died in an accident"},
    {"id": "trag_natural", "name": "Succumbed to natural causes (illness, disease)"},
    {"id": "trag_mysterious", "name": "Mysterious circumstances (vanished, suicide, unknown)"},
    {"id": "trag_mythos", "name": "Died in an attack by a Mythos creature"},
]

SEASONS: list[dict[str, str]] = [
    {"id": "season_winter", "name": "Winter"},
    {"id": "season_spring", "name": "Spring"},
    {"id": "season_summer", "name": "Summer"},
    {"id": "season_autumn", "name": "Autumn"},
]

VACATION_SCOPE: list[dict[str, str]] = [
    {"id": "vac_international", "name": "International vacation"},
    {"id": "vac_domestic", "name": "Domestic vacation"},
]

LONG_DISTANCE_WHO: list[dict[str, str]] = [
    {"id": "ld_you", "name": "You are called away"},
    {"id": "ld_them", "name": "Love Interest is called away"},
]

FOREIGN_AGENT_LOYALTY: list[dict[str, str]] = [
    {"id": "fa_loves", "name": "Love Interest actually loves you"},
    {"id": "fa_cover", "name": "You are merely a cover"},
]

DEATH_CAUSES: list[dict[str, str]] = [
    {"id": "death_murder", "name": "Murdered by unknown assailants"},
    {"id": "death_accident", "name": "Died in an accident"},
]

RESCUE_DANGERS: list[dict[str, str]] = [
    {"id": "rescue_crime", "name": "Crime"},
    {"id": "rescue_disaster", "name": "Natural disaster or accident"},
    {"id": "rescue_financial", "name": "Financial crisis"},
    {"id": "rescue_otherworldly", "name": "Otherworldly (cults / Mythos creatures)"},
]

# Field registry for UI + resolution (form name → options list + prompt label)
FIELDS: list[dict[str, Any]] = [
    {
        "key": "romance_love_interest",
        "label": "Love Interest (Table 23A)",
        "hint": "Who the bond is with — typically an NPC.",
        "options": LOVE_INTERESTS,
    },
    {
        "key": "romance_love",
        "label": "Romance / Love (Table 23B)",
        "hint": "How a new relationship with the Love Interest develops.",
        "options": LOVES,
    },
    {
        "key": "romance_relationship_event",
        "label": "Relationship Event (Table 23C)",
        "hint": "Event relating to an ongoing relationship with an existing Love Interest.",
        "options": RELATIONSHIP_EVENTS,
    },
    {
        "key": "romance_professional_category",
        "label": "Professional category (23A detail)",
        "hint": "When Love Interest is A Professional — occupational category (1D12).",
        "options": PROFESSIONAL_CATEGORIES,
        "detail": True,
    },
    {
        "key": "romance_spy_mission",
        "label": "Spy mission (23A detail)",
        "hint": "When Love Interest is a Spy — mission first seen in action (1D6).",
        "options": SPY_MISSIONS,
        "detail": True,
    },
    {
        "key": "romance_age_difference",
        "label": "Age difference (23A detail)",
        "hint": "When Love Interest is Age Difference — older or younger.",
        "options": AGE_DIFFERENCES,
        "detail": True,
    },
    {
        "key": "romance_celebrity_fame",
        "label": "Celebrity fame (23A detail)",
        "hint": "When Love Interest is a Celebrity — famous or infamous.",
        "options": CELEBRITY_FAME,
        "detail": True,
    },
    {
        "key": "romance_scar_type",
        "label": "Scar type (23A detail)",
        "hint": "When Love Interest is Scarred — mental or physical.",
        "options": SCAR_TYPES,
        "detail": True,
    },
    {
        "key": "romance_trait_alignment",
        "label": "Trait alignment (23A detail)",
        "hint": "When Love Interest is A Real Character — same trait or opposite.",
        "options": TRAIT_ALIGNMENTS,
        "detail": True,
    },
    {
        "key": "romance_unrequited_who",
        "label": "Unrequited who (23B detail)",
        "hint": "When Romance is Unrequited Love.",
        "options": UNREQUITED_WHO,
        "detail": True,
    },
    {
        "key": "romance_committed_children",
        "label": "Committed → children? (23B detail)",
        "hint": "When Romance is Committed.",
        "options": COMMITTED_CHILDREN,
        "detail": True,
    },
    {
        "key": "romance_disapproval_who",
        "label": "Disapproval who (23B detail)",
        "hint": "When Romance is Disapproval.",
        "options": DISAPPROVAL_WHO,
        "detail": True,
    },
    {
        "key": "romance_trust_betrayer",
        "label": "Trust betrayer (23B detail)",
        "hint": "When Romance is Trust Betrayed.",
        "options": TRUST_BETRAYER,
        "detail": True,
    },
    {
        "key": "romance_tragedy_cause",
        "label": "Tragedy cause (23B detail)",
        "hint": "When Romance is Tragedy — how the Love Interest died (1D4).",
        "options": TRAGEDY_CAUSES,
        "detail": True,
    },
    {
        "key": "romance_season",
        "label": "Season shared (23B detail)",
        "hint": "When Romance is Mysterious Disappearance — season shared before vanishing.",
        "options": SEASONS,
        "detail": True,
    },
    {
        "key": "romance_vacation_scope",
        "label": "Vacation scope (23C detail)",
        "hint": "When Relationship Event is Family Vacation.",
        "options": VACATION_SCOPE,
        "detail": True,
    },
    {
        "key": "romance_long_distance_who",
        "label": "Long-distance who (23C detail)",
        "hint": "When Relationship Event is Long-Distance Relationship.",
        "options": LONG_DISTANCE_WHO,
        "detail": True,
    },
    {
        "key": "romance_foreign_agent_loyalty",
        "label": "Foreign agent loyalty (23C detail)",
        "hint": "When Relationship Event is Foreign Agent.",
        "options": FOREIGN_AGENT_LOYALTY,
        "detail": True,
    },
    {
        "key": "romance_death_cause",
        "label": "Death cause (23C detail)",
        "hint": "When Relationship Event is Death.",
        "options": DEATH_CAUSES,
        "detail": True,
    },
    {
        "key": "romance_rescue_danger",
        "label": "Rescue danger (23C detail)",
        "hint": "When Relationship Event is Rescued — danger type (1D4).",
        "options": RESCUE_DANGERS,
        "detail": True,
    },
]

FIELDS_BY_KEY = {f["key"]: f for f in FIELDS}


def _index_options(options: list[dict[str, Any]]) -> dict[str, dict[str, Any]]:
    return {o["id"]: o for o in options}


def public_catalog() -> dict[str, Any]:
    """UI payload for the shared Romance section on every Story Generator."""
    fields_out = []
    by_id: dict[str, dict[str, Any]] = {}
    for field in FIELDS:
        opts = []
        for o in field["options"]:
            row = {
                "id": o["id"],
                "name": o["name"],
                "range": o.get("range") or "",
                "summary": o.get("summary") or "",
            }
            opts.append(row)
            by_id[o["id"]] = {**row, "field": field["key"], "label": field["label"]}
        fields_out.append(
            {
                "key": field["key"],
                "label": field["label"],
                "hint": field.get("hint") or "",
                "detail": bool(field.get("detail")),
                "options": opts,
            }
        )
    return {"fields": fields_out, "by_id": by_id}


def resolve_option(field_key: str, val: str | None) -> dict[str, Any] | None:
    """Resolve one Romance form value. None → omit; Random → pick."""
    if val in ("", NONE, None):
        return None
    field = FIELDS_BY_KEY.get(field_key)
    if not field:
        return None
    options = field["options"]
    if not options:
        return None
    if val == RANDOM:
        return random.choice(options)
    return _index_options(options).get(val)


def resolve_from_form(form_get) -> dict[str, dict[str, Any]]:
    """Resolve all Romance fields from a mapping / request.form getter."""
    resolved: dict[str, dict[str, Any]] = {}
    for field in FIELDS:
        key = field["key"]
        raw = form_get(key) if callable(form_get) else form_get.get(key)
        row = resolve_option(key, raw)
        if row:
            resolved[key] = row
    return resolved


def format_romance_prompt_block(resolved: dict[str, dict[str, Any]]) -> list[str]:
    """Lines to weave into a GM prompt when any Romance field is selected."""
    if not resolved:
        return []
    lines = [
        "ROMANCE (optional seed — weave into character bonds / stakes, do not dump tables):",
    ]
    for field in FIELDS:
        row = resolved.get(field["key"])
        if not row:
            continue
        rng = f" [{row['range']}]" if row.get("range") else ""
        lines.append(f"- {field['label']}: {row['name']}{rng}")
        if row.get("summary"):
            lines.append(f"  {row['summary']}")
    lines.append(
        "Use as NPC bonds, complications, or emotional stakes for THIS game's setting — "
        "adapt CoC chapter language to the active system; do not force every detail into "
        "the opening scene."
    )
    lines.append("")
    return lines


def apply_romance_to_story(
    built: dict[str, Any],
    form_get=None,
) -> dict[str, Any]:
    """Inject ROMANCE block into text / gm_prompt / prompt when any field is set."""
    if form_get is None:
        resolved = {}
    else:
        resolved = resolve_from_form(form_get)
    block = format_romance_prompt_block(resolved)
    if not block:
        if "romance" not in built:
            built["romance"] = None
        return built
    chunk = "\n".join(block).rstrip() + "\n"
    marker = "ROMANCE (optional seed"
    for key in ("text", "gm_prompt", "prompt"):
        val = built.get(key)
        if not isinstance(val, str) or not val.strip():
            continue
        if marker in val:
            continue
        society = "SOCIETY / GROUP (optional seed"
        voice = "=== TABLE VOICE (EVERY GAME) ==="
        if society in val:
            built[key] = val.replace(society, chunk + "\n" + society, 1)
        elif voice in val:
            built[key] = val.replace(voice, chunk + "\n" + voice, 1)
        else:
            built[key] = val.rstrip() + "\n\n" + chunk
    built["romance"] = {
        key: {"id": row["id"], "name": row["name"], "range": row.get("range") or ""}
        for key, row in resolved.items()
    }
    return built
