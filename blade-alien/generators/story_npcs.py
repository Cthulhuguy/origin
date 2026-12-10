"""Story Generator Party NPC dropdowns — 3 team-companion slots per game.

Each Stories form can include npc_class_1 / npc_class_2 / npc_class_3 selects
(None / Random / player classes from that game's Character Generator). These
are party / team companions, not hostile monsters. When Generate GM Prompt
runs, finalize_story calls apply_story_npcs_to_story which rolls full sheets
via the same generate() helpers Characters uses and injects numbered NPC
blocks telling the GM they are part of the player's group and GM-controlled.
"""

from __future__ import annotations

import random
from typing import Any, Callable

from generators.roster_prompt import (
    as_sheet,
    blade_runner_roster_block,
    call_of_cthulhu_roster_block,
    cy_borg_roster_block,
    delta_green_roster_block,
    dragonbane_roster_block,
    format_skills_inline,
    miami86_roster_block,
    pirate_borg_roster_block,
    sheet_get,
    walking_dead_roster_block,
)

NPC_FIELD_KEYS = ("npc_class_1", "npc_class_2", "npc_class_3")
NPC_MARKER = "PARTY NPCS (team companions in the player's group"
RIVAL_FIELD_KEYS = ("rival_1", "rival_2", "rival_3")
RIVAL_MARKER = "RIVALS (antagonist competitors — NOT party companions"
# Stories form value for a Characters-page roster pick (Party NPC / Rival slots).
SAVED_CHAR_PREFIX = "char:"


def is_saved_char_token(raw: str | None) -> bool:
    return str(raw or "").strip().lower().startswith(SAVED_CHAR_PREFIX)


def _is_shared_npc_token(raw: str | None) -> bool:
    from generators.shared_npcs import is_shared_token

    return is_shared_token(raw)


# Back-compat alias used by older call sites / mental model (Dewey was first).
def _is_dewey_token(raw: str | None) -> bool:
    return _is_shared_npc_token(raw)


def _shared_npc_pack(raw: str | None, game_key: str = "") -> dict[str, Any]:
    from generators.shared_npcs import ensure_shared_notes, generate as gen_shared

    return ensure_shared_notes(gen_shared(game_key, raw=raw)) or gen_shared(game_key, raw=raw)


def _dewey_pack(game_key: str = "") -> dict[str, Any]:
    return _shared_npc_pack("shared:Dewey", game_key)


def _shared_npc_option_group() -> dict[str, Any]:
    """Cross-game Real Life NPCs optgroup (Dewey, Anton, Martin, Ana, Michael, Jose)."""
    from generators.shared_npcs import catalog_options

    return {
        "label": "Real Life NPCs (every game)",
        "options": catalog_options(),
    }


def parse_saved_char_id(raw: str | None) -> int | None:
    """Parse ``char:<id>`` into an int character id, or None."""
    val = str(raw or "").strip()
    if not is_saved_char_token(val):
        return None
    tail = val.split(":", 1)[1].strip()
    try:
        return int(tail)
    except (TypeError, ValueError):
        return None


def pack_from_roster_row(row: Any, *, game_key: str = "") -> dict[str, Any]:
    """Build a Party NPC pack from a Characters-table row (made / saved sheet)."""
    sheet = as_sheet(row["sheet"] if hasattr(row, "keys") else getattr(row, "sheet", {}))
    name = (row["name"] if hasattr(row, "keys") else getattr(row, "name", None)) or "Companion"
    career = (row["career"] if hasattr(row, "keys") else getattr(row, "career", None)) or "Champion"
    notes = (row["notes"] if hasattr(row, "keys") else getattr(row, "notes", None)) or ""
    health = row["health"] if hasattr(row, "keys") else getattr(row, "health", None)
    stress = row["stress"] if hasattr(row, "keys") else getattr(row, "stress", None)
    cid = row["id"] if hasattr(row, "keys") else getattr(row, "id", None)
    portrait = None
    if hasattr(row, "keys"):
        try:
            portrait = row["portrait"]
        except Exception:
            portrait = None
    else:
        portrait = getattr(row, "portrait", None)
    pack: dict[str, Any] = {
        "name": str(name).strip() or "Companion",
        "game": game_key or "Twilight Sword",
        "char_type": "NPC",
        "career": str(career).strip() or "Champion",
        "health": health,
        "stress": stress,
        "notes": str(notes or ""),
        "sheet": sheet,
        "class_choice": f"Made Character #{cid}" if cid is not None else "Made Character",
        "from_roster": True,
        "roster_id": cid,
    }
    if portrait:
        pack["portrait"] = portrait
    return pack


def _mb_classes() -> list[str]:
    from generators.mork_borg import CLASSES

    return list(CLASSES.keys())


def _md_classes() -> list[str]:
    from generators.mork_dod import CLASSES

    return list(CLASSES.keys())


def _pb_classes() -> list[str]:
    from generators.pirate_borg import CLASSES

    return list(CLASSES.keys())


def _cy_classes() -> list[str]:
    from generators.cy_borg import CLASSES

    return list(CLASSES.keys())


def _corp_borg_npc_ids() -> list[str]:
    from generators.corp_borg_npcs import NPC_IDS

    return list(NPC_IDS)


def _alien_careers() -> list[str]:
    from generators.alien import CAREERS

    return list(CAREERS.keys())


def _mothership_classes() -> list[str]:
    from generators.mothership_chargen import CLASS_NAMES

    return list(CLASS_NAMES)


def _br_archetypes() -> list[str]:
    from generators.blade_runner import ARCHETYPES

    return list(ARCHETYPES.keys())


def _coc_occupations() -> list[str]:
    from generators.call_of_cthulhu import OCCUPATIONS

    return list(OCCUPATIONS.keys())


def _dg_professions() -> list[str]:
    from generators.delta_green import PROFESSIONS

    return list(PROFESSIONS.keys())


def _db_professions() -> list[str]:
    from generators.dragonbane import PROFESSIONS

    return list(PROFESSIONS.keys())


def _fs_backgrounds() -> list[str]:
    from generators.frontier_scum import BACKGROUNDS

    return [v["name"] for _, v in sorted(BACKGROUNDS.items())]


def _gotham_profiles() -> list[str]:
    from generators.gotham import form_catalog

    return list(form_catalog().get("profiles") or [])


