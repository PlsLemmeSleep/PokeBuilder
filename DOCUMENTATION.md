# PokéAnalyzer — Documentation
## Gen 1 Pokémon Team Recommender using Text Analysis & Machine Learning

---

## 1. Purpose of the System

PokéAnalyzer is a Document/Text Analysis Machine Learning program that accepts 
natural language descriptions from a Pokémon trainer and recommends an optimized 
Gen 1 team of 6 Pokémon based on their described playstyle, preferred Pokémon, 
or current team.

It demonstrates the academic concepts of TF-IDF Vectorization and Cosine Similarity 
in a creative, real-world application while extending beyond basic score computation 
into intelligent, worded team recommendations.

---

## 2. Chosen Use Case

**Domain:** Pokémon game strategy and team building  
**Problem:** A trainer doesn't know what Pokémon to use and describes their preferences  
**Solution:** The system analyzes the text, matches it against Pokémon profiles, and 
recommends a diverse, well-reasoned team of 6 with explanations for each pick.

**Why this use case?**
- Pokémon profiles are rich descriptive text documents — ideal for TF-IDF analysis
- The output is meaningful and explainable (not just numbers)
- It demonstrates real document matching in a creative, memorable context
- Easy to demo with varied inputs

---

## 3. Model / Method Used

### Foundation: TF-IDF + Cosine Similarity

**TF-IDF (Term Frequency – Inverse Document Frequency)**
- Converts text into numerical vectors
- TF: how often a term appears in a document
- IDF: penalizes terms that appear in every document (common words)
- Result: distinctive, meaningful terms get higher weights
- Configuration used: bigrams (1-2 word phrases), sublinear TF scaling, English stopwords removed

**Cosine Similarity**
- Measures the angle between two TF-IDF vectors in high-dimensional space
- Score of 1.0 = identical direction (perfect match)
- Score of 0.0 = no relationship
- Chosen over Euclidean distance because it is length-invariant — a short input 
  matches just as well as a long one if the content is similar

### Extensions Beyond Basic Cosine Similarity

1. **Role Detection**  
   Keyword analysis detects playstyle roles (sweeper, tank, support, setup, balanced) 
   from the user's input, which shapes the intro recommendation text.

2. **Type Diversity Filter**  
   Instead of listing the top 6 scores blindly (which might all be the same type), 
   the system greedily selects Pokémon that introduce new type coverage, ensuring 
   a strategically diverse team.

3. **Key Concept Extraction**  
   TF-IDF is applied to the user's input alone to extract the most distinctive keywords, 
   which are displayed and used in the summary explanation.

4. **Named Pokémon Detection**  
   If the user explicitly names a Pokémon, the system detects it and adjusts its 
   recommendation narrative accordingly.

5. **Worded Output Generation**  
   Each Pokémon recommendation includes a natural language explanation: the confidence 
   level of the match, the Pokémon's role, and why it fits the user's described style.

---

## 4. Why We Chose This Method

TF-IDF + Cosine Similarity is the ideal foundation for this use case because:

- **The "documents" are Pokémon profiles** — rich descriptive text about each Pokémon's 
  role, strengths, and playstyle
- **The user's input is also a text document** — a description of their preferences
- **Cosine Similarity** measures how closely aligned the user's language is with 
  each Pokémon's profile language
- The method is **interpretable** — we can explain exactly why a Pokémon scored high
- It **scales well** — all 151 Gen 1 Pokémon are processed simultaneously

---

## 5. How the System Works (Step-by-Step)

