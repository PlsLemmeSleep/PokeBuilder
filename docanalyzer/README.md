# ScholarLens — Intelligent Document Relevance Analyzer

## Overview
ScholarLens is an intelligent text analysis system that accepts multiple documents,
analyzes them against a query using a hybrid ML approach, and produces ranked,
written recommendations — not just numerical scores.

---

## How to Run

### 1. Install Dependencies
```
pip install -r requirements.txt
```

### 2. Web Interface (Recommended)
```
python app.py
```
Then open your browser to: http://localhost:5000

### 3. Command Line Interface (CLI)
```
# Run the built-in demo
python cli.py --demo

# Analyze with a text query
python cli.py --query "deep learning for medical imaging" --docs doc1.txt doc2.pdf

# Analyze with a query file
python cli.py --query-file my_query.txt --docs paper1.txt paper2.pdf paper3.docx
```

---

## System Architecture

```
Input (query + documents)
        │
        ▼
┌─────────────────────┐
│   Text Extraction   │  Supports .txt, .pdf, .docx
└──────────┬──────────┘
           │
           ▼
┌─────────────────────┐
│   Preprocessing     │  Stopword removal, lowercasing, normalization
└──────────┬──────────┘
           │
           ├─────────────────────────────────┐
           ▼                                 ▼
┌─────────────────────┐          ┌─────────────────────┐
│  TF-IDF Vectorizer  │          │  TF-IDF + SVD (LSA) │
│  Cosine Similarity  │          │  Latent Semantic     │
│  (Surface-level)    │          │  Analysis (Semantic) │
└──────────┬──────────┘          └──────────┬──────────┘
           │                                │
           └──────────────┬─────────────────┘
                          ▼
              ┌─────────────────────┐
              │   Hybrid Scoring    │  40% Cosine + 60% LSA
              └──────────┬──────────┘
                         │
                         ▼
              ┌─────────────────────┐
              │  Extended Analysis  │
              │  - Keyword Extract  │
              │  - Topic Detection  │
              │  - Gap Analysis     │
              │  - Readability      │
              └──────────┬──────────┘
                         │
                         ▼
              ┌─────────────────────┐
              │  Ranked Results +   │
              │  Written            │
              │  Recommendations    │
              └─────────────────────┘
```

---

## Intelligence Layers Explained

### Layer 1 — TF-IDF Cosine Similarity (Foundation)
- Converts documents to TF-IDF vectors
- Measures surface-level keyword overlap between query and documents
- Good for catching exact keyword matches

### Layer 2 — Latent Semantic Analysis / LSA (Extension)
- Applies Singular Value Decomposition (SVD) on the TF-IDF matrix
- Reduces the document space to a lower-dimensional "concept space"
- Captures hidden/latent topic relationships even when exact words differ
- A document about "myocardial infarction" will match a query about "heart attack"

### Layer 3 — Hybrid Scoring
- Combines Cosine (40%) and LSA (60%) into a single relevance score
- LSA weighted higher because semantic understanding is more valuable

### Layer 4 — Keyword Extraction
- Computes per-document TF-IDF scores to identify the most distinctive keywords
- Shows which terms are most representative of each document

### Layer 5 — Topic Detection
- Uses a curated seed vocabulary across 10 academic/technical domains
- Tags each document with its most likely topics

### Layer 6 — Gap Analysis
- Compares query keywords vs document keywords
- Identifies: shared concepts, missing coverage, and extra content

### Layer 7 — Readability Scoring
- Approximates Flesch Reading Ease score
- Helps users understand the accessibility of each document

### Layer 8 — Written Recommendation
- Synthesizes all analysis into a human-readable interpretation
- Assigns a verdict: Highly Relevant / Relevant / Partially Relevant / Weakly Relevant / Not Relevant

---

## File Structure
```
scholarlens/
├── analyzer.py          ← Core ML engine (TF-IDF, LSA, keywords, topics, gaps)
├── app.py               ← Flask web application
├── cli.py               ← Command line interface
├── requirements.txt     ← Python dependencies
├── templates/
│   └── index.html       ← Web UI (single-page application)
├── uploads/             ← Temporary file storage (auto-cleaned)
└── sample_docs/
    ├── sample_query.txt
    ├── sample_deep_learning_medical.txt
    ├── sample_nlp_sentiment.txt
    ├── sample_image_segmentation.txt
    └── sample_finance_trading.txt
```

---

## Why This Approach?

Plain cosine similarity compares documents at the surface level — if two documents use
different words for the same concept, they score low even when they're semantically related.

LSA solves this by discovering latent "topics" hidden in the word-document matrix.
Through SVD decomposition, it finds that words like "neural", "CNN", "deep" and
"convolutional" all map to a similar latent concept — allowing richer matching.

The hybrid score combines the precision of keyword-level cosine similarity with the
breadth of semantic LSA matching, giving a more balanced and intelligent relevance metric.

---

## Supported File Types
- `.txt` — Plain text
- `.pdf` — PDF documents (text-based)
- `.docx` — Microsoft Word documents