def _hs_forms() -> list[str]:
    from generators.hellspawn import FORMS

    return list(FORMS.keys())


def _ko_classes() -> list[str]:
    from generators.kokotona import CLASSES

    return list(CLASSES.keys())


def _kult_archetypes() -> list[str]:
    from generators.kult import ARCHETYPES

    return list(ARCHETYPES.keys())


def _marvel_occupations() -> list[str]:
    from generators.marvel import OCCUPATIONS

    return list(OCCUPATIONS.keys())


def _m86_backgrounds() -> list[str]:
    from generators.miami86 import form_catalog

    return list(form_catalog().get("backgrounds") or [])


def _pk_backgrounds() -> list[str]:
    from generators.psycho_killa import BACKGROUNDS

    return list(BACKGROUNDS.keys())


def _ronin_classes() -> list[str]:
    from generators.ronin import CLASSES

    return list(CLASSES.keys())


def _cd_specializations() -> list[str]:
    from generators.cthulhu_dreamt import SPECIALTIES

    return list(SPECIALTIES.keys())


def _tb_classes() -> list[str]:
    from generators.torque_borg import CLASSES

    return list(CLASSES)


def _ts_champions() -> list[str]:
    """Flat fallback list for Twilight Sword Party NPC slots (starters + companions)."""
    from generators.twilight_sword import companion_pregen_options, pregen_options

    return [p["label"] for p in pregen_options()] + [
        p["label"] for p in companion_pregen_options()
    ]


def _vaesen_archetypes() -> list[str]:
    from generators.vaesen import ARCHETYPES

    return sorted(ARCHETYPES.keys())


def _twd_archetypes() -> list[str]:
    from generators.walking_dead import ARCHETYPES

    return list(ARCHETYPES.keys())


def _rotld_classes() -> list[str]:
    from generators.rotld import CLASSES

    return list(CLASSES.keys())


def _yokai_species() -> list[str]:
    from generators.yokai import species_names

    return species_names()


def _wh_adaptations() -> list[str]:
    """Island of WeirdHope sea Adaptations (Eco-Mofos uses HP-band classes via same GAME)."""
    from generators.islands_of_weirdhope import ADAPTATIONS

    return [v["name"] for _, v in sorted(ADAPTATIONS.items(), key=lambda kv: int(kv[0]))]


def _gen_mb(choice: str) -> dict[str, Any]:
    from generators.mork_borg import generate

    return generate(class_name=choice, char_type="NPC")


def _gen_md(choice: str) -> dict[str, Any]:
    from generators.mork_dod import generate

    return generate(class_name=choice, char_type="NPC")


def _gen_pb(choice: str) -> dict[str, Any]:
    from generators.pirate_borg import generate

    return generate(class_name=choice, char_type="NPC")


def _gen_cy(choice: str) -> dict[str, Any]:
    from generators.cy_borg import generate

    return generate(class_name=choice, char_type="NPC")


def _gen_corp_borg(choice: str) -> dict[str, Any]:
    from generators.corp_borg_npcs import generate

    return generate(class_name=choice, char_type="NPC")


def _corp_borg_option_groups() -> list[dict[str, Any]]:
    from generators.corp_borg_npcs import catalog_option_groups

    return catalog_option_groups()


def _gen_alien(choice: str) -> dict[str, Any]:
    from generators.alien import generate

    return generate(career_name=choice, char_type="NPC")


def _gen_mothership(choice: str) -> dict[str, Any]:
    from generators.mothership import generate

    return generate(class_name=choice, char_type="NPC", pregen_id="__NONE__")


def _gen_br(choice: str) -> dict[str, Any]:
    from generators.blade_runner import ARCHETYPES, generate

    row = ARCHETYPES.get(choice) or {}
    # Force a nature the archetype allows so Random / picks are not remapped.
    if row.get("human") and not row.get("replicant"):
        nature = "Human"
    elif row.get("replicant") and not row.get("human"):
        nature = "Replicant"
    else:
        nature = random.choice(["Human", "Replicant"])
    return generate(archetype_name=choice, nature=nature, char_type="NPC")


def _gen_coc(choice: str) -> dict[str, Any]:
    from generators.call_of_cthulhu import generate

    return generate(occupation_name=choice, char_type="NPC")


def _gen_dg(choice: str) -> dict[str, Any]:
    from generators.delta_green import generate

    return generate(profession_name=choice, char_type="NPC")


def _gen_db(choice: str) -> dict[str, Any]:
    from generators.dragonbane import generate

    return generate(profession_name=choice, char_type="NPC")


def _gen_fs(choice: str) -> dict[str, Any]:
    from generators.frontier_scum import BACKGROUNDS, generate

    by_name = {v["name"]: k for k, v in BACKGROUNDS.items()}
    bg_id = by_name.get(choice) or (choice if choice in BACKGROUNDS else None)
    return generate(background_id=bg_id, char_type="NPC")


def _gen_gotham(choice: str) -> dict[str, Any]:
    from generators.gotham import PROFILES, generate

    mode = None
    for mode_name, profiles in PROFILES.items():
        if choice in profiles:
            mode = mode_name
            break
    return generate(mode_name=mode, profile_name=choice, char_type="NPC")


def _gen_hs(choice: str) -> dict[str, Any]:
    from generators.hellspawn import generate

    return generate(form_name=choice, char_type="NPC")


def _gen_ko(choice: str) -> dict[str, Any]:
    from generators.kokotona import generate

    return generate(class_name=choice, char_type="NPC")


def _gen_kult(choice: str) -> dict[str, Any]:
    from generators.kult import generate

    return generate(archetype_name=choice, char_type="NPC")


def _gen_marvel(choice: str) -> dict[str, Any]:
    from generators.marvel import generate

    return generate(occupation_name=choice, char_type="NPC")


def _gen_m86(choice: str) -> dict[str, Any]:
    from generators.miami86 import generate

    vice = choice == "Miami Vice"
    return generate(
        background_name=None if vice else choice,
        vice_cop=vice,
        char_type="NPC",
    )


def _gen_pk(choice: str) -> dict[str, Any]:
    from generators.psycho_killa import generate

    return generate(background=choice, char_type="NPC")


