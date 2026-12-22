"""Society / Group catalog for Story Generators — shared across every game.

Secret societies (Golden Dawn, Freemasons, Royal Society, cartels, etc.) are
available in every Stories dropdown as optional faction seeds. They are not
rules packets: weave them as contacts / pressure only. Game mechanics still
come only from that game's own rules.
"""

from __future__ import annotations

import random
from typing import Any

# Full catalog for every game (shared Story Generator dropdown).
SHARED_SOCIETY_GROUPS: list[str] = [
    "Mythic Britain & Ireland",
    "Esoteric Orders & Occult Fraternities",
    "Modern Colombia — Armed Groups & Cartels",
    "Mexico — Cartels & Criminal Networks",
    "Colombia Historical — Revolutionary / Literary",
    "Colombia Historical — Freemasonry / State-Building",
    "Colombia Historical — Right-Wing / Military Dark Networks",
]

# Kept for call-site compatibility; every known game gets the full shared list.
GAME_SOCIETY_GROUPS: dict[str, list[str]] = {}

# ---------------------------------------------------------------------------
# Catalog — Title Case labels; rich GM-facing summaries
# ---------------------------------------------------------------------------

SOCIETIES: list[dict[str, Any]] = [
    # --- Mythic Britain & Ireland (Vaesen gazetteer; available for any country) ---
    {
        "id": "royal_society",
        "name": "The Royal Society",
        "group": "Mythic Britain & Ireland",
        "summary": (
            "Founded 1660 for Improving Natural Knowledge — fellowships (FRS) mark "
            "scientists of repute (Newton, Darwin, Faraday). Historically aloof from the "
            "supernatural; in Mythic Britain a few Fellows with the Sight may be trying to "
            "legitimize scientific study of such matters."
        ),
    },
    {
        "id": "freemasons",
        "name": "The Freemasons",
        "group": "Mythic Britain & Ireland",
        "summary": (
            "English Freemasonry from at least 1717; claim descent from the builders of "
            "Solomon's Temple. Secret initiations; some say they guard magical secrets. "
            "Lodges open across the islands as mutual support for businessmen and leaders — "
            "whether leaders hold occult power is for the GM."
        ),
    },
    {
        "id": "ghost_club",
        "name": "The Ghost Club",
        "group": "Mythic Britain & Ireland",
        "summary": (
            "Said to be the oldest organization devoted to hauntings and supernatural study. "
            "Members have included Dickens and Conan Doyle. Debunks fraudulent mediums yet "
            "believes in real supernatural beings. No HQ — members hire London restaurant rooms."
        ),
    },
    {
        "id": "spiritualist_alliance",
        "name": "British National Spiritualist Alliance",
        "group": "Mythic Britain & Ireland",
        "summary": (
            "Founded Liverpool 1874; HQ moved to London 1875. Over 400 members studying "
            "mediums and ghostly materializations; exposes frauds while seeking how mediumship works."
        ),
    },
    {
        "id": "spr",
        "name": "Society for Psychical Research",
        "group": "Mythic Britain & Ireland",
        "summary": (
            "Newer than the Ghost Club; skeptics and believers. HQ in a South Kensington house; "
            "members access Cambridge University Library. Publishes books on hauntings under its auspices."
        ),
    },
    {
        "id": "golden_dawn",
        "name": "Hermetic Order of the Golden Dawn",
        "group": "Mythic Britain & Ireland",
        "summary": (
            "Secret occult society focused on practical magic (c. 1887–1903), torn by schisms. "
            "Structure inspired by Freemasonry; admits women equally with men."
        ),
    },
    # --- Modern Colombian (armed groups / cartels) ---
    {
        "id": "farc",
        "name": "FARC",
        "group": "Modern Colombia — Armed Groups & Cartels",
        "summary": (
            "Fuerzas Armadas Revolucionarias de Colombia — Marxist–Leninist guerrilla army "
            "(founded 1964 from Liberal rural self-defense). Controlled large rural territories, "
            "taxed coca, ran kidnappings and ambushes, and fought the state and right-wing "
            "paramilitaries for decades. The 2016 peace accord demobilized the main bloc; "
            "dissident FARC fronts still operate. GM use: rural checkpoints, jungle camps, "
            "ideological cadres, forced recruitment, and the long shadow of war on villages."
        ),
    },
    {
        "id": "medellin_cartel",
        "name": "Medellín Cartel",
        "group": "Modern Colombia — Armed Groups & Cartels",
        "summary": (
            "Pablo Escobar's Medellín network — extreme violence, bombings, and plata o plomo "
            "politics that terrorized Colombia in the 1980s–early 1990s. Controlled cocaine "
            "pipelines into Miami and beyond; corrupted police, judges, and politicians. "
            "GM use: sicarios, safe houses in Medellín comunas, lavish estates, DEA heat, "
            "and civilian terror as leverage."
        ),
    },
    {
        "id": "eln",
        "name": "ELN (National Liberation Army)",
        "group": "Modern Colombia — Armed Groups & Cartels",
        "summary": (
            "Ejército de Liberación Nacional — Cuba-inspired guerrilla force with strong "
            "liberation-theology roots among some cadres. Specializes in pipeline bombings, "
            "extortion of oil and mining firms, and rural presence in border departments "
            "(Catatumbo, Arauca, Chocó). Still active after FARC demobilization. GM use: "
            "sabotage of infrastructure, mountain camps, and uneasy local 'governance'."
        ),
    },
    {
        "id": "gulf_clan",
        "name": "The Gulf Clan (Clan Del Golfo)",
        "group": "Modern Colombia — Armed Groups & Cartels",
        "summary": (
            "Clan del Golfo (also Autodefensas Gaitanistas de Colombia) — Colombia's largest "
            "neo-paramilitary / drug-trafficking organization after the AUC demobilization. "
            "Controls Urabá and Caribbean corridor routes; mixes cartel logistics with "
            "paramilitary intimidation. GM use: port and highway control, forced displacement, "
            "and wars with rivals or residual guerrillas for smuggling corridors."
        ),
    },
    # --- Mexico — major cartels ---
    {
        "id": "sinaloa_cartel",
        "name": "Sinaloa Cartel",
        "group": "Mexico — Cartels & Criminal Networks",
        "summary": (
            "One of the most powerful and globally active cartels, operating across numerous "
            "Mexican states and international corridors. Known for sophisticated logistics, "
            "corruption networks, and factional internal wars as much as external rivals. "
            "GM use: plazas, tunnels, coastal and air routes, and the tension between old "
            "plaza bosses and younger violent cells."
        ),
    },
    {
        "id": "cjng",
        "name": "Jalisco New Generation Cartel (CJNG)",
        "group": "Mexico — Cartels & Criminal Networks",
        "summary": (
            "A major rival to Sinaloa with a heavy nationwide footprint. Rapid expansion, "
            "militarized tactics, drone and IED use in some theaters, and aggressive plaza "
            "takeovers. GM use: sudden territorial seizures, propaganda videos, and "
            "high-intensity clashes with federal forces or rival cells."
        ),
    },
    {
        "id": "gulf_cartel",
        "name": "Gulf Cartel",
        "group": "Mexico — Cartels & Criminal Networks",
        "summary": (
            "Historic northeastern trafficking organization based in Tamaulipas / Matamoros "
            "corridor. Once dominant on the Gulf coast; now fractured into competing factions "
            "after wars with Los Zetas and internal splits. GM use: border plazas, port cities, "
            "and legacy patronage networks under constant challenge."
        ),
    },
    {
        "id": "la_familia_michoacana",
        "name": "La Familia Michoacana",
        "group": "Mexico — Cartels & Criminal Networks",
        "summary": (
            "Michoacán-rooted organization that mixed methamphetamine trafficking with a "
            "pseudo-religious / 'community justice' ideology. Spawned and fought Knights "
            "Templar and other regional successors. GM use: rural strongholds, moralizing "
            "propaganda, and feuds with CJNG and local self-defense groups."
        ),
    },
    {
        "id": "cartel_del_noreste",
        "name": "Cártel Del Noreste",
        "group": "Mexico — Cartels & Criminal Networks",
        "summary": (
            "Northeastern successor network often traced to Zeta lineages in Nuevo León / "
            "Tamaulipas. Emphasizes violent plaza control and kidnapping. GM use: industrial "
            "north cities, highway blockades, and generational Zeta splinter politics."
        ),
    },
    {
        "id": "los_zetas",
        "name": "Los Zetas",
        "group": "Mexico — Cartels & Criminal Networks",
        "summary": (
            "Former Gulf Cartel enforcers turned independent — infamous for military-trained "
            "brutality, mass graves, and terror tactics that remade northeastern Mexico. "
            "Largely fragmented; splinters persist. GM use: special-forces aesthetics, "
            "extreme intimidation, and the vacuum left when command structures shatter."
        ),
    },
    {
        "id": "zetas_vieja_escuela",
        "name": "Zetas Vieja Escuela",
        "group": "Mexico — Cartels & Criminal Networks",
        "summary": (
            "A Los Zetas splinter faction claiming the 'old school' lineage after the parent "
            "group's collapse. Competes with Cártel del Noreste and other remnants for "
            "northeastern plazas. GM use: identity politics of a fractured army — loyalty "
            "oaths, revenge hits, and disputed inheritance of Zeta routes."
        ),
    },
    {
        "id": "santa_rosa_de_lima",
        "name": "Santa Rosa De Lima",
        "group": "Mexico — Cartels & Criminal Networks",
        "summary": (
            "Guanajuato-centered group tied to fuel theft (huachicol) as much as drug plazas. "
            "Clashed violently with CJNG over pipelines and refinery corridors. GM use: "
            "illegal taps, burned tankers, and rural cells defending stolen-fuel economies."
        ),
    },
    {
        "id": "carteles_unidos",
        "name": "Cárteles Unidos",
        "group": "Mexico — Cartels & Criminal Networks",
        "summary": (
            "Alliance umbrella of Michoacán / Guerrero-area groups formed to resist CJNG "
            "expansion — often including Familia-linked and local plaza factions. Fluid "
            "membership. GM use: uneasy coalitions, temporary truces, and multi-faction "
            "wars that redraw who 'owns' a mountain or highway overnight."
        ),
    },
    # --- Colombian historical secret societies ---
    {
        "id": "narino_literary_circle",
        "name": "Antonio Nariño's Clandestine Literary Circle",
        "group": "Colombia Historical — Revolutionary / Literary",
        "summary": (
            "Late 18th-century Bogotá circle around Antonio Nariño that circulated banned "
            "European texts and translated the French Declaration of the Rights of Man and "
            "of the Citizen into Spanish. Colonial authorities treated the print and reading "
            "network as sedition; Nariño was arrested and exiled. GM use: secret presses, "
            "smuggled pamphlets, salon informants, and Enlightenment ideas as contraband."
        ),
    },
    {
        "id": "fraternidad_bogotana",
        "name": "Fraternidad Bogotana No. 1",
        "group": "Colombia Historical — Freemasonry / State-Building",
        "summary": (
            "Masonic lodge associated with the early republic (~1823) and figures in "
            "Francisco de Paula Santander's orbit. Lodge growth rode independence politics: "
            "secular laws, freedom of worship, and public education as reform banners. "
            "GM use: lodge patronage, republican factions, and ritual brotherhood as a "
            "parallel power to church and army."
        ),
    },
    {
        "id": "orden_de_colombia",
        "name": "Orden De Colombia / Orden Redentora Y Gloriosa De Colombia",
        "group": "Colombia Historical — Freemasonry / State-Building",
        "summary": (
            "Controversial Mosquera-era order (Orden de Colombia / Orden Redentora y Gloriosa "
            "de Colombia) that blurred state honor, liberal reform, and Masonic-adjacent "
            "prestige. Opponents painted it as a clandestine engine of power. GM use: "
            "decorations as leverage, court intrigue, and accusations that reform is a cabal."
        ),
    },
    {
        "id": "papal_conservative_backlash",
        "name": "Papal / Conservative Backlash & Clandestine Lodges",
        "group": "Colombia Historical — Freemasonry / State-Building",
        "summary": (
            "After Bolívar's 1828 measures against secret societies and later Conservative "
            "ascendancy (including Núñez-era pressure from 1887), many lodges went underground. "
            "Papal and clerical hostility framed Freemasonry as a threat to faith and order. "
            "GM use: raided lodge rooms, coded membership rolls, and Catholic–liberal culture war."
        ),
    },
    {
        "id": "aaa_triple_a",
        "name": "American Anti-Communist Alliance (AAA / Triple A)",
        "group": "Colombia Historical — Right-Wing / Military Dark Networks",
        "summary": (
            "1978–79 death-squad network (Alianza Americana Anticomunista / Triple A) linked "
            "in reporting and testimony to BINCI (Brigada de Institutos Militares) fronts and "
            "anti-left terror. Targeted students, unionists, and suspected subversives. "
            "GM use: anonymous threats, disappearances, military intelligence cut-outs, and "
            "plausible deniability between uniformed command and deniable killers."
        ),
    },
    {
        "id": "mas",
        "name": "Muerte A Secuestradores (MAS)",
        "group": "Colombia Historical — Right-Wing / Military Dark Networks",
        "summary": (
            "Late 1981 paramilitary alliance — Medellín Cartel money and logistics, cattle "
            "ranchers, and military/police collaborators — formed to answer guerrilla "
            "kidnappings with extermination. A template for later AUC-style structures. "
            "GM use: death lists, rural massacres framed as 'security,' and the marriage of "
            "narco capital to counterinsurgent violence."
        ),
    },
    # --- Esoteric orders & occult fraternities (shared Story seed) ---
    {
        "id": "knights_templar",
        "name": "Knights Templar",
        "group": "Esoteric Orders & Occult Fraternities",
        "summary": (
            "Medieval military-monastic order (Poor Fellow-Soldiers of Christ and of the "
            "Temple of Solomon), suppressed in the early 14th century; later revived in "
            "legend and as a Masonic chivalric body. GM use: relics, sealed vaults, "
            "crusader ghosts, banking ledgers, and modern Templar lodges claiming the mantle."
        ),
    },
    {
        "id": "scottish_rite",
        "name": "Scottish Rite",
        "group": "Esoteric Orders & Occult Fraternities",
        "summary": (
            "Appendant Masonic system of higher degrees (often 4°–33°) teaching moral "
            "allegory through staged ritual drama. GM use: degree theaters, sealed vault "
            "meetings, continental networks of influence, and rivalries between Rite "
            "bodies over jurisdiction and 'true' teaching."
        ),
    },
    {
        "id": "royal_arch",
        "name": "Royal Arch",
        "group": "Esoteric Orders & Occult Fraternities",
        "summary": (
            "Capstone of Craft Freemasonry in many jurisdictions — the Holy Royal Arch "
            "completes the Master Mason narrative with the recovery of a lost word. "
            "GM use: chapter rooms, keystone symbolism, excavated crypts, and secrets "
            "said to lie under the Temple's ruins."
        ),
    },
    {
        "id": "cryptic_council",
        "name": "Cryptic Council",
        "group": "Esoteric Orders & Occult Fraternities",
        "summary": (
            "Cryptic Masonry (Councils of Royal & Select Masters) — degrees focused on "
            "the secret vault and preservation of Temple knowledge before the Royal Arch "
            "discovery. GM use: underground vaults, guardians of unfinished work, and "
            "rival claimants to what was buried beneath Jerusalem."
        ),
    },
    {
        "id": "societas_rosicruciana",
        "name": "Societas Rosicruciana",
        "group": "Esoteric Orders & Occult Fraternities",
        "summary": (
            "Christian Rosicrucian colleges open to Master Masons (SRIA, SRICF, and kin). "
            "Study of occult philosophy, alchemy, and Cabala behind closed doors. "
            "GM use: collegiate grades, Latin papers, and bridges between lodge Masonry "
            "and ceremonial magic circles."
        ),
    },
    {
        "id": "memphis_misraim",
        "name": "Rite of Memphis-Misraïm",
        "group": "Esoteric Orders & Occult Fraternities",
        "summary": (
            "Egyptian-tinged Masonic rite with a tall ladder of degrees, often linked to "
            "esoteric and 'irregular' Masonry. GM use: Egyptian symbolism, competing "
            "grand hierarchies, and occultists who collect degrees like keys."
        ),
    },
    {
        "id": "oto",
        "name": "Ordo Templi Orientis (O.T.O.)",
        "group": "Esoteric Orders & Occult Fraternities",
        "summary": (
            "Initiatory order associated with Aleister Crowley and Thelema; degrees mix "
            "Masonic-style structure with sexual mysticism and the Law of Thelema. "
            "GM use: Gnostic Masses, degree politics, rival O.T.O. claimants, and "
            "manuscripts that should not leave the temple."
        ),
    },
    {
        "id": "argentum_astrum",
        "name": "Argenteum Astrum (A∴A∴)",
        "group": "Esoteric Orders & Occult Fraternities",
        "summary": (
            "Crowley's A∴A∴ (Argenteum Astrum / Astrum Argenteum) — a graded magical "
            "order emphasizing individual attainment and published curricula (libri). "
            "GM use: probationers, grade ordeals, astral diaries, and teachers who "
            "appear only through letters and ordeals."
        ),
    },
    {
        "id": "temple_of_set",
        "name": "The Temple of Set",
        "group": "Esoteric Orders & Occult Fraternities",
        "summary": (
            "Left-hand path initiatory temple founded by Michael Aquino after leaving "
            "the Church of Satan; Setian philosophy of isolate selfhood and black magic. "
            "GM use: Setian pylon work, scholarly occult research, and cold rivalries "
            "with LaVeyan and other left-hand groups."
        ),
    },
    {
        "id": "church_of_satan",
        "name": "The Church of Satan",
        "group": "Esoteric Orders & Occult Fraternities",
        "summary": (
            "Founded by Anton LaVey (1966) — atheistic Satanism as ritual psychodrama, "
            "indulgence, and theater of the blasphemous. GM use: Black Houses, media "
            "panic, grotto politics, and magic framed as applied psychology."
        ),
    },
    {
        "id": "martinist_order",
        "name": "The Martinist Order",
        "group": "Esoteric Orders & Occult Fraternities",
        "summary": (
            "Christian esoteric lineage from Louis-Claude de Saint-Martin and Papus — "
            "unknown superiors, reconciling mysticism, and silk-masked initiations. "
            "GM use: Parisian salons, Martinist lodges abroad, and quiet Christian "
            "occultists who refuse both church and materialist science."
        ),
    },
    {
        "id": "skull_and_bones_322",
        "name": "Skull and Bones (Order 322)",
        "group": "Esoteric Orders & Occult Fraternities",
        "summary": (
            "Yale senior society (Order 322) famous for secrecy, the Tomb on High Street, "
            "and alumni networks in power. GM use: locked tombs, stolen relics, "
            "patrician blackmail files, and conspiracy heat that may or may not be true."
        ),
    },
    {
        "id": "servants_of_the_light",
        "name": "Servants of the Light (SOL)",
        "group": "Esoteric Orders & Occult Fraternities",
        "summary": (
            "Western mystery school in the Dion Fortune / Qabalistic tradition (founded "
            "by W.E. Butler). Correspondence grades and supervised magical training. "
            "GM use: sober occult tutors, Tree of Life diagrams, and students who "
            "stumble into real power mid-course."
        ),
    },
    {
        "id": "fraternitas_saturni",
        "name": "Fraternitas Saturni (Brotherhood of Saturn)",
        "group": "Esoteric Orders & Occult Fraternities",
        "summary": (
            "German magical order (Gregor A. Gregorius and successors) working Saturnian "
            "and Thelemic currents with lodge ritual and sex-magical grades. GM use: "
            "Weimar-to-modern lodge rooms, Saturn seals, and harsh initiatory discipline."
        ),
    },
    {
        "id": "society_of_the_inner_light",
        "name": "The Society of the Inner Light",
        "group": "Esoteric Orders & Occult Fraternities",
        "summary": (
            "Dion Fortune's fraternity — Christian Qabalah, psychic hygiene, and "
            "inner-plane contacts after her break with the Hermetic Order milieu. "
            "GM use: Glastonbury dreams, wardings against psychic attack, and "
            "students who meet the Masters whether they meant to or not."
        ),
    },
    {
        "id": "amorc",
        "name": "AMORC (Ancient Mystical Order Rosae Crucis)",
        "group": "Esoteric Orders & Occult Fraternities",
        "summary": (
            "International Rosicrucian order founded by H. Spencer Lewis — home study "
            "monographs, Egyptian temple aesthetics, and public museums. GM use: "
            "Rosicrucian Park, degree monographs in locked cabinets, and tourists "
            "who wander into something older than the brochure."
        ),
    },
    {
        "id": "rosicrucian_fellowship",
        "name": "The Rosicrucian Fellowship",
        "group": "Esoteric Orders & Occult Fraternities",
        "summary": (
            "Max Heindel's Christian Rosicrucian school (Oceanside) — astrology, "
            "invisible helpers, and The Rosicrucian Cosmo-Conception. GM use: healing "
            "temples, natal charts as clues, and etheric entities mistaken for ghosts."
        ),
    },
    {
        "id": "bota",
        "name": "Builders of the Adytum (B.O.T.A.)",
        "group": "Esoteric Orders & Occult Fraternities",
        "summary": (
            "Paul Foster Case's mystery school — Tarot, Qabalah, and color-tone "
            "correspondences taught by correspondence. GM use: hand-colored Tarot "
            "keys, adytum meditation cells, and a deck that answers too clearly."
        ),
    },
    {
        "id": "dragon_rouge",
        "name": "Dragon Rouge (Ordo Draconis et Atri Adamantis)",
        "group": "Esoteric Orders & Occult Fraternities",
        "summary": (
            "Swedish-founded left-hand path order working Draconian / qliphothic "
            "initiations and dark magic praxis. GM use: nightside Tree work, "
            "dragon symbolism, and initiates who treat the abyss as a curriculum."
        ),
    },
    {
        "id": "typhonian_order",
        "name": "The Typhonian Order",
        "group": "Esoteric Orders & Occult Fraternities",
        "summary": (
            "Kenneth Grant's Typhonian current — Thelema filtered through surrealism, "
            "Nightside of Eden, and contact with non-human intelligences. GM use: "
            "dream-working, alien glyphs, and books that rewrite themselves between readings."
        ),
    },
    {
        "id": "temple_of_the_black_light",
        "name": "The Temple of the Black Light (Current 218)",
        "group": "Esoteric Orders & Occult Fraternities",
        "summary": (
            "Anti-cosmic / Chaos-Gnostic current (Current 218) associated with the "
            "Temple of the Black Light and related writings — black flame against "
            "creation. GM use: forbidden grimoires, anti-cosmic cells, and cultists "
            "who want the world unmade rather than ruled."
        ),
    },
    {
        "id": "temple_of_ascending_flame",
        "name": "The Temple of Ascending Flame",
        "group": "Esoteric Orders & Occult Fraternities",
        "summary": (
            "Modern Draconian / Luciferian working group known for open projects and "
            "ascending-flame initiations toward the Black Flame. GM use: online "
            "working circles that become too real, Luciferian rites, and shared "
            "visions that leave scars."
        ),
    },
    {
        "id": "order_of_nine_angles",
        "name": "The Order of Nine Angles (O9A)",
        "group": "Esoteric Orders & Occult Fraternities",
        "summary": (
            "Clandestine Left-Hand Path network associated with the Order of Nine "
            "Angles — insight roles, aeonic myth, and extreme initiatory praxis. "
            "GM use: only as a dark antagonist seed (isolated cells, coded tracts, "
            "and violence dressed as initiation); never as a player power fantasy."
        ),
    },
]

