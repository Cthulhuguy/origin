"""Placeholder for a table-ledger generator not shipped in Blade Alien.

This dedicated app only includes Alien RPG and Blade Runner. Other imports
stay so the shared Flask app can boot; they return empty catalogs / no-ops.
"""

from __future__ import annotations

from typing import Any

CLASSES: dict[str, Any] = {}
ARCHETYPES: dict[str, Any] = {}
CAREERS: dict[str, Any] = {}
OCCUPATIONS: dict[str, Any] = {}
PROFESSIONS: dict[str, Any] = {}
BACKGROUNDS: dict[str, Any] = {}
ORIGINS: dict[str, Any] = {}
SPECIES: dict[str, Any] = {}
TRAITS: dict[str, Any] = {}
TABLES: dict[str, Any] = {}
BEINGS: list[Any] = []
BEASTS: list[Any] = []
INDEX_GROUPS: list[Any] = []
STATS: list[str] = []
FORMS: dict[str, Any] = {}
PROFILES: dict[str, Any] = {}
NPC_IDS: list[str] = []
CLASS_NAMES: list[str] = []
SPECIALTIES: dict[str, Any] = {}
ADAPTATIONS: dict[str, Any] = {}
KINS: dict[str, Any] = {}
WAYS: dict[str, Any] = {}
HAVENS: dict[str, Any] = {}
POWER_SETS: dict[str, Any] = {}
EXTRA_TRAITS: dict[str, Any] = {}
LEVELS: dict[str, Any] = {}
DISADVANTAGES: dict[str, Any] = {}
ADVANTAGES: dict[str, Any] = {}
DARK_SECRETS: dict[str, Any] = {}
INFLUENCES: dict[str, Any] = {}
ETHICS_LEANS: dict[str, Any] = {}
AGE_BANDS: dict[str, Any] = {}
BONUS_PACKAGES: dict[str, Any] = {}
KIN: dict[str, Any] = {}
MAGIC_CLASSES: dict[str, Any] = {}
SCHOOLS: dict[str, Any] = {}
YEARS: dict[str, Any] = {}
NAME_STYLES: dict[str, Any] = {}
WOUND_SEVERITIES: dict[str, Any] = {}

eaters_prompt = ""
generic_rules_prompt = ""
gotham_rules_prompt = ""
rules_prompt = ""


def generate(*args: Any, **kwargs: Any) -> dict[str, Any]:
    return {
        "name": "Unavailable",
        "game": "",
        "char_type": "PC",
        "notes": "",
        "career": "",
        "health": "",
        "stress": "",
        "sheet": {},
    }


def generate_rebel(*args: Any, **kwargs: Any) -> dict[str, Any]:
    return generate(*args, **kwargs)


def generate_npc(*args: Any, **kwargs: Any) -> dict[str, Any]:
    return generate(*args, **kwargs)


class _Empty(dict):
    """Jinja-safe empty catalog: missing attrs/keys are []."""

    def __getattr__(self, name: str) -> list:
        return []

    def __getitem__(self, key: Any) -> list:
        try:
            return dict.__getitem__(self, key)
        except KeyError:
            return []

    def get(self, key: Any, default: Any = None) -> Any:
        if key in self:
            return dict.get(self, key, default)
        return [] if default is None else default


def public_lists(*args: Any, **kwargs: Any) -> dict[str, Any]:
    return _Empty()


def public_catalog(*args: Any, **kwargs: Any) -> dict[str, Any]:
    return {}


def public_index(*args: Any, **kwargs: Any) -> list[Any]:
    return []


def public_payload(*args: Any, **kwargs: Any) -> dict[str, Any]:
    return {}


def form_catalog(*args: Any, **kwargs: Any) -> dict[str, Any]:
    return {}


def form_kwargs_from_request(*args: Any, **kwargs: Any) -> dict[str, Any]:
    return {}


def stamp_built(built: Any, *args: Any, **kwargs: Any) -> Any:
    return built


def readings_grouped_by_template(*args: Any, **kwargs: Any) -> list[Any]:
    return []


def list_saved_readings(*args: Any, **kwargs: Any) -> list[Any]:
    return []


def get_saved_reading(*args: Any, **kwargs: Any) -> None:
    return None


def save_reading(*args: Any, **kwargs: Any) -> dict[str, Any]:
    return {}


def inject_into_story(*args: Any, **kwargs: Any) -> None:
    return None


def inject_into_briefing(*args: Any, **kwargs: Any) -> None:
    return None


def inject_beasts_into_briefing(*args: Any, **kwargs: Any) -> None:
    return None


def inject_entities_into_briefing(*args: Any, **kwargs: Any) -> None:
    return None


def inject_monsters_into_story(*args: Any, **kwargs: Any) -> None:
    return None


def inject_npcs_into_story(*args: Any, **kwargs: Any) -> None:
    return None


def inject_rival_into_story(*args: Any, **kwargs: Any) -> None:
    return None


def inject_beasts_into_story(*args: Any, **kwargs: Any) -> None:
    return None


def inject_entities_into_story(*args: Any, **kwargs: Any) -> None:
    return None


