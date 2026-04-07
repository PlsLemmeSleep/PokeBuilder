"""
PokéAnalyzer - ML Backend Engine
=================================
Uses TF-IDF Vectorization + Cosine Similarity to analyze user input
and recommend the best Pokémon team based on their described playstyle,
preferred Pokémon, or current team description.

Supports Gen 1–9 (1025 Pokémon) when pokemon_data.csv is present,
or falls back to the built-in 151 Gen 1 profiles.

Academic Foundation: TF-IDF + Cosine Similarity
Extensions:
  - Multi-document scoring and ranking
  - Type-based team diversity balancing
  - Role detection (tank, sweeper, support, etc.)
  - Worded intelligent output generation
"""

import re
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np
from pokemon_data import POKEMON_PROFILES



# ─── Role Keywords ────────────────────────────────────────────────────────────
ROLE_KEYWORDS = {
    "sweeper":   ["fast", "speed", "quick", "sweep", "offensive", "attacker", "glass cannon",
                  "aggressive", "hit hard", "hard hitting", "one shot", "ko", "outspeed"],
    "tank":      ["bulky", "tank", "wall", "defensive", "durable", "survive", "bulk", "sponge",
                  "tough", "resilient", "hard to kill", "withstand", "take hits", "absorb"],
    "support":   ["support", "status", "sleep", "paralyze", "toxic", "utility", "heal",
                  "recover", "slow", "control", "disrupt", "stall", "cripple", "powder"],
    "setup":     ["setup", "boost", "amnesia", "swords dance", "agility", "sweep after",
                  "set up", "power up", "stat boost", "sharpen"],
    "balanced":  ["balanced", "well-rounded", "versatile", "flexible", "all-around",
                  "coverage", "mixed", "reliable", "consistent"],
}

TYPE_NAMES = [
    "fire", "water", "grass", "electric", "psychic", "ice", "fighting",
    "ground", "rock", "flying", "bug", "poison", "normal", "ghost", "dragon",
    "dark", "steel", "fairy"
]

# Modern type chart (Gen 6+): attacker_type -> {defender_type -> multiplier}
# Only non-1x entries listed; missing = 1x
_GEN1_TYPE_CHART = {
    "fire":      {"grass": 2, "ice": 2, "bug": 2, "steel": 2, "water": 0.5, "fire": 0.5, "rock": 0.5, "dragon": 0.5},
    "water":     {"fire": 2, "ground": 2, "rock": 2, "water": 0.5, "grass": 0.5, "dragon": 0.5},
    "grass":     {"water": 2, "ground": 2, "rock": 2, "fire": 0.5, "grass": 0.5, "poison": 0.5, "flying": 0.5, "bug": 0.5, "dragon": 0.5, "steel": 0.5},
    "electric":  {"water": 2, "flying": 2, "grass": 0.5, "electric": 0.5, "dragon": 0.5, "ground": 0},
    "psychic":   {"fighting": 2, "poison": 2, "psychic": 0.5, "dark": 0, "steel": 0.5},
    "ice":       {"grass": 2, "ground": 2, "flying": 2, "dragon": 2, "water": 0.5, "ice": 0.5, "steel": 0.5, "fire": 0.5},
    "fighting":  {"normal": 2, "ice": 2, "rock": 2, "dark": 2, "steel": 2, "poison": 0.5, "bug": 0.5, "psychic": 0.5, "flying": 0.5, "fairy": 0.5, "ghost": 0},
    "ground":    {"fire": 2, "electric": 2, "poison": 2, "rock": 2, "steel": 2, "grass": 0.5, "bug": 0.5, "flying": 0},
    "rock":      {"fire": 2, "ice": 2, "flying": 2, "bug": 2, "fighting": 0.5, "ground": 0.5, "steel": 0.5},
    "flying":    {"grass": 2, "fighting": 2, "bug": 2, "electric": 0.5, "rock": 0.5, "steel": 0.5},
    "bug":       {"grass": 2, "psychic": 2, "dark": 2, "fire": 0.5, "flying": 0.5, "fighting": 0.5, "ghost": 0.5, "steel": 0.5, "fairy": 0.5},
    "poison":    {"grass": 2, "fairy": 2, "poison": 0.5, "ground": 0.5, "rock": 0.5, "ghost": 0.5, "steel": 0},
    "normal":    {"rock": 0.5, "steel": 0.5, "ghost": 0},
    "ghost":     {"normal": 0, "ghost": 2, "psychic": 2, "dark": 0.5},
    "dragon":    {"dragon": 2, "steel": 0.5, "fairy": 0},
    "dark":      {"psychic": 2, "ghost": 2, "fighting": 0.5, "dark": 0.5, "fairy": 0.5},
    "steel":     {"ice": 2, "rock": 2, "fairy": 2, "fire": 0.5, "water": 0.5, "electric": 0.5, "steel": 0.5},
    "fairy":     {"fighting": 2, "dragon": 2, "dark": 2, "fire": 0.5, "poison": 0.5, "steel": 0.5},
}