SOCIETIES_BY_ID: dict[str, dict[str, Any]] = {s["id"]: s for s in SOCIETIES}

# Stable optgroup order for dropdowns
GROUP_ORDER: list[str] = [
    "Mythic Britain & Ireland",
    "Esoteric Orders & Occult Fraternities",
    "Modern Colombia — Armed Groups & Cartels",
    "Mexico — Cartels & Criminal Networks",
    "Colombia Historical — Revolutionary / Literary",
    "Colombia Historical — Freemasonry / State-Building",
    "Colombia Historical — Right-Wing / Military Dark Networks",
]


def _normalize_game(game: str | None) -> str:
    return (game or "").strip()


def allowed_group_labels(game: str | None = None) -> list[str]:
    """Society group labels for Story Generators (full shared catalog)."""
    _ = game  # shared across every game
    return list(SHARED_SOCIETY_GROUPS)


def societies_for_game(game: str | None = None) -> list[dict[str, Any]]:
    """Full shared catalog for every game."""
    _ = game
    allowed = set(SHARED_SOCIETY_GROUPS)
    return [s for s in SOCIETIES if (s.get("group") or "") in allowed]


def public_catalog(game: str | None = None) -> dict[str, Any]:
    """UI payload: grouped options + full rows for the detail panel."""
    pool = societies_for_game(game)
    by_group: dict[str, list[dict[str, str]]] = {g: [] for g in GROUP_ORDER}
    for s in pool:
        g = s.get("group") or "Other"
        by_group.setdefault(g, []).append(
            {"id": s["id"], "name": s["name"], "summary": s["summary"]}
        )
    groups: list[dict[str, Any]] = []
    seen: set[str] = set()
    for label in GROUP_ORDER:
        rows = by_group.get(label) or []
        if rows:
            groups.append({"label": label, "societies": rows})
            seen.add(label)
    for label, rows in by_group.items():
        if label not in seen and rows:
            groups.append({"label": label, "societies": rows})
    return {
        "game": _normalize_game(game) or None,
        "groups": groups,
        "by_id": {
            s["id"]: {"id": s["id"], "name": s["name"], "group": s["group"], "summary": s["summary"]}
            for s in pool
        },
        "ids": [s["id"] for s in pool],
    }