def attribute_focus(*args: Any, **kwargs: Any) -> dict[str, Any]:
    return {}


def suggested_attribute_scores(*args: Any, **kwargs: Any) -> dict[str, Any]:
    return {}


def apply_pool_action(*args: Any, **kwargs: Any) -> dict[str, Any]:
    return {}


def normalize_pool_economy(*args: Any, **kwargs: Any) -> dict[str, Any]:
    return {}


def check(*args: Any, **kwargs: Any) -> dict[str, Any]:
    return {}


def profile_index(*args: Any, **kwargs: Any) -> dict[str, Any]:
    return {}


def background_names(*args: Any, **kwargs: Any) -> list[str]:
    return []


def gun_names(*args: Any, **kwargs: Any) -> list[str]:
    return []


def melee_names(*args: Any, **kwargs: Any) -> list[str]:
    return []


def armor_names(*args: Any, **kwargs: Any) -> list[str]:
    return []


def vehicle_names(*args: Any, **kwargs: Any) -> list[str]:
    return []


def backgrounds_by_origin(*args: Any, **kwargs: Any) -> dict[str, Any]:
    return {}


def classes_by_origin(*args: Any, **kwargs: Any) -> dict[str, Any]:
    return {}


def species_names(*args: Any, **kwargs: Any) -> list[str]:
    return []


def companion_pregen_options(*args: Any, **kwargs: Any) -> list[Any]:
    return []


def pregen_options(*args: Any, **kwargs: Any) -> list[Any]:
    return []


def catalog_option_groups(*args: Any, **kwargs: Any) -> list[Any]:
    return []


def catalog_options(*args: Any, **kwargs: Any) -> list[Any]:
    return []


def kin_line_for_sheet(*args: Any, **kwargs: Any) -> str:
    return ""


def travel_public_lists(*args: Any, **kwargs: Any) -> dict[str, Any]:
    return {}


def generate_character_gm_prompt(*args: Any, **kwargs: Any) -> str:
    return ""


def generate_kult_story(*args: Any, **kwargs: Any) -> dict[str, Any]:
    return generate(*args, **kwargs)


def generate_yokai_story(*args: Any, **kwargs: Any) -> dict[str, Any]:
    return generate(*args, **kwargs)


def generate_miami86_story(*args: Any, **kwargs: Any) -> dict[str, Any]:
    return generate(*args, **kwargs)


def generate_marvel_story(*args: Any, **kwargs: Any) -> dict[str, Any]:
    return generate(*args, **kwargs)


def generate_delta_green_briefing(*args: Any, **kwargs: Any) -> dict[str, Any]:
    return generate(*args, **kwargs)


def generate_coc_briefing(*args: Any, **kwargs: Any) -> dict[str, Any]:
    return generate(*args, **kwargs)


def generate_gotham_story(*args: Any, **kwargs: Any) -> dict[str, Any]:
    return generate(*args, **kwargs)


def generate_dragonbane_story(*args: Any, **kwargs: Any) -> dict[str, Any]:
    return generate(*args, **kwargs)


def generate_arkand_story(*args: Any, **kwargs: Any) -> dict[str, Any]:
    return generate(*args, **kwargs)


def generate_psycho_killa_story(*args: Any, **kwargs: Any) -> dict[str, Any]:
    return generate(*args, **kwargs)


def generate_cthulhu_dreamt_story(*args: Any, **kwargs: Any) -> dict[str, Any]:
    return generate(*args, **kwargs)


def generate_twilight_sword_story(*args: Any, **kwargs: Any) -> dict[str, Any]:
    return generate(*args, **kwargs)


def generate_islands_of_weirdhope_story(*args: Any, **kwargs: Any) -> dict[str, Any]:
    return generate(*args, **kwargs)


def generate_eco_mofos_story(*args: Any, **kwargs: Any) -> dict[str, Any]:
    return generate(*args, **kwargs)


def generate_mothership_story(*args: Any, **kwargs: Any) -> dict[str, Any]:
    return generate(*args, **kwargs)


def generate_vaesen_story(*args: Any, **kwargs: Any) -> dict[str, Any]:
    return generate(*args, **kwargs)


def generate_vaesen_pregen_story(*args: Any, **kwargs: Any) -> dict[str, Any]:
    return generate(*args, **kwargs)


def categories(*args: Any, **kwargs: Any) -> list[Any]:
    return []


def modes(*args: Any, **kwargs: Any) -> list[Any]:
    return []


def teams(*args: Any, **kwargs: Any) -> list[Any]:
    return []


def origins(*args: Any, **kwargs: Any) -> list[Any]:
    return []


def templates(*args: Any, **kwargs: Any) -> list[Any]:
    return []


def __getattr__(name: str) -> Any:
    if name.endswith("_prompt"):
        return ""
    if name.startswith("inject"):
        return lambda *a, **k: None
    if name.startswith("generate") or name.startswith("apply") or name.startswith("normalize"):
        return generate
    if name.isupper():
        return {}

    def _fn(*args: Any, **kwargs: Any) -> dict[str, Any]:
        return {}

    return _fn