def get_type_effectiveness(defending_types: list[str]) -> dict[str, float]:
    """
    Compute effectiveness of each attacking type against a Pokémon
    with the given defending types.
    Returns a dict of {attacking_type: multiplier}.
    """
    result = {}
    for atk_type in TYPE_NAMES:
        multiplier = 1.0
        for def_type in defending_types:
            multiplier *= _GEN1_TYPE_CHART.get(atk_type, {}).get(def_type.lower(), 1.0)
        result[atk_type] = multiplier
    return result


def extract_roles(text: str) -> list[str]:
    """Detect which playstyle roles the user is describing."""
    text_lower = text.lower()
    detected = []
    for role, keywords in ROLE_KEYWORDS.items():
        if any(kw in text_lower for kw in keywords):
            detected.append(role)
    return detected if detected else ["balanced"]


def extract_mentioned_types(text: str) -> list[str]:
    """Pull out any Pokémon types mentioned in user input."""
    text_lower = text.lower()
    return [t for t in TYPE_NAMES if t in text_lower]


def extract_mentioned_pokemon(text: str) -> list[str]:
    """Find any Pokémon names explicitly mentioned in the user's text."""
    mentioned = []
    for name in POKEMON_PROFILES:
        if name.lower() in text.lower():
            mentioned.append(name)
    return mentioned


def score_pokemon(user_input: str) -> list[dict]:
    """
    Core ML function:
    1. Build a TF-IDF matrix from all Pokémon profiles + user input
    2. Compute cosine similarity between user input and each profile
    3. Return ranked list of Pokémon with scores
    """
    names = list(POKEMON_PROFILES.keys())
    profiles = [POKEMON_PROFILES[n]["profile"] for n in names]

    # Fit TF-IDF on all profiles + user input combined
    corpus = profiles + [user_input]
    vectorizer = TfidfVectorizer(
        stop_words="english",
        ngram_range=(1, 2),       # unigrams and bigrams
        min_df=1,
        sublinear_tf=True         # log normalization for term frequency
    )
    tfidf_matrix = vectorizer.fit_transform(corpus)

    # User vector is the last row
    user_vector = tfidf_matrix[-1]
    pokemon_matrix = tfidf_matrix[:-1]

    # Cosine similarity between user input and each Pokémon profile
    similarities = cosine_similarity(user_vector, pokemon_matrix).flatten()

    results = []
    for i, name in enumerate(names):
        results.append({
            "name": name,
            "score": float(similarities[i]),
            "types": POKEMON_PROFILES[name]["types"],
            "id": POKEMON_PROFILES[name]["id"],
            "profile": POKEMON_PROFILES[name]["profile"],
            "gen": POKEMON_PROFILES[name].get("gen", 1),
        })

    results.sort(key=lambda x: x["score"], reverse=True)
    return results


def get_top_keywords(user_input: str, top_n: int = 5) -> list[str]:
    """Extract the most important TF-IDF keywords from user input."""
    vectorizer = TfidfVectorizer(stop_words="english", ngram_range=(1, 2))
    tfidf = vectorizer.fit_transform([user_input])
    feature_names = vectorizer.get_feature_names_out()
    scores = tfidf.toarray()[0]
    top_indices = scores.argsort()[::-1][:top_n]
    return [feature_names[i] for i in top_indices if scores[i] > 0]


def build_diverse_team(ranked: list[dict], team_size: int = 6) -> list[dict]:
    """
    Select a team of 6 from the ranked list while ensuring:
    - No duplicate types (type diversity)
    - Mix of roles if possible
    - Picks the highest-scoring Pokémon per unique type coverage
    """
    team = []
    used_types = set()

    for pokemon in ranked:
        if len(team) >= team_size:
            break
        types = tuple(sorted(pokemon["types"]))
        # Allow a pokemon if it introduces at least one new type
        new_types = set(pokemon["types"]) - used_types
        if new_types or len(team) < 2:
            team.append(pokemon)
            used_types.update(pokemon["types"])

    # If we still don't have 6, fill from remaining
    if len(team) < team_size:
        for pokemon in ranked:
            if len(team) >= team_size:
                break
            if pokemon not in team:
                team.append(pokemon)

    return team[:team_size]