def _gen_ronin(choice: str) -> dict[str, Any]:
    from generators.ronin import generate

    return generate(class_name=choice, char_type="NPC")


def _gen_cd(choice: str) -> dict[str, Any]:
    from generators.cthulhu_dreamt import generate

    return generate(specialty=choice, char_type="NPC")


def _gen_tb(choice: str) -> dict[str, Any]:
    from generators.torque_borg import generate

    return generate(class_name=choice, char_type="NPC")


def _gen_ts(choice: str) -> dict[str, Any]:
    """Party NPC from starter Champion or PregenCharacters.pdf companion sheet."""
    from generators.twilight_sword import (
        PREGEN_BY_ID,
        PREGEN_CHAMPIONS,
        generate_from_pregen,
        resolve_pregen,
    )

    raw = (choice or "").strip()
    # Labels look like "Fiora — Huma / Way of the Light" or "Alestra — Huma / …"
    built = generate_from_pregen(raw, char_type="NPC")
    if built:
        return built
    head = raw.split("—", 1)[0].split(" - ", 1)[0].strip()
    key = head.lower() or raw.lower()
    if key in PREGEN_BY_ID or resolve_pregen(key):
        built = generate_from_pregen(key, char_type="NPC")
        if built:
            return built
    for pc in PREGEN_CHAMPIONS:
        if pc["name"].lower() == key or pc["id"] == key:
            built = generate_from_pregen(pc["id"], char_type="NPC")
            if built:
                return built
    # Legacy: old Stories forms stored "Way of the …"
    if raw.startswith("Way of the "):
        from generators.twilight_sword import generate

        return generate(way_name=raw[len("Way of the ") :], char_type="NPC")
    from generators.twilight_sword import generate

    return generate(char_type="NPC")


def _gen_vaesen(choice: str) -> dict[str, Any]:
    from generators.vaesen import generate

    return generate(class_name=choice, char_type="NPC")


def _gen_twd(choice: str) -> dict[str, Any]:
    from generators.walking_dead import generate

    return generate(class_name=choice, char_type="NPC")


def _gen_rotld(choice: str) -> dict[str, Any]:
    from generators.rotld import generate

    return generate(class_name=choice, char_type="NPC")


def _gen_yokai(choice: str) -> dict[str, Any]:
    from generators.yokai import generate

    return generate(species_name=choice, char_type="NPC")


def _gen_wh(choice: str) -> dict[str, Any]:
    from generators.islands_of_weirdhope import ADAPTATIONS, generate

    adapt_id = None
    raw = (choice or "").strip()
    if raw in ADAPTATIONS:
        adapt_id = raw
    else:
        low = raw.lower()
        for code, row in ADAPTATIONS.items():
            if (row.get("name") or "").lower() == low:
                adapt_id = code
                break
    return generate(adaptation_id=adapt_id, char_type="NPC")


# game_key -> (label for dropdown, option list loader, generate(choice) -> sheet pack)
GAME_SPECS: dict[str, dict[str, Any]] = {
    "mork_borg": {
        "label": "Class",
        "options": _mb_classes,
        "generate": _gen_mb,
        "aliases": ("mörk borg", "mork borg"),
    },
    "mork_dod": {
        "label": "Class",
        "options": _md_classes,
        "generate": _gen_md,
        "aliases": ("mörk död", "mork dod", "morkdöd", "morkdod"),
    },
    "pirate_borg": {
        "label": "Class",
        "options": _pb_classes,
        "generate": _gen_pb,
        "aliases": ("pirate borg", "pirateborg"),
    },
    "cy_borg": {
        "label": "Class",
        "options": _cy_classes,
        "generate": _gen_cy,
        "aliases": ("cy_borg", "cy-borg", "cyborg", "cy borg"),
    },
    "corp_borg": {
        "label": "NPC",
        "options": _corp_borg_npc_ids,
        "generate": _gen_corp_borg,
        "aliases": (
            "corp_borg",
            "corp-borg",
            "corpborg",
            "corp borg",
            "corp-borg rpg",
        ),
    },
    "alien": {
        "label": "Career",
        "options": _alien_careers,
        "generate": _gen_alien,
        "aliases": ("alien",),
    },
    "mothership": {
        "label": "Class",
        "options": _mothership_classes,
        "generate": _gen_mothership,
        "aliases": ("mothership", "mothership rpg"),
    },
    "blade_runner": {
        "label": "Archetype",
        "options": _br_archetypes,
        "generate": _gen_br,
        "aliases": ("blade runner",),
    },
    "call_of_cthulhu": {
        "label": "Occupation",
        "options": _coc_occupations,
        "generate": _gen_coc,
        "aliases": ("call of cthulhu", "coc"),
    },
    "delta_green": {
        "label": "Profession",
        "options": _dg_professions,
        "generate": _gen_dg,
        "aliases": ("delta green",),
    },
    "dragonbane": {
        "label": "Profession",
        "options": _db_professions,
        "generate": _gen_db,
        "aliases": ("dragonbane",),
    },
    "frontier_scum": {
        "label": "Background",
        "options": _fs_backgrounds,
        "generate": _gen_fs,
        "aliases": ("frontier scum",),
    },
    "gotham": {
        "label": "Profile",
        "options": _gotham_profiles,
        "generate": _gen_gotham,
        "aliases": ("gotham rpg", "gotham"),
    },
    "hellspawn": {
        "label": "Form",
        "options": _hs_forms,
        "generate": _gen_hs,
        "aliases": ("hellspawn",),
    },
    "kokotona": {
        "label": "Class",
        "options": _ko_classes,
        "generate": _gen_ko,
        "aliases": ("kokotöna", "kokotona"),
    },
    "kult": {
        "label": "Archetype",
        "options": _kult_archetypes,
        "generate": _gen_kult,
        "aliases": ("kult: divinity lost", "kult"),
    },
    "marvel": {
        "label": "Occupation",
        "options": _marvel_occupations,
        "generate": _gen_marvel,
        "aliases": ("marvel multiverse rpg", "marvel"),
    },
    "miami86": {
        "label": "Background",
        "options": _m86_backgrounds,
        "generate": _gen_m86,
        "aliases": ("miami 86", "miami86"),
    },
    "psycho_killa": {
        "label": "Background",
        "options": _pk_backgrounds,
        "generate": _gen_pk,
        "aliases": ("psycho-killa", "psycho killa"),
    },
    "ronin": {
        "label": "Class",
        "options": _ronin_classes,
        "generate": _gen_ronin,
        "aliases": ("ronin",),
    },
    "cthulhu_dreamt": {
        "label": "Specialization",
        "options": _cd_specializations,
        "generate": _gen_cd,
        "aliases": (
            "cthulhu dreamt",
            "cthulhu dreampt",
            "cthulhudreamt",
            "cthulhudreampt",
        ),
    },
    "torque_borg": {
        "label": "Class",
        "options": _tb_classes,
        "generate": _gen_tb,
        "aliases": ("torque borg",),
    },
    "twilight_sword": {
        "label": "Champion",
        "options": _ts_champions,
        "generate": _gen_ts,
        "aliases": ("twilight sword",),
    },
    "vaesen": {
        "label": "Archetype",
        "options": _vaesen_archetypes,
        "generate": _gen_vaesen,
        "aliases": ("vaesen",),
    },
    "walking_dead": {
        "label": "Archetype",
        "options": _twd_archetypes,
        "generate": _gen_twd,
        "aliases": ("the walking dead", "walking dead"),
    },
    "rotld": {
        "label": "Class",
        "options": _rotld_classes,
        "generate": _gen_rotld,
        "aliases": (
            "return of the living dead",
            "living dead",
            "rotld",
            "return of the living dead everyday heroes",
        ),
    },
    "yokai": {
        "label": "Species",
        "options": _yokai_species,
        "generate": _gen_yokai,
        "aliases": ("yōkai", "yokai", "yōkai ttrpg", "yokai ttrpg"),
    },
    "islands_of_weirdhope": {
        "label": "Adaptation",
        "options": _wh_adaptations,
        "generate": _gen_wh,
        "aliases": (
            "island of weirdhope",
            "islands of weirdhope",
            "island of weird hope",
            "islands of weird hope",
            "weirdhope",
            "eco-mofos",
            "eco mofos",
            "ecomofos",
            "island of weirdhope / eco-mofos",
            "islands of weirdhope / eco-mofos",
        ),
    },
}