def resolve_society(val: str | None, game: str | None = None) -> dict[str, Any] | None:
    """Resolve form value from the shared society catalog."""
    if val in ("", "__NONE__", None):
        return None
    pool = societies_for_game(game)
    if not pool:
        return None
    if val == "__RANDOM__":
        return random.choice(pool)
    row = SOCIETIES_BY_ID.get(val)
    if not row or row["id"] not in {s["id"] for s in pool}:
        return None
    return row


def format_society_prompt_block(row: dict[str, Any] | None) -> list[str]:
    """Lines to weave into a GM prompt when a society is selected."""
    if not row:
        return []
    return [
        "SOCIETY / GROUP (optional seed — weave in, do not dump lore):",
        f"- {row['name']}" + (f" [{row['group']}]" if row.get("group") else ""),
        f"  {row['summary']}",
        "Use as contacts, patrons, antagonists, rumors, or faction pressure for THIS game's "
        "setting — never force the whole history into the opening scene, and do not switch "
        "to another game's rules because of this society seed.",
        "",
    ]


def apply_society_to_story(
    built: dict[str, Any],
    society_val: str | None,
    game: str | None = None,
) -> dict[str, Any]:
    """Inject society block into text / gm_prompt / prompt (shared catalog)."""
    game_name = game if game is not None else built.get("game")
    row = resolve_society(society_val, game=game_name)
    block = format_society_prompt_block(row)
    if not block:
        if "society" not in built:
            built["society"] = None
        return built
    chunk = "\n".join(block).rstrip() + "\n"
    marker = "SOCIETY / GROUP (optional seed"
    for key in ("text", "gm_prompt", "prompt"):
        val = built.get(key)
        if not isinstance(val, str) or not val.strip():
            continue
        if marker in val:
            continue
        # Place before standing table voice if present; else append.
        voice = "=== TABLE VOICE (EVERY GAME) ==="
        if voice in val:
            built[key] = val.replace(voice, chunk + "\n" + voice, 1)
        else:
            built[key] = val.rstrip() + "\n\n" + chunk
    built["society"] = {"id": row["id"], "name": row["name"], "group": row.get("group")}
    return built
