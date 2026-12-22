"""Shared world country list for character generators.

Used by Vaesen, Miami 86, Call of Cthulhu, Delta Green, Gotham RPG, and
Marvel Multiverse character forms for Country of Origin / Mother Ancestry /
Father Ancestry dropdowns.
"""

from __future__ import annotations

import random
from typing import Any

RANDOM = "__RANDOM__"
NONE = "__NONE__"

# ISO 3166-1 English short names (UN members + common recognized states / territories
# players often pick). Sorted alphabetically for dropdowns.
COUNTRIES: tuple[str, ...] = tuple(
    sorted(
        (
            "Afghanistan",
            "Albania",
            "Algeria",
            "Andorra",
            "Angola",
            "Antigua and Barbuda",
            "Argentina",
            "Armenia",
            "Australia",
            "Austria",
            "Azerbaijan",
            "Bahamas",
            "Bahrain",
            "Bangladesh",
            "Barbados",
            "Belarus",
            "Belgium",
            "Belize",
            "Benin",
            "Bhutan",
            "Bolivia",
            "Bosnia and Herzegovina",
            "Botswana",
            "Brazil",
            "Brunei",
            "Bulgaria",
            "Burkina Faso",
            "Burundi",
            "Cabo Verde",
            "Cambodia",
            "Cameroon",
            "Canada",
            "Central African Republic",
            "Chad",
            "Chile",
            "China",
            "Colombia",
            "Comoros",
            "Congo",
            "Congo (Democratic Republic)",
            "Costa Rica",
            "Croatia",
            "Cuba",
            "Cyprus",
            "Czechia",
            "Denmark",
            "Djibouti",
            "Dominica",
            "Dominican Republic",
            "Ecuador",
            "Egypt",
            "El Salvador",
            "Equatorial Guinea",
            "Eritrea",
            "Estonia",
            "Eswatini",
            "Ethiopia",
            "Fiji",
            "Finland",
            "France",
            "Gabon",
            "Gambia",
            "Georgia",
            "Germany",
            "Ghana",
            "Greece",
            "Grenada",
            "Guatemala",
            "Guinea",
            "Guinea-Bissau",
            "Guyana",
            "Haiti",
            "Holy See (Vatican City)",
            "Honduras",
            "Hungary",
            "Iceland",
            "India",
            "Indonesia",
            "Iran",
            "Iraq",
            "Ireland",
            "Israel",
            "Italy",
            "Ivory Coast",
            "Jamaica",
            "Japan",
            "Jordan",
            "Kazakhstan",
            "Kenya",
            "Kiribati",
            "Korea (North)",
            "Korea (South)",
            "Kosovo",
            "Kuwait",
            "Kyrgyzstan",
            "Laos",
            "Latvia",
            "Lebanon",
            "Lesotho",
            "Liberia",
            "Libya",
            "Liechtenstein",
            "Lithuania",
            "Luxembourg",
            "Madagascar",
            "Malawi",
            "Malaysia",
            "Maldives",
            "Mali",
            "Malta",
            "Marshall Islands",
            "Mauritania",
            "Mauritius",
            "Mexico",
            "Micronesia",
            "Moldova",
            "Monaco",
            "Mongolia",
            "Montenegro",
            "Morocco",
            "Mozambique",
            "Myanmar",
            "Namibia",
            "Nauru",
            "Nepal",
            "Netherlands",
            "New Zealand",
            "Nicaragua",
            "Niger",
            "Nigeria",
            "North Macedonia",
            "Norway",
            "Oman",
            "Pakistan",
            "Palau",
            "Palestine",
            "Panama",
            "Papua New Guinea",
            "Paraguay",
            "Peru",
            "Philippines",
            "Poland",
            "Portugal",
            "Puerto Rico",
            "Qatar",
            "Romania",
            "Russia",
            "Rwanda",
            "Saint Kitts and Nevis",
            "Saint Lucia",
            "Saint Vincent and the Grenadines",
            "Samoa",
            "San Marino",
            "Sao Tome and Principe",
            "Saudi Arabia",
            "Senegal",
            "Serbia",
            "Seychelles",
            "Sierra Leone",
            "Singapore",
            "Slovakia",
            "Slovenia",
            "Solomon Islands",
            "Somalia",
            "South Africa",
            "South Sudan",
            "Spain",
            "Sri Lanka",
            "Sudan",
            "Suriname",
            "Sweden",
            "Switzerland",
            "Syria",
            "Taiwan",
            "Tajikistan",
            "Tanzania",
            "Thailand",
            "Timor-Leste",
            "Togo",
            "Tonga",
            "Trinidad and Tobago",
            "Tunisia",
            "Turkey",
            "Turkmenistan",
            "Tuvalu",
            "Uganda",
            "Ukraine",
            "United Arab Emirates",
            "United Kingdom",
            "United States",
            "Uruguay",
            "Uzbekistan",
            "Vanuatu",
            "Venezuela",
            "Vietnam",
            "Yemen",
            "Zambia",
            "Zimbabwe",
        )
    )
)