def describe_role(pokemon_name: str, score: float, roles: list[str]) -> str:
    """Generate a natural language description of why a Pokémon was selected."""
    profile = POKEMON_PROFILES[pokemon_name]["profile"]
    types = POKEMON_PROFILES[pokemon_name]["types"]
    type_str = "/".join(types)

    # Pull first sentence of profile as a summary
    first_sentence = profile.strip().split(".")[0].strip()

    confidence = (
        "an excellent" if score > 0.25 else
        "a strong" if score > 0.15 else
        "a solid" if score > 0.08 else
        "a reasonable"
    )

    return f"{pokemon_name} ({type_str}) — {confidence} match. {first_sentence}."


def analyze(user_input: str) -> dict:
    """
    Full analysis pipeline. Returns structured result with:
    - Detected roles / playstyle
    - Mentioned Pokémon
    - Recommended team of 6
    - Similarity scores
    - Worded interpretation and reasoning
    """
    roles = extract_roles(user_input)
    mentioned_types = extract_mentioned_types(user_input)
    mentioned_pokemon = extract_mentioned_pokemon(user_input)
    keywords = get_top_keywords(user_input)

    ranked = score_pokemon(user_input)
    team = build_diverse_team(ranked, team_size=6)

    # Generate worded output
    role_str = ", ".join(roles).title()

    # Interpretation header
    if mentioned_pokemon:
        anchor = mentioned_pokemon[0]
        intro = (
            f"You mentioned **{anchor}** as a key Pokémon. "
            f"PokéAnalyzer has built a team around its role and complemented it with "
            f"Pokémon that share similar traits while covering type gaps."
        )
    elif "tank" in roles or "defensive" in roles:
        intro = (
            "Your input signals a **defensive and methodical playstyle**. "
            "PokéAnalyzer has prioritized bulky, durable Pokémon that can take hits "
            "and outlast opponents."
        )
    elif "sweeper" in roles or "offensive" in roles:
        intro = (
            "Your input signals an **aggressive, offensive playstyle**. "
            "PokéAnalyzer has selected fast and hard-hitting Pokémon that can "
            "overpower opponents before they get a chance to respond."
        )
    elif "support" in roles:
        intro = (
            "Your input signals a **support and control playstyle**. "
            "PokéAnalyzer has selected Pokémon with strong status moves, "
            "utility, and disruption capabilities."
        )
    else:
        intro = (
            "Based on your input, PokéAnalyzer has assembled a **balanced and versatile team** "
            "that can handle a wide variety of battle scenarios."
        )

    # Per-pokemon reasoning
    team_descriptions = []
    for i, p in enumerate(team):
        desc = describe_role(p["name"], p["score"], roles)
        effectiveness = get_type_effectiveness(p["types"])
        team_descriptions.append({
            "slot": i + 1,
            "name": p["name"],
            "types": p["types"],
            "score": round(p["score"] * 100, 2),
            "description": desc,
            "id": p["id"],
            "gen": p.get("gen", 1),
            "effectiveness": effectiveness,
        })

    # Overall recommendation summary
    top_types = []
    for p in team:
        for t in p["types"]:
            if t not in top_types:
                top_types.append(t)

    summary = (
        f"Your recommended team covers **{len(top_types)} type(s)**: "
        f"{', '.join(top_types)}. "
        f"The team was assembled based on a detected playstyle of **{role_str}**, "
        f"with key concepts like *{', '.join(keywords[:3])}* driving the analysis. "
        f"Each Pokémon was ranked using TF-IDF vectorization and Cosine Similarity "
        f"against a database of {len(POKEMON_PROFILES)} Gen 1 Pokémon profiles."
    )

    return {
        "intro": intro,
        "detected_roles": roles,
        "detected_types": mentioned_types,
        "mentioned_pokemon": mentioned_pokemon,
        "key_concepts": keywords,
        "team": team_descriptions,
        "summary": summary,
        "top_ranked": [{"name": r["name"], "score": round(r["score"] * 100, 2)} for r in ranked[:10]],
    }


if __name__ == "__main__":
    # Quick test
    test_input = "I love Gengar and I want a fast offensive team that can put enemies to sleep and hit hard with special attacks"
    result = analyze(test_input)
    print("Detected Roles:", result["detected_roles"])
    print("Team:")
    for p in result["team"]:
        print(f"  {p['slot']}. {p['name']} ({'/'.join(p['types'])}) — Score: {p['score']}%")
    print("\nSummary:", result["summary"])
