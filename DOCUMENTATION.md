# PokéTeamBuilder — Documentation
## Gen 1–9 Pokémon Team Recommender using Text Analysis & Machine Learning

---

## 1. Purpose of the System

PokéTeamBuilder is a Document/Text Analysis Machine Learning program that accepts
natural language descriptions from a Pokémon trainer and recommends an optimized
team of 6 Pokémon based on their described playstyle, preferred Pokémon, or current
team composition.

The system covers all **1,025 Pokémon across Generations 1 through 9**, sourced from
a structured CSV dataset that is automatically converted into rich text profiles for
TF-IDF analysis.

It demonstrates the academic concepts of TF-IDF Vectorization and Cosine Similarity
in a creative, real-world application while extending beyond basic score computation
into intelligent, worded team recommendations with type coverage analysis.

---

## 2. Chosen Use Case

**Domain:** Pokémon game strategy and team building
**Problem:** A trainer doesn't know what Pokémon to use and describes their preferences
**Solution:** The system analyzes the text, matches it against 1,025 Pokémon profiles,
and recommends a diverse, well-reasoned team of 6 with explanations for each pick.

**Why this use case?**
- Pokémon profiles are rich descriptive text documents — ideal for TF-IDF analysis
- The output is meaningful and explainable (not just numbers)
- It demonstrates real document matching in a creative, memorable context
- Scales across all 9 generations using a real dataset (1,025 Pokémon)
- Easy to demo with varied inputs and produces different teams every time

---

## 3. Model / Method Used

### Foundation: TF-IDF + Cosine Similarity

**TF-IDF (Term Frequency – Inverse Document Frequency)**
- Converts text into numerical vectors
- TF: how often a term appears in a document
- IDF: penalizes terms that appear across every document (common, generic words)
- Result: distinctive, meaningful terms get higher weights
- Configuration used: bigrams (1–2 word phrases), sublinear TF scaling, English stopwords removed

**Why TF-IDF over other approaches?**

TF-IDF was chosen over simpler methods like raw word counting because it automatically
down-weights generic words that appear everywhere (e.g., "Pokémon", "move", "type")
and up-weights terms that are distinctive to specific profiles (e.g., "glass cannon",
"special attacker", "sleep powder", "bulk"). This makes the matching more meaningful —
a trainer who says "I want a tank" gets matched to Pokémon whose profiles heavily feature
bulky, defensive language, not just any profile that happens to contain the word "tank" once.

Sublinear TF scaling (`log(1 + tf)` instead of raw `tf`) was applied to prevent a single
repeated term from dominating the vector. Bigrams (`ngram_range=(1,2)`) were included
so that compound concepts like "glass cannon", "swords dance", or "special attack" are
treated as single meaningful features rather than being split into individual words.

**Cosine Similarity**
- Measures the angle between two TF-IDF vectors in high-dimensional space
- Score of 1.0 = identical direction (perfect match)
- Score of 0.0 = no relationship

**Why Cosine Similarity over Euclidean Distance?**

Cosine Similarity is **length-invariant** — the length (norm) of the vector does not
affect the similarity score, only the direction does. This means a trainer who writes
a short two-sentence input gets matched just as accurately as one who writes a
five-paragraph description, because cosine similarity normalizes for document length.
Euclidean distance, by contrast, is sensitive to vector magnitude, which would
systematically penalize shorter inputs and produce biased results.

---

## 4. Extensions Beyond Basic Cosine Similarity

The system does not stop at computing a similarity score. Five intelligent extensions
were built on top of the core TF-IDF + Cosine Similarity foundation:

### 4.1 Role Detection
Keyword analysis scans the user's input for playstyle role signals:
- **Sweeper** — "fast", "speed", "glass cannon", "outspeed", "hit hard"
- **Tank** — "bulky", "wall", "resilient", "take hits", "absorb"
- **Support** — "status", "paralyze", "toxic", "stall", "disrupt"
- **Setup** — "swords dance", "amnesia", "boost", "power up"
- **Balanced** — "versatile", "coverage", "well-rounded", "flexible"

Detected roles shape the introductory recommendation text so the output feels
tailored to what the trainer actually described, not generic.

### 4.2 Type Diversity Filter
Instead of listing the top 6 similarity scores blindly (which might all be Fire types),
the system uses a **greedy type diversity algorithm**: it iterates through the ranked
list and only adds a Pokémon to the team if it introduces at least one new type not
already represented. This mirrors real competitive team-building logic where type
overlap creates exploitable weaknesses. A team of six identical types is strategically
useless regardless of their individual scores.

