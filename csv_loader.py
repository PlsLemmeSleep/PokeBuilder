"""
CSV-based Pokémon Profile Loader
=================================
Reads pokemon_data.csv and auto-generates rich text profiles for each Pokémon.
These profiles are used by the TF-IDF engine exactly like the hand-written Gen 1 profiles.

Expected CSV columns (from the Kaggle dataset):
  ID, Name, HP, Attack, Defense, Sp.Attack, Sp.Defense, Speed, Base_Stats,
  Normal, Fire, Water, Electric, Grass, Ice, Fighting, Poison, Ground, Flying,
  Psychic, Bug, Rock, Ghost, Dragon, Dark, Steel, Fairy,
  height, weight, capturing_rate, abilities, Type1, Type2,
  Classification_info, Forms, gen, Is_Legendary, Is_Mythical, Is_Ultra_Beast,
  number_immune, number_not_effective, number_normal, number_super_effective
"""

import os
import csv

# Path to the CSV file (same directory as this script)
_CSV_PATH = os.path.join(os.path.dirname(__file__), "pokemon_data.csv")

# Weakness multiplier columns in the CSV (actual column names)
_WEAKNESS_COLS = [
    "normal_weakness", "fire_weakness", "water_weakness", "electric_weakness",
    "grass_weakness", "ice_weakness", "fighting_weakness", "poison_weakness",
    "ground_weakness", "flying_weakness", "psychic_weakness", "bug_weakness",
    "rock_weakness", "ghost_weakness", "dragon_weakness", "dark_weakness",
    "steel_weakness", "fairy_weakness"
]

# Human-readable type names matching the weakness columns above
_WEAKNESS_TYPE_LABELS = [
    "Normal", "Fire", "Water", "Electric", "Grass", "Ice", "Fighting",
    "Poison", "Ground", "Flying", "Psychic", "Bug", "Rock", "Ghost",
    "Dragon", "Dark", "Steel", "Fairy"
]


def _stat_label(value: int, low: int, high: int) -> str:
    """Convert a stat number into a descriptive word."""
    if value >= high:
        return "exceptional"
    elif value >= high - 20:
        return "high"
    elif value >= low + 20:
        return "moderate"
    elif value >= low:
        return "low"
    else:
        return "very low"


