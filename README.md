# PokéAnalyzer
### Gen 1 Pokémon Team Recommender — Document/Text Analysis ML Program

---

## What Is This?

PokéAnalyzer is a **Document/Text Analysis Machine Learning program** built for a Special Laboratory Report in our third-year CS class.

You describe your trainer playstyle, preferred Pokémon, or current team in plain English — and PokéAnalyzer uses **TF-IDF Vectorization + Cosine Similarity** to match your description against a database of all 151 Gen 1 Pokémon profiles and recommend the best team of 6 for you, with full worded explanations.

---

## How to Run

**Requirements:** Python 3.10+

```bash
pip install -r requirements.txt
streamlit run app.py
```

The app opens at `http://localhost:8501` in your browser.

---

## What It Does

- Accepts natural language trainer descriptions as input
- Applies TF-IDF vectorization and cosine similarity against 151 Pokémon text profiles
- Detects your playstyle role (sweeper, tank, support, setup, balanced)
- Builds a type-diverse team of 6 with a greedy diversity filter
- Generates **worded recommendations and explanations** for every pick
- Shows match scores, type effectiveness, team defence/coverage charts

---

## Files

```
pokeanalyzer/
├── app.py               ← Streamlit web UI
├── analyzer.py          ← ML backend (TF-IDF + Cosine Similarity engine)
├── pokemon_data.py      ← All 151 Gen 1 Pokémon text profiles
├── requirements.txt     ← Python dependencies
├── sample_inputs.txt    ← Sample test inputs used for demo
└── DOCUMENTATION.md     ← Full documentation (method, justification, outputs)
```

---

## Sample Inputs

See `sample_inputs.txt` for ready-to-use test descriptions. Examples:

- *"I love Gengar and want a fast offensive team that uses sleep moves"*
- *"Give me the most defensive team possible with bulk and recovery"*
- *"I already have Snorlax and Tauros, help me fill the rest of the team"*
- *"I prefer Psychic types with high special attack and speed"*

---

## Academic Foundation

**TF-IDF + Cosine Similarity** — extended with:
- Role detection (sweeper / tank / support / setup / balanced)
- Type diversity team-building filter
- Key concept extraction from user input
- Named Pokémon detection
- Natural language output generation

See `DOCUMENTATION.md` for the full technical explanation.

---

*Pokémon and all related names are trademarks of Nintendo / Game Freak / The Pokémon Company.*
