"""Colombian towns & cities for Stories setting dropdowns.

Used by Call of Cthulhu, Cthulhu Dreamt, and Delta Green Stories under
Setting — Countries & US States (Colombian City 1/2/3 slots).
"""

from __future__ import annotations

import random
from typing import Any

RANDOM = "__RANDOM__"
NONE = "__NONE__"

# 100 towns, cities, and named districts / barrios (Cartagena, Medellín, Bogotá parts first).
COLOMBIAN_CITIES: tuple[str, ...] = (
    "Cartagena",
    "Cartagena — Centro Histórico (Walled City)",
    "Cartagena — Getsemaní",
    "Cartagena — Bocagrande",
    "Cartagena — Castillogrande",
    "Cartagena — El Laguito",
    "Cartagena — Manga",
    "Cartagena — La Boquilla",
    "Cartagena — Pie de la Popa",
    "Cartagena — San Diego",
    "Cartagena — Crespo",
    "Cartagena — Bazurto Market / Mercado de Bazurto",
    "Medellín",
    "Medellín — El Poblado",
    "Medellín — Laureles",
    "Medellín — Comuna 13 (San Javier)",
    "Medellín — Centro / La Candelaria",
    "Medellín — Envigado",
    "Medellín — Bello",
    "Medellín — Itagüí",
    "Medellín — Sabaneta",
    "Medellín — Guayabal",
    "Medellín — Belén",
    "Bogotá",
    "Bogotá — La Candelaria",
    "Bogotá — Chapinero",
    "Bogotá — Usaquén",
    "Bogotá — Zona Rosa / Zona T",
    "Bogotá — Teusaquillo",
    "Bogotá — Ciudad Bolívar",
    "Bogotá — Kennedy",
    "Bogotá — Suba",
    "Bogotá — Engativá",
    "Bogotá — Fontibón",
    "Bogotá — Soacha",
    "Cali",
    "Cali — San Antonio",
    "Cali — Granada",
    "Cali — Ciudad Jardín",
    "Barranquilla",
    "Barranquilla — El Prado",
    "Barranquilla — Centro Histórico",
    "Santa Marta",
    "Santa Marta — Rodadero",
    "Santa Marta — Taganga",
    "Bucaramanga",
    "Pereira",
    "Manizales",
    "Armenia",
    "Cúcuta",
    "Ibagué",
    "Neiva",
    "Villavicencio",
    "Pasto",
    "Popayán",
    "Montería",
    "Valledupar",
    "Sincelejo",
    "Tunja",
    "Quibdó",
    "Riohacha",
    "Leticia",
    "Florencia",
    "Yopal",
    "Arauca",
    "Inírida",
    "Mitú",
    "Puerto Carreño",
    "San Andrés Island",
    "Providencia",
    "Turbo",
    "Apartadó",
    "Rionegro (Antioquia)",
    "Zipaquirá",
    "Chía",
    "Facatativá",
    "Girardot",
    "Honda",
    "Melgar",
    "Villa de Leyva",
    "Barichara",
    "Mompox (Santa Cruz de Mompox)",
    "Magangué",
    "Sincelejo — La Sabana outskirts",
    "Buenaventura",
    "Tumaco",
    "Ipiales",
    "Pasto — Laguna de la Cocha",
    "Manizales — Zona Universitaria",
    "Pereira — Cuba / Dosquebradas",
    "Armenia — Quindío coffee axis",
    "Salento",
    "Filandia",
    "Jardín (Antioquia)",
    "Guatapé",
    "Santa Fe de Antioquia",
    "Palomino",
    "Cabo de la Vela",
    "Ciudad Perdida trail towns (Sierra Nevada)",
    "Maicao",
)

assert len(COLOMBIAN_CITIES) == 100, len(COLOMBIAN_CITIES)

_CITY_SET = frozenset(COLOMBIAN_CITIES)

CITY_SLOTS = 3


def public_lists() -> dict[str, Any]:
    return {
        "colombian_cities": list(COLOMBIAN_CITIES),
        "random": RANDOM,
        "none": NONE,
        "slots": CITY_SLOTS,
    }


def resolve_city(choice: str | None, *, default: str = NONE) -> str:
    raw = (choice if choice is not None else default) or default
    raw = str(raw).strip()
    if raw in ("", NONE):
        return ""
    if raw == RANDOM:
        return random.choice(COLOMBIAN_CITIES)
    if raw in _CITY_SET:
        return raw
    return random.choice(COLOMBIAN_CITIES)


def resolve_city_slots(choices: list[str | None] | None = None) -> list[str]:
    raw = list(choices or [])[:CITY_SLOTS]
    while len(raw) < CITY_SLOTS:
        raw.append(NONE)
    out: list[str] = []
    used: set[str] = set()
    for choice in raw:
        val = resolve_city(choice, default=NONE)
        if not val:
            continue
        if val in used and choice == RANDOM:
            candidates = [c for c in COLOMBIAN_CITIES if c not in used]
            val = random.choice(candidates) if candidates else val
        if val and val not in used:
            used.add(val)
            out.append(val)
        elif val:
            out.append(val)
    return out