def _normalize_game(game: str | None) -> str | None:
    if not game:
        return None
    raw = str(game).strip().lower()
    if raw in GAME_SPECS:
        return raw
    for key, spec in GAME_SPECS.items():
        for alias in spec.get("aliases") or ():
            if raw == alias or raw.startswith(alias + " ") or alias in raw:
                return key
    return None


def _ts_option_groups() -> list[dict[str, Any]]:
    """Starter Champions + PregenCharacters.pdf companions as labeled optgroups."""
    from generators.twilight_sword import companion_pregen_options, pregen_options

    def _opt(p: dict[str, Any]) -> dict[str, Any]:
        item: dict[str, Any] = {"value": p["label"], "label": p["label"]}
        if p.get("portrait"):
            item["portrait"] = p["portrait"]
        return item

    starters = [
        _opt(p) for p in pregen_options() if p.get("group") != "companions"
    ]
    companions = [_opt(p) for p in companion_pregen_options()]
    groups: list[dict[str, Any]] = []
    if starters:
        groups.append({"label": "Starter Champions", "options": starters})
    if companions:
        groups.append({"label": "PregenCharacters companions", "options": companions})
    return groups


def public_catalog() -> dict[str, Any]:
    """Context-processor payload: per-game class lists for Stories NPC dropdowns."""
    shared = _shared_npc_option_group()
    games: dict[str, Any] = {}
    for key, spec in GAME_SPECS.items():
        try:
            options = list(spec["options"]())
        except Exception:
            options = []
        entry: dict[str, Any] = {
            "label": spec["label"],
            "options": options,
        }
        groups: list[dict[str, Any]] = [shared]
        if key == "twilight_sword":
            try:
                groups.extend(_ts_option_groups())
            except Exception:
                pass
        elif key == "corp_borg":
            try:
                groups.extend(_corp_borg_option_groups())
            except Exception:
                pass
        elif options:
            # Default: class/career list as Pre-Generated Characters group.
            kind = spec.get("label") or "Class"
            groups.append(
                {
                    "label": f"Pre-Generated Characters (by {kind})",
                    "options": options,
                }
            )
        entry["option_groups"] = groups
        games[key] = entry
    return {"games": games}


def row_matches_story_game(row_game: str | None, story_game: str | None) -> bool:
    """True when a Characters-page row belongs to the Stories game being generated."""
    rg = (row_game or "").lower()
    if not rg:
        return False
    key = _normalize_game(story_game)
    if key:
        token = key.replace("_", " ")
        if token in rg or key in rg:
            return True
        for alias in (GAME_SPECS.get(key) or {}).get("aliases") or ():
            if alias and alias in rg:
                return True
    sg = (story_game or "").lower().strip()
    if sg and (sg in rg or rg in sg):
        return True
    return False


def resolve_game_key(game: str | None, form_get=None) -> str | None:
    if form_get is not None:
        explicit = form_get("npc_game") if callable(form_get) else form_get.get("npc_game")
        if explicit:
            key = _normalize_game(str(explicit))
            if key:
                return key
    return _normalize_game(game)


def _pick_class(options: list[str], raw: str | None) -> str | None:
    if raw is None:
        return None
    val = str(raw).strip()
    if not val or val in ("__NONE__", "None", "none"):
        return None
    if val in ("__RANDOM__", "Random", "random"):
        return random.choice(options) if options else None
    if val in options:
        return val
    # Tolerate slight casing / prefix drift
    low = val.lower()
    for opt in options:
        if opt.lower() == low:
            return opt
    return None


def generate_npc_pack(game_key: str, class_choice: str) -> dict[str, Any] | None:
    spec = GAME_SPECS.get(game_key)
    if not spec:
        return None
    gen: Callable[[str], dict[str, Any]] = spec["generate"]
    try:
        pack = gen(class_choice)
    except Exception as exc:
        return {
            "name": f"NPC ({class_choice})",
            "game": game_key,
            "char_type": "NPC",
            "career": class_choice,
            "health": "—",
            "stress": "—",
            "notes": f"NPC generation failed for {class_choice}: {exc}",
            "sheet": {},
            "class_choice": class_choice,
        }
    if not isinstance(pack, dict):
        return None
    pack = dict(pack)
    pack["class_choice"] = class_choice
    pack["char_type"] = "NPC"
    return pack