def _build_profile(row: dict) -> str:
    """Generate a rich text profile from a CSV row."""
    name = row.get("Name", "This Pokémon")
    type1 = row.get("Type 1", "").strip().title()
    type2 = row.get("Type 2", "").strip().title()
    types = [t for t in [type1, type2] if t]
    type_str = " and ".join(types) if types else "unknown"

    classification = row.get("Classification_info", "").replace("Pokémon", "").strip()

    try:
        hp      = int(float(row.get("HP", 0)))
        atk     = int(float(row.get("Attack", 0)))
        def_    = int(float(row.get("Defense", 0)))
        spatk   = int(float(row.get("Sp. Attack", 0)))
        spdef   = int(float(row.get("Sp. Defense", 0)))
        speed   = int(float(row.get("Speed", 0)))
        total   = int(float(row.get("Base_Stats", 0)))
    except (ValueError, TypeError):
        hp = atk = def_ = spatk = spdef = speed = total = 0

    # Determine stat personality
    is_fast     = speed >= 90
    is_slow     = speed <= 50
    is_bulky    = (hp + def_ + spdef) >= 210
    is_physical = atk > spatk
    is_special  = spatk > atk
    is_strong   = max(atk, spatk) >= 100
    is_fragile  = (def_ + spdef) <= 100

    # Role description
    if is_fast and is_strong and is_fragile:
        role = "a fast glass cannon sweeper"
        playstyle = "aggressive offensive players who want to outspeed and overpower opponents"
    elif is_bulky and is_slow:
        role = "a bulky defensive wall"
        playstyle = "defensive and patient players who prefer stalling and tanking damage"
    elif is_fast and is_bulky:
        role = "a versatile and fast tank"
        playstyle = "players who want both speed and durability in one package"
    elif is_strong and is_bulky:
        role = "a powerful and resilient attacker"
        playstyle = "players who want to hit hard while absorbing punishment"
    elif is_fast:
        role = "a speedy utility Pokémon"
        playstyle = "players who value speed and momentum in battle"
    elif is_bulky:
        role = "a defensive support Pokémon"
        playstyle = "strategic players who want a reliable wall and support anchor"
    else:
        role = "a balanced and versatile Pokémon"
        playstyle = "players who want a well-rounded team member"

    attack_style = "physical attacks" if is_physical else "special attacks" if is_special else "mixed offense"

    # Abilities
    abilities_raw = row.get("abilities", "")
    abilities = abilities_raw.replace("[", "").replace("]", "").replace("'", "").strip()
    ability_text = f"Its abilities include {abilities}." if abilities else ""

    # Weaknesses
    weak_to = []
    resistant_to = []
    immune_to = []
    for col, label in zip(_WEAKNESS_COLS, _WEAKNESS_TYPE_LABELS):
        try:
            mult = float(row.get(col, 1.0))
        except (ValueError, TypeError):
            mult = 1.0
        if mult == 0:
            immune_to.append(label)
        elif mult > 1:
            weak_to.append(label)
        elif mult < 1:
            resistant_to.append(label)

    weak_text = f"It is weak to {', '.join(weak_to[:4])} attacks." if weak_to else ""
    resist_text = f"It resists {', '.join(resistant_to[:4])} moves." if resistant_to else ""
    immune_text = f"It is immune to {', '.join(immune_to)} type moves." if immune_to else ""

    # Legendary/Mythical flags
    special_text = ""
    try:
        if int(float(row.get("Is_Legendary", 0))):
            special_text = f"{name} is a legendary Pokémon with exceptional power and rarity."
        elif int(float(row.get("Is_Mythical", 0))):
            special_text = f"{name} is a mythical Pokémon, extremely rare and powerful."
        elif int(float(row.get("Is_Ultra_Beast", 0))):
            special_text = f"{name} is an Ultra Beast, an alien and dangerously powerful entity."
    except (ValueError, TypeError):
        pass

    # Generation
    try:
        gen = int(float(row.get("gen", 1)))
        gen_text = f"It was introduced in Generation {gen}."
    except (ValueError, TypeError):
        gen_text = ""

    # Build profile text
    profile_parts = [
        f"{name} is {role} of the {type_str} type.",
        f"It is classified as a {classification} Pokémon." if classification else "",
        f"{name} excels with {attack_style} and suits {playstyle}.",
        f"It has {_stat_label(speed, 30, 100)} speed, {_stat_label(hp + def_ + spdef, 100, 260)} bulk, "
        f"and {_stat_label(max(atk, spatk), 50, 110)} offensive power.",
        f"Base stat total: {total}.",
        ability_text,
        weak_text,
        resist_text,
        immune_text,
        special_text,
        gen_text,
    ]

    return " ".join(p for p in profile_parts if p)


def _parse_types(row: dict) -> list:
    """Extract type list from a CSV row."""
    type1 = row.get("Type 1", "").strip().title()
    type2 = row.get("Type 2", "").strip().title()
    types = [t for t in [type1, type2] if t]
    return types if types else ["Normal"]


def load_profiles_from_csv(csv_path: str = None) -> dict:
    """
    Load all Pokémon from the CSV and return a POKEMON_PROFILES-compatible dict:
    {
        "Bulbasaur": {"id": 1, "types": ["Grass", "Poison"], "profile": "..."},
        ...
    }
    """
    path = csv_path or _CSV_PATH
    if not os.path.exists(path):
        raise FileNotFoundError(
            f"pokemon_data.csv not found at: {path}\n"
            "Please copy pokemon_data.csv into the pokeanalyzer/ folder."
        )

    profiles = {}
    with open(path, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            name = row.get("Name", "").strip()
            if not name:
                continue
            try:
                poke_id = int(float(row.get("ID", 0)))
            except (ValueError, TypeError):
                poke_id = 0

            try:
                gen = int(float(row.get("gen", 1)))
            except (ValueError, TypeError):
                gen = 1

            profiles[name] = {
                "id": poke_id,
                "types": _parse_types(row),
                "profile": _build_profile(row),
                "gen": gen,
            }

    return profiles


if __name__ == "__main__":
    # Quick test — run: python csv_loader.py
    profiles = load_profiles_from_csv()
    print(f"Loaded {len(profiles)} Pokémon profiles.")
    sample = list(profiles.items())[:3]
    for name, data in sample:
        print(f"\n--- {name} (#{data['id']}) ---")
        print(f"Types: {data['types']}")
        print(f"Profile: {data['profile'][:300]}...")