### 4.3 Key Concept Extraction
TF-IDF is applied a second time — this time to the user's input in isolation — to
extract the most distinctive keywords from their description. These keywords are
displayed in the summary and used to explain what drove the recommendations. This
makes the output interpretable rather than just a ranked list.

### 4.4 Named Pokémon Detection
If the user explicitly names a Pokémon in their input (e.g., "I love Gengar" or "I
already have Lucario"), the system detects it and shifts the recommendation narrative
from "here's a team for your style" to "here's a team built around your anchor
Pokémon." This makes the output context-aware and responsive to specific intent.

### 4.5 Type Effectiveness Analysis
For each recommended Pokémon, the system computes a full type effectiveness table
using the modern (Gen 6+) type chart, covering all 18 types including Dark, Steel,
and Fairy. This tells the trainer at a glance which attacking types are super effective,
resisted, or have no effect against each team member — a genuine strategic tool,
not just a display feature.

---

## 5. Why We Chose This Method

TF-IDF + Cosine Similarity is the ideal foundation for this use case because:

- **The "documents" are Pokémon profiles** — auto-generated rich text descriptions
  for all 1,025 Pokémon covering their role, stats personality, abilities, type
  coverage, and weaknesses
- **The user's input is also a text document** — a natural language description of
  their preferences and playstyle
- **Cosine Similarity** measures how closely the user's language aligns with each
  Pokémon's profile language — a genuinely semantic comparison
- The method is **interpretable** — we can extract which keywords drove the score
- It **scales** — all 1,025 Pokémon are processed simultaneously in a single matrix
  operation, making it efficient even at this scale

---

## 6. How the System Works (Step-by-Step)

```
User Input (text or uploaded document: .txt / .pdf / .docx)
      ↓
[Document Extraction] → Text extracted from uploaded file if applicable
      ↓
[Role Detection] → Detects: sweeper, tank, support, setup, balanced
      ↓
[Named Pokémon Detection] → Finds any Pokémon explicitly mentioned
      ↓
[Key Concept Extraction] → TF-IDF on user input alone → top keywords
      ↓
[TF-IDF Vectorization]
  - Combines user input + all 1,025 Pokémon profiles into one corpus
  - Transforms each into a high-dimensional numerical vector
  - Uses bigrams and sublinear TF scaling
      ↓
[Cosine Similarity]
  - Computes similarity between user vector and each Pokémon vector
  - Produces a score from 0.0 to 1.0 for all 1,025 Pokémon
      ↓
[Ranking]
  - Sorts all Pokémon by similarity score (highest first)
      ↓
[Type Diversity Filter]
  - Greedily selects top-scoring Pokémon while ensuring type variety
  - Ensures the team of 6 covers as many types as possible
      ↓
[Output Generation]
  - Generates worded intro based on detected roles and named Pokémon
  - Produces per-Pokémon natural language descriptions with confidence level
  - Shows Generation number for each recommended Pokémon
  - Creates a summary with key concepts and type coverage
  - Displays bar chart (top 10 scores) and pie chart (type coverage)
  - Renders full type effectiveness table for strategic analysis
```

---

## 7. Dataset: From CSV to TF-IDF Profiles

The system uses a real Pokémon dataset (`pokemon_data.csv`) covering all 1,025
Pokémon (Gen 1–9) with structured numerical and categorical data including:
base stats (HP, Attack, Defense, Sp. Attack, Sp. Defense, Speed), types, abilities,
classification, height, weight, capture rate, type weakness multipliers, and
generation flags (Legendary, Mythical, Ultra Beast).

**The Challenge:** TF-IDF requires text documents. Raw numbers cannot be
vectorized meaningfully.

**The Solution — `csv_loader.py`:** A custom profile generator reads each row
of the CSV and converts the structured data into a rich natural language description:

```
"Garchomp is a fast glass cannon sweeper of the Dragon and Ground type.
It is classified as a Mach Pokémon. Garchomp excels with physical attacks
and suits aggressive offensive players who want to outspeed and overpower
opponents. It has exceptional speed, high bulk, and exceptional offensive
power. Base stat total: 600. Its abilities include Sand Veil; Rough Skin.
It is weak to Ice, Dragon, Fairy attacks. It resists Fire, Poison, Rock moves.
It was introduced in Generation 4."
```

This profile generation approach means the system is **not limited to Gen 1** —
any future dataset expansion simply requires updating the CSV.

---

## 8. What Makes the System Intelligent

- **It does not just output scores.** It produces worded recommendations, role
  interpretations, and strategic team suggestions with confidence labels.
- **It understands context.** "I like tanks" vs "I want fast sweepers" produces
  completely different team recommendations even if surface-level keywords overlap.
- **It balances strategy.** A team of 6 identical-type Pokémon is useless in battle.
  The diversity filter mirrors real competitive team-building logic.
- **It explains its reasoning.** Every Pokémon recommendation includes a natural
  language justification — not just a number.
- **It detects intent.** Mentioning a specific Pokémon name shifts the narrative
  from "here's a team for your style" to "here's a team built around your anchor."
- **It covers all 9 generations.** The CSV-driven profile system scales beyond Gen 1
  without requiring manual data entry for each Pokémon.
- **It computes type matchups.** The type effectiveness table gives trainers real
  strategic information they can use in battle decisions.

---

## 9. How to Interpret Outputs

### Match Score
- **25%+** → Excellent match — the Pokémon's description strongly aligns with your input
- **15–25%** → Strong match — significant overlap in described role and playstyle
- **8–15%** → Solid match — reasonable alignment
- **Below 8%** → Reasonable match — some shared concepts but more distant

### Detected Playstyle
The system detects roles (Sweeper, Tank, Support, Setup, Balanced) based on
keywords in your input. These influence the recommendation narrative.

### Generation Label
Each slot card displays the generation the Pokémon was introduced in (Gen 1–9),
giving the trainer context on which era of the game each pick comes from.

### Team Type Coverage
The pie chart shows what types your recommended team covers. A good team should
cover many types to handle a variety of opponents.

### Top 10 Scores Bar Chart
Shows the full ranking of the most similar Pokémon — useful for understanding
which Pokémon came close to making the team but were filtered out for type diversity.

### Type Effectiveness Table
For each Pokémon in the recommended team, a full table shows how every attacking
type interacts with that Pokémon's defenses — super effective (2×, 4×), resisted
(½×, ¼×), or immune (0×).

---

## 10. Document Input (File Upload)

PokéTeamBuilder accepts documents as input — not just typed text.

### Supported File Formats
| Format | Extension | How it's processed |
|--------|-----------|-------------------|
| Plain Text | `.txt` | Read directly as UTF-8 text |
| PDF Document | `.pdf` | Text extracted page-by-page using `pypdf` |
| Word Document | `.docx` | Paragraph text extracted using `python-docx` |

### How It Works
1. The user uploads a file using the **file uploader** at the top of the input section.
2. The system automatically extracts the text content from the document.
3. The extracted text is pre-filled into the text area — the user can review or edit
   it before analyzing.
4. The analysis then runs exactly as it would with typed text.

This means a trainer could write their team preferences in a Word document or PDF,
upload it directly, and receive a full team recommendation — no copy-pasting required.

---

## 11. How to Run the Program

### Requirements
- Python 3.10+
- Install dependencies: `pip install -r requirements.txt`

### Run
```bash
streamlit run app.py
```

The app will open at `http://localhost:8501` in your browser.

### Files
```
pokeanalyzer/
├── app.py                        ← Streamlit web UI
├── analyzer.py                   ← ML backend (TF-IDF + Cosine Similarity engine)
├── csv_loader.py                 ← Reads CSV and auto-generates Pokémon text profiles
├── pokemon_data.py               ← Loads POKEMON_PROFILES from csv_loader
├── pokemon_data.csv              ← Full 1,025 Pokémon dataset (Gen 1–9)
├── requirements.txt              ← Python dependencies
├── DOCUMENTATION.md              ← This file
├── sample_inputs.txt             ← Sample .txt inputs for demo/testing (Gen 1–9)
├── sample_trainer_profile.docx   ← Sample .docx input for demo/testing
└── sample_trainer_profile.pdf    ← Sample .pdf input for demo/testing
```

---

## 12. Sample Inputs to Try

- `"I love Gengar and want a fast offensive team that uses sleep moves"`
- `"Give me the most defensive team possible with lots of bulk and recovery"`
- `"I already have Lucario and Garchomp, help me fill the rest of the team"`
- `"I prefer Fairy and Psychic types with high special attack and speed"`
- `"I want to build a balanced team with good type coverage for every situation"`
- `"I like status moves, paralysis, and controlling the pace of the battle"`
- `"Build me a team of Dragon types and pseudo-legendaries from all generations"`
- `"I want Greninja and Iron Valiant on my team with fast special attackers"`

---

*PokéTeamBuilder — Special Laboratory Report · Document/Text Analysis ML Program*
*Pokémon and all related names are trademarks of Nintendo / Game Freak / The Pokémon Company.*