def _attrs_line(sheet: dict[str, Any]) -> str:
    # Prefer known attr_* pairs; fall back to common short keys.
    preferred = [
        "Strength",
        "Speed",
        "Intellect",
        "Combat",
        "Agility",
        "Presence",
        "Toughness",
        "Spirit",
        "Knowledge",
        "Wits",
        "Empathy",
        "Intelligence",
        "Charisma",
        "Will",
        "Vitality",
        "Perception",
        "Stealth",
        "Wrath",
        "Finesse",
        "Guile",
        "Resilience",
        "Sanity",
        "Fear",
        "Body",
        "STR",
        "CON",
        "DEX",
        "INT",
        "POW",
        "CHA",
        "APP",
        "SIZ",
        "EDU",
        "PER",
        "WIL",
        "AGL",
        "Grit",
        "Slick",
        "Luck",
    ]
    parts: list[str] = []
    seen: set[str] = set()
    for label in preferred:
        val = sheet_get(sheet, f"attr_{label}", label, default="")
        if not val or val == "—":
            continue
        key = label.lower()
        if key in seen:
            continue
        seen.add(key)
        parts.append(f"{label} {val}")
    if parts:
        return " | ".join(parts)
    # Generic sweep of attr_*
    for key in sorted(sheet.keys()):
        if not key.startswith("attr_"):
            continue
        label = key[5:].replace("_", " ")
        if label.lower() in {
            "appearance",
            "silver",
            "miseries",
            "armor tier",
            "armor desc",
            "real name",
            "secret identity",
            "mode",
            "level",
            "xp",
        }:
            continue
        val = str(sheet.get(key) or "").strip()
        if not val:
            continue
        parts.append(f"{label} {val}")
        if len(parts) >= 10:
            break
    return " | ".join(parts) if parts else "—"


def _generic_npc_block(slot: int, pack: dict[str, Any]) -> str:
    name = (pack.get("name") or f"NPC {slot}").strip()
    career = (pack.get("career") or pack.get("class_choice") or "Unknown").strip()
    sheet = as_sheet(pack.get("sheet"))
    health = pack.get("health") or sheet_get(sheet, "HP", "hp", "health", default="—")
    stress = pack.get("stress") or sheet_get(sheet, "stress", "Stress", "SAN", "san", default="—")
    attrs = _attrs_line(sheet)
    skills = format_skills_inline(sheet)
    weapons = sheet_get(
        sheet,
        "Weapons",
        "skill_Weapons",
        "weapon",
        "Weapon",
        "gear",
        "Gear",
        "Equipment",
        default="",
    )
    powers = sheet_get(sheet, "Powers", "skill_Powers", "apps_nano", "Apps_Nano", default="")
    armor = sheet_get(sheet, "armor_desc", "Armor_Desc", "armor", "Armor", default="")
    notes = (pack.get("notes") or "").strip()

    lines = [
        f"NPC {slot} — {name} ({career})",
        f"  * Attributes: {attrs}",
        f"  * Condition: HP/Health {health} | Stress/Omens/Other {stress}",
    ]
    if armor and armor != "—":
        lines.append(f"  * Armor: {armor}")
    if weapons and weapons != "—":
        lines.append(f"  * Weapons / kit: {weapons.replace(chr(10), '; ')}")
    if powers and powers != "—":
        lines.append(f"  * Powers / abilities: {powers.replace(chr(10), '; ')}")
    if skills:
        lines.append(f"  * Skills: {skills}")
    portrait = pack.get("portrait") or sheet_get(sheet, "Portrait", "portrait", default="")
    if portrait and portrait != "—":
        path = str(portrait).lstrip("/")
        if path.startswith("static/"):
            path = path[len("static/") :]
        lines.append(f"  * Portrait art (app static path): /static/{path}")
    if notes:
        # Cap very long notes so the GM prompt stays usable.
        clipped = notes if len(notes) <= 1800 else notes[:1800].rstrip() + "…"
        for note_line in clipped.splitlines():
            lines.append(f"  * {note_line}" if not note_line.startswith(" ") else f"  {note_line}")
    lines.append(
        "  Use this pregenerated companion sheet exactly. "
        "They are part of the player's party and controlled by the GM. "
        "Ask before inventing replacements."
    )
    return "\n".join(lines)


def _twilight_sword_npc_block(slot: int, pack: dict[str, Any]) -> str:
    """Full Champion sheet for a Party NPC (pregen or made roster)."""
    from generators.twilight_sword_kin_lore import kin_line_for_sheet

    name = (pack.get("name") or f"NPC {slot}").strip()
    sheet = as_sheet(pack.get("sheet"))
    career = (pack.get("career") or pack.get("class_choice") or "Champion").strip()
    health = pack.get("health") or sheet_get(sheet, "HP", "hp", "Hearts", "hearts", default="—")
    stress = pack.get("stress") or sheet_get(sheet, "Stamina", "stamina", "stress", default="—")
    source = (
        "FROM CHARACTERS ROSTER (made Champion — use this sheet; do not invent a different one)"
        if pack.get("from_roster")
        else "FROM PRE-GENERATED CHAMPIONS (official starter sheet; do not invent a different Champion)"
    )
    kin = sheet_get(sheet, "Kin", "kin")
    lines = [
        f"NPC {slot} — {name} ({career})",
        f"  * {source}",
        f"  * Kin: {kin} | Origin: {sheet_get(sheet, 'Origin', 'origin')} | "
        f"Hope: {sheet_get(sheet, 'Hope', 'hope')}",
        f"  * {kin_line_for_sheet(kin if kin not in (None, '', '—') else None)}",
        f"  * Way: {sheet_get(sheet, 'Way', 'way')} | Feat: {sheet_get(sheet, 'Feat', 'feat')}",
        (
            f"  * STR {sheet_get(sheet, 'Strength', 'attr_Strength')} · "
            f"AGL {sheet_get(sheet, 'Agility', 'attr_Agility')} · "
            f"VIT {sheet_get(sheet, 'Vitality', 'attr_Vitality')} · "
            f"PER {sheet_get(sheet, 'Perception', 'attr_Perception')} · "
            f"WIL {sheet_get(sheet, 'Will', 'attr_Will')} · "
            f"KNO {sheet_get(sheet, 'Knowledge', 'attr_Knowledge')} · "
            f"CHA {sheet_get(sheet, 'Charisma', 'attr_Charisma')} · "
            f"STE {sheet_get(sheet, 'Stealth', 'attr_Stealth')}"
        ),
        f"  * Hearts {health} | Stamina {stress}",
        f"  * Armor: {sheet_get(sheet, 'Armor', 'armor')}",
        f"  * Weapons: {sheet_get(sheet, 'weapons', 'skill_Weapons')}",
        f"  * Feats / Spells: {sheet_get(sheet, 'feats_spells', 'skill_Feats_Spells')[:800]}",
    ]
    portrait = pack.get("portrait") or sheet_get(sheet, "Portrait", "portrait", default="")
    if portrait and portrait != "—":
        path = str(portrait).lstrip("/")
        if path.startswith("static/"):
            path = path[len("static/") :]
        lines.append(f"  * Portrait art (app static path): /static/{path}")
    notes = (pack.get("notes") or "").strip()
    if notes:
        clipped = notes if len(notes) <= 1800 else notes[:1800].rstrip() + "…"
        lines.append(f"  * Notes: {clipped.replace(chr(10), ' / ')}")
    lines.append(
        "  Use this companion sheet exactly. "
        "They are part of the player's party and controlled by the GM. "
        "Ask before inventing replacements."
    )
    return "\n".join(lines)