_COUNTRY_SET = frozenset(COUNTRIES)


def public_lists() -> dict[str, Any]:
    """Catalog for templates / context processors."""
    return {
        "countries": list(COUNTRIES),
        "random": RANDOM,
        "none": NONE,
    }


def resolve_country(choice: str | None, *, default: str = RANDOM) -> str:
    """Resolve a form value to a country name, or '' for None.

    - None / '' use *default* (usually RANDOM for origin, NONE for ancestry).
    - __NONE__ → ''
    - __RANDOM__ → random country from COUNTRIES
    - exact country name → that name
    - unknown string → treated as RANDOM
    """
    raw = (choice if choice is not None else default) or default
    raw = str(raw).strip()
    if raw in ("", NONE):
        return ""
    if raw == RANDOM:
        return random.choice(COUNTRIES)
    if raw in _COUNTRY_SET:
        return raw
    return random.choice(COUNTRIES)


def apply_origin_ancestry(
    sheet: dict[str, Any],
    *,
    country_of_origin: str | None = None,
    mother_ancestry: str | None = None,
    father_ancestry: str | None = None,
    set_nationality: bool = False,
    set_birthplace: bool = False,
) -> tuple[str, str, str]:
    """Resolve choices, write sheet keys, return (origin, mother, father).

    Empty strings mean the field was None / skipped.
    """
    origin = resolve_country(country_of_origin, default=RANDOM)
    mother = resolve_country(mother_ancestry, default=NONE)
    father = resolve_country(father_ancestry, default=NONE)

    sheet["Country_of_Origin"] = origin
    sheet["country_of_origin"] = origin
    sheet["Mother_Ancestry"] = mother
    sheet["mother_ancestry"] = mother
    sheet["Father_Ancestry"] = father
    sheet["father_ancestry"] = father

    if set_nationality and origin:
        sheet["nationality"] = origin
        sheet["Nationality"] = origin
    if set_birthplace and origin:
        sheet["birthplace"] = origin
        sheet["Birthplace"] = origin

    return origin, mother, father


def notes_lines(origin: str, mother: str, father: str) -> list[str]:
    """Human-readable note lines for character dossiers (skip blanks)."""
    lines: list[str] = []
    if origin:
        lines.append(f"Country of Origin: {origin}")
    if mother:
        lines.append(f"Mother Ancestry: {mother}")
    if father:
        lines.append(f"Father Ancestry: {father}")
    return lines


def append_notes(notes: str | list[str], origin: str, mother: str, father: str) -> str | list[str]:
    """Append origin/ancestry lines to a notes string or list; preserve type."""
    extra = notes_lines(origin, mother, father)
    if not extra:
        return notes
    if isinstance(notes, list):
        return notes + extra
    block = "\n".join(extra)
    if not notes:
        return block
    return notes.rstrip() + "\n" + block