```
User Input (text)
      ↓
[Role Detection] → Detects: sweeper, tank, support, setup, balanced
      ↓
[Named Pokémon Detection] → Finds any Pokémon explicitly mentioned
      ↓
[TF-IDF Vectorization]
  - Combines user input + all 151 Pokémon profiles into one corpus
  - Transforms each into a high-dimensional numerical vector
  - Uses bigrams and sublinear TF scaling
      ↓
[Cosine Similarity]
  - Computes similarity between user vector and each Pokémon vector
  - Produces a score from 0.0 to 1.0 for all 151 Pokémon
      ↓
[Ranking]
  - Sorts all Pokémon by similarity score (highest first)
      ↓
[Type Diversity Filter]
  - Greedily selects top-scoring Pokémon while ensuring type variety
  - Ensures the team of 6 covers as many types as possible
      ↓
[Output Generation]
  - Generates worded intro based on detected roles
  - Produces per-Pokémon natural language descriptions
  - Creates a summary with key concepts and type coverage
  - Displays bar chart (top 10 scores) and pie chart (type coverage)
```

---

## 6. What Makes the System Intelligent

- **It does not just output scores.** It produces worded recommendations, role 
  interpretations, and strategic team suggestions.
- **It understands context.** "I like tanks" vs "I want fast sweepers" produces 
  completely different team recommendations even if surface-level keywords are similar.
- **It balances strategy.** A team of 6 identical-type Pokémon is useless in battle. 
  The diversity filter mirrors real competitive team-building logic.
- **It explains its reasoning.** Every Pokémon recommendation includes a natural 
  language justification, not just a number.
- **It detects intent.** Mentioning a specific Pokémon name shifts the narrative 
  from "here's a team for your style" to "here's a team built around your anchor."

---

## 7. How to Interpret Outputs

### Match Score
- **25%+** → Excellent match — the Pokémon's description strongly aligns with your input
- **15–25%** → Strong match — significant overlap in described role and playstyle
- **8–15%** → Solid match — reasonable alignment
- **Below 8%** → Reasonable match — some shared concepts but more distant

### Detected Playstyle
The system detects roles (Sweeper, Tank, Support, Setup, Balanced) based on 
keywords in your input. These influence the recommendation narrative.

### Team Type Coverage
The pie chart shows what types your recommended team covers. A good team should 
cover many types to handle a variety of opponents.

### Top 10 Scores Bar Chart
Shows the full ranking of the most similar Pokémon — useful for understanding 
which Pokémon came close to making the team but were filtered out for type diversity.

---

## 8. Document Input (File Upload)

PokéAnalyzer accepts documents as input — not just typed text.

### Supported File Formats
| Format | Extension | How it's processed |
|--------|-----------|-------------------|
| Plain Text | `.txt` | Read directly as UTF-8 text |
| PDF Document | `.pdf` | Text extracted page-by-page using `pypdf` |
| Word Document | `.docx` | Paragraph text extracted using `python-docx` |

### How It Works
1. The user uploads a file using the **file uploader** at the top of the input section.
2. The system automatically extracts the text content from the document.
3. The extracted text is pre-filled into the text area — the user can review or edit it before analyzing.
4. The analysis then runs exactly as it would with typed text.

This means a trainer could write their team preferences in a Word document or PDF, upload it directly, and receive a full team recommendation — no copy-pasting required.

---

## 9. How to Run the Program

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
├── pokemon_data.py               ← Gen 1 Pokémon profile dataset (all 151)
├── requirements.txt              ← Python dependencies
├── DOCUMENTATION.md              ← This file
├── sample_inputs.txt             ← Sample .txt input for demo/testing
├── sample_trainer_profile.docx   ← Sample .docx input for demo/testing
└── sample_trainer_profile.pdf    ← Sample .pdf input for demo/testing
```

---

## 10. Sample Inputs to Try

- `"I love Gengar and want a fast offensive team that uses sleep moves"`
- `"Give me the most defensive team possible with lots of bulk and recovery"`
- `"I already have Snorlax and Tauros, help me fill the rest of the team"`
- `"I prefer Psychic types with high special attack and speed"`
- `"I want to build a balanced team with good type coverage for every situation"`
- `"I like status moves, paralysis, and controlling the pace of the battle"`

---

*PokéAnalyzer — Special Laboratory Report · Document/Text Analysis ML Program*  
*Pokémon and all related names are trademarks of Nintendo / Game Freak / The Pokémon Company.*