def _roster_npc_block(slot: int, game_key: str, pack: dict[str, Any]) -> str:
    """Prefer game-specific roster formatters when available; else generic dump."""
    if pack.get("from_shared"):
        return _generic_npc_block(slot, pack)
    name = (pack.get("name") or f"NPC {slot}").strip()
    sheet = as_sheet(pack.get("sheet"))
    career = pack.get("career") or pack.get("class_choice")
    notes = pack.get("notes")
    health = pack.get("health")
    stress = pack.get("stress")
    if game_key == "twilight_sword":
        return _twilight_sword_npc_block(slot, pack)
    kwargs = dict(
        name=name,
        sheet=sheet,
        notes=notes,
        health=health,
        stress=stress,
        career=career,
        char_type="NPC",
    )
    body = ""
    try:
        if game_key == "call_of_cthulhu":
            body = call_of_cthulhu_roster_block(**kwargs)
        elif game_key == "delta_green":
            body = delta_green_roster_block(
                name=name, sheet=sheet, notes=notes, health=health, stress=stress, career=career
            )
        elif game_key == "cy_borg":
            body = cy_borg_roster_block(**kwargs)
        elif game_key == "walking_dead":
            body = walking_dead_roster_block(**kwargs)
        elif game_key == "blade_runner":
            body = blade_runner_roster_block(**kwargs)
        elif game_key == "miami86":
            body = miami86_roster_block(**kwargs)
        elif game_key == "pirate_borg":
            body = pirate_borg_roster_block(**kwargs)
        elif game_key == "dragonbane":
            body = dragonbane_roster_block(**kwargs)
    except TypeError:
        body = ""
    except Exception:
        body = ""
    if not body:
        return _generic_npc_block(slot, pack)
    # Relabel PC-oriented headers as NPC N.
    first, _, rest = body.partition("\n")
    header = f"NPC {slot} — {name} ({career or 'NPC'})"
    return header + ("\n" + rest if rest else "")


def _append_dewey_mandate(lines: list[str], pack: dict[str, Any]) -> None:
    """Always restate a shared NPC's fixed identity after their sheet block."""
    from generators.shared_npcs import append_mandate

    append_mandate(lines, pack)


def format_npc_prompt_block(
    slots: list[dict[str, Any] | None],
    *,
    game_key: str | None = None,
) -> list[str]:
    from generators.shared_npcs import ensure_shared_notes

    filled = [(i + 1, ensure_shared_notes(p) or p) for i, p in enumerate(slots) if p]
    if not filled:
        return []
    lines = [
        f"{NPC_MARKER} — TEAM COMPANIONS; omit unused slots):",
        "These NPCs are PART OF THE PLAYER'S GROUP / TEAM. They travel and "
        "adventure with the party as companions. Prefill from Pre-Generated "
        "sheets and/or Made Characters from the Characters page. The GM controls "
        "them (allies under GM control — narrate their actions, dialogue, and "
        "rolls; do not let the player puppet them to skip agency). Use the "
        "sheets below exactly.",
        "",
    ]
    for slot, pack in filled:
        block = _roster_npc_block(slot, game_key or "", pack)
        lines.append(block)
        _append_dewey_mandate(lines, pack)
        lines.append("")
    lines.append(
        "Keep these party NPCs present as team companions throughout the "
        "adventure unless the story clearly removes them. Reveal personalities "
        "in play; do not dump every sheet detail in the opening beat."
    )
    lines.append("")
    return lines


def resolve_from_form(
    form_get,
    game: str | None = None,
    *,
    saved_loader: Callable[[int], Any] | None = None,
) -> list[dict[str, Any] | None]:
    game_key = resolve_game_key(game, form_get)
    if not game_key or game_key not in GAME_SPECS:
        return [None, None, None]
    spec = GAME_SPECS[game_key]
    try:
        options = list(spec["options"]())
    except Exception:
        options = []

    out: list[dict[str, Any] | None] = []
    for key in NPC_FIELD_KEYS:
        raw = form_get(key) if callable(form_get) else form_get.get(key)
        # Shared cross-game NPC (Dewey, Anton, Martin, …).
        if _is_shared_npc_token(raw):
            out.append(_shared_npc_pack(raw, game_key))
            continue
        # Made / saved Characters-page sheet (char:<id>).
        if is_saved_char_token(raw):
            cid = parse_saved_char_id(raw)
            pack = None
            if cid is not None and saved_loader is not None:
                try:
                    row = saved_loader(cid)
                except Exception:
                    row = None
                if row is not None:
                    pack = pack_from_roster_row(row, game_key=game_key)
            out.append(pack)
            continue
        if not options:
            out.append(None)
            continue
        choice = _pick_class(options, raw)
        if not choice:
            out.append(None)
            continue
        pack = generate_npc_pack(game_key, choice)
        out.append(pack)
    return out


