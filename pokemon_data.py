"""
Pokémon Dataset
Loads all 1025 Pokémon profiles from pokemon_data.csv via csv_loader.
"""

from csv_loader import load_profiles_from_csv

POKEMON_PROFILES = load_profiles_from_csv()