def apply_story_npcs_to_story(
    built: dict[str, Any],
    form_get=None,
    *,
    game: str | None = None,
    saved_loader: Callable[[int], Any] | None = None,
) -> dict[str, Any]:
    """Inject NPC blocks into text / gm_prompt / prompt when any slot is set."""
    game_name = game or built.get("game")
    if form_get is None:
        slots = [None, None, None]
        game_key = resolve_game_key(game_name)
    else:
        game_key = resolve_game_key(game_name, form_get)
        slots = resolve_from_form(form_get, game=game_name, saved_loader=saved_loader)

    block = format_npc_prompt_block(slots, game_key=game_key)
    summary = []
    for i, pack in enumerate(slots, start=1):
        if not pack:
            continue
        summary.append(
            {
                "slot": i,
                "name": pack.get("name"),
                "class": pack.get("class_choice") or pack.get("career"),
                "career": pack.get("career"),
                "health": pack.get("health"),
                "from_roster": bool(pack.get("from_roster")),
                "roster_id": pack.get("roster_id"),
            }
        )
    built["story_npcs"] = summary or None

    if not block:
        return built

    chunk = "\n".join(block).rstrip() + "\n"
    for key in ("text", "gm_prompt", "prompt"):
        val = built.get(key)
        if not isinstance(val, str) or not val.strip():
            continue
        if NPC_MARKER in val:
            continue
        romance = "ROMANCE (optional seed"
        society = "SOCIETY / GROUP (optional seed"
        voice = "=== TABLE VOICE (EVERY GAME) ==="
        notebook = "GEMINI NOTEBOOK RESOURCES"
        pregen_story = "PRE-GENERATED STORY — THE TWILIGHT TRIALS"
        # Keep Party NPCs with the cast (before long Twilight Trials / Notebook text).
        if notebook in val:
            built[key] = val.replace(notebook, chunk + "\n" + notebook, 1)
        elif pregen_story in val:
            built[key] = val.replace(pregen_story, chunk + "\n" + pregen_story, 1)
        elif romance in val:
            built[key] = val.replace(romance, chunk + "\n" + romance, 1)
        elif society in val:
            built[key] = val.replace(society, chunk + "\n" + society, 1)
        elif voice in val:
            built[key] = val.replace(voice, chunk + "\n" + voice, 1)
        else:
            built[key] = val.rstrip() + "\n\n" + chunk
    return built


def _generic_rival_block(slot: int, pack: dict[str, Any]) -> str:
    """Dump a made/pregen sheet as a Rival antagonist (never as a party companion)."""
    name = (pack.get("name") or f"Rival {slot}").strip()
    sheet = as_sheet(pack.get("sheet"))
    career = (pack.get("career") or pack.get("class_choice") or "Rival").strip()
    health = pack.get("health") or sheet_get(sheet, "HP", "hp", "Hurt_Protection", default="—")
    stress = pack.get("stress") or sheet_get(sheet, "Juice", "juice", "stress", default="—")
    attrs = _attrs_line(sheet)
    skills = format_skills_inline(sheet)
    weapons = sheet_get(sheet, "weapons", "Weapons", "Inventory", "inventory", default="")
    powers = sheet_get(
        sheet, "Powers", "Abilities", "abilities", "Adaptation_Abilities", "class_abilities", default=""
    )
    notes = (pack.get("notes") or "").strip()
    source = (
        "FROM CHARACTERS ROSTER (made Punk — use this sheet; do not invent a different rival)"
        if pack.get("from_roster")
        else "FROM PRE-GENERATED SHEET (use this sheet; do not invent a different rival)"
    )
    lines = [
        f"RIVAL {slot} — {name} ({career})",
        f"  * {source}",
        f"  * Attributes: {attrs}",
        f"  * Condition: HP/Health {health} | Juice/Stress/Other {stress}",
    ]
    if weapons and weapons != "—":
        lines.append(f"  * Weapons / kit: {str(weapons).replace(chr(10), '; ')[:900]}")
    if powers and powers != "—":
        lines.append(f"  * Powers / abilities: {str(powers).replace(chr(10), '; ')[:900]}")
    if skills:
        lines.append(f"  * Skills: {skills}")
    if notes:
        clipped = notes if len(notes) <= 1800 else notes[:1800].rstrip() + "…"
        for note_line in clipped.splitlines():
            lines.append(f"  * {note_line}" if not note_line.startswith(" ") else f"  {note_line}")
    lines.append(
        "  Use this rival sheet exactly. They are an antagonist competitor — "
        "NOT a Party NPC, NOT a team companion, and NOT in the player's group. "
        "Pressure, race, or oppose the party unless play clearly flips them."
    )
    return "\n".join(lines)


def format_rival_prompt_block(
    slots: list[dict[str, Any] | None],
    *,
    game_key: str | None = None,
) -> list[str]:
    from generators.shared_npcs import ensure_shared_notes

    filled = [(i + 1, ensure_shared_notes(p) or p) for i, p in enumerate(slots) if p]
    if not filled:
        return []
    lines = [
        f"{RIVAL_MARKER}):",
        "These characters are RIVALS / ANTAGONIST COMPETITORS. They are NOT Party NPCs, "
        "NOT team companions, and NOT in the player's group. They compete for the same "
        "jobs, loot, ports, Glades, or glory — pressure, race, or oppose the party. "
        "Prefill from Pre-Generated sheets and/or Made Characters (NPC or PC) from the "
        "Characters page (or Random). The GM controls them as antagonists. Use the "
        "sheets below exactly.",
        "",
    ]
    for slot, pack in filled:
        # Prefer game-specific roster dump, then relabel as Rival (never as Party NPC).
        body = _roster_npc_block(slot, game_key or "", pack) if game_key else ""
        if body and body.startswith(f"NPC {slot}"):
            body = body.replace(f"NPC {slot}", f"RIVAL {slot}", 1)
            body = body.replace(
                "They are part of the player's party and controlled by the GM.",
                "They are an antagonist competitor — NOT a Party NPC / team companion.",
                1,
            )
            body = body.replace(
                "Use this companion sheet exactly.",
                "Use this rival sheet exactly.",
                1,
            )
            lines.append(body)
        else:
            lines.append(_generic_rival_block(slot, pack))
        _append_dewey_mandate(lines, pack)
        lines.append("")
    lines.append(
        "Keep these rivals present as competitive pressure throughout the adventure "
        "unless the story clearly removes them. Reveal motive in play; do not dump every "
        "sheet detail in the opening beat."
    )
    lines.append("")
    return lines


def resolve_rivals_from_form(
    form_get,
    game: str | None = None,
    *,
    saved_loader: Callable[[int], Any] | None = None,
    roster_randomizer: Callable[[], Any] | None = None,
) -> list[dict[str, Any] | None]:
    """Resolve rival_1..3: None / Random / pre-generated class / char:<id> made sheet."""
    game_key = None
    if form_get is not None:
        explicit = form_get("rival_game") if callable(form_get) else form_get.get("rival_game")
        if explicit:
            game_key = _normalize_game(str(explicit))
    if not game_key:
        game_key = resolve_game_key(game, form_get) or _normalize_game(game) or (game or "")

    options: list[str] = []
    if game_key and game_key in GAME_SPECS:
        try:
            options = list(GAME_SPECS[game_key]["options"]())
        except Exception:
            options = []

    out: list[dict[str, Any] | None] = []
    for key in RIVAL_FIELD_KEYS:
        raw = form_get(key) if callable(form_get) else form_get.get(key)
        val = str(raw or "").strip()
        if not val or val in ("__NONE__", "None", "none"):
            out.append(None)
            continue

        # Shared cross-game NPC (Dewey, Anton, Martin, …).
        if _is_shared_npc_token(val):
            out.append(_shared_npc_pack(val, str(game_key or "")))
            continue

        # Made / saved Characters-page sheet (char:<id>).
        if is_saved_char_token(val):
            cid = parse_saved_char_id(val)
            pack = None
            if cid is not None and saved_loader is not None:
                try:
                    row = saved_loader(cid)
                except Exception:
                    row = None
                if row is not None:
                    pack = pack_from_roster_row(row, game_key=str(game_key or ""))
            out.append(pack)
            continue

        # Random: prefer a pre-generated class sheet; fall back to a made roster row.
        if val in ("__RANDOM__", "Random", "random"):
            if options:
                choice = random.choice(options)
                pack = generate_npc_pack(str(game_key or ""), choice)
                out.append(pack)
                continue
            row = None
            if roster_randomizer is not None:
                try:
                    row = roster_randomizer()
                except Exception:
                    row = None
            if row is None:
                out.append(None)
                continue
            out.append(pack_from_roster_row(row, game_key=str(game_key or "")))
            continue

        # Explicit pre-generated class / companion label.
        if options:
            choice = _pick_class(options, val)
            if choice:
                out.append(generate_npc_pack(str(game_key or ""), choice))
                continue

        out.append(None)
    return out


def apply_story_rivals_to_story(
    built: dict[str, Any],
    form_get=None,
    *,
    game: str | None = None,
    saved_loader: Callable[[int], Any] | None = None,
    roster_randomizer: Callable[[], Any] | None = None,
) -> dict[str, Any]:
    """Inject Rivals blocks into text / gm_prompt / prompt when any rival slot is set."""
    game_name = game or built.get("game")
    if form_get is None:
        slots = [None, None, None]
        game_key = resolve_game_key(game_name)
    else:
        game_key = resolve_game_key(game_name, form_get)
        slots = resolve_rivals_from_form(
            form_get,
            game=game_name,
            saved_loader=saved_loader,
            roster_randomizer=roster_randomizer,
        )

    block = format_rival_prompt_block(slots, game_key=game_key)
    summary = []
    for i, pack in enumerate(slots, start=1):
        if not pack:
            continue
        summary.append(
            {
                "slot": i,
                "name": pack.get("name"),
                "class": pack.get("class_choice") or pack.get("career"),
                "career": pack.get("career"),
                "health": pack.get("health"),
                "from_roster": bool(pack.get("from_roster")),
                "roster_id": pack.get("roster_id"),
            }
        )
    built["story_rivals"] = summary or None

    if not block:
        return built

    chunk = "\n".join(block).rstrip() + "\n"
    for key in ("text", "gm_prompt", "prompt"):
        val = built.get(key)
        if not isinstance(val, str) or not val.strip():
            continue
        if RIVAL_MARKER in val:
            continue
        npc_marker = NPC_MARKER
        romance = "ROMANCE (optional seed"
        society = "SOCIETY / GROUP (optional seed"
        voice = "=== TABLE VOICE (EVERY GAME) ==="
        notebook = "GEMINI NOTEBOOK RESOURCES"
        pregen_story = "PRE-GENERATED STORY — THE TWILIGHT TRIALS"
        # Place rivals with the cast (after Party NPCs, before long Trials text).
        if npc_marker in val:
            if notebook in val:
                built[key] = val.replace(notebook, chunk + "\n" + notebook, 1)
            elif pregen_story in val:
                built[key] = val.replace(pregen_story, chunk + "\n" + pregen_story, 1)
            elif romance in val:
                built[key] = val.replace(romance, chunk + "\n" + romance, 1)
            elif society in val:
                built[key] = val.replace(society, chunk + "\n" + society, 1)
            elif voice in val:
                built[key] = val.replace(voice, chunk + "\n" + voice, 1)
            else:
                built[key] = val.rstrip() + "\n\n" + chunk
        elif notebook in val:
            built[key] = val.replace(notebook, chunk + "\n" + notebook, 1)
        elif pregen_story in val:
            built[key] = val.replace(pregen_story, chunk + "\n" + pregen_story, 1)
        elif romance in val:
            built[key] = val.replace(romance, chunk + "\n" + romance, 1)
        elif society in val:
            built[key] = val.replace(society, chunk + "\n" + society, 1)
        elif voice in val:
            built[key] = val.replace(voice, chunk + "\n" + voice, 1)
        else:
            built[key] = val.rstrip() + "\n\n" + chunk
    return built


_HUB_DROP_STORY_NPC_KEYS = ['corp_borg', 'cy_borg', 'frontier_scum', 'hellspawn', 'kokotona', 'mork_borg', 'mork_dod', 'pirate_borg', 'ronin', 'torque_borg']
GAME_SPECS = {k: v for k, v in GAME_SPECS.items() if k not in _HUB_DROP_STORY_NPC_KEYS}
