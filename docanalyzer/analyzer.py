"""
SCHOLAR LENS - Intelligent Document Relevance Analyzer
Core ML Engine: TF-IDF + Cosine Similarity + Extended Intelligence Layer
"""

import re
import math
import numpy as np
from collections import Counter
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from sklearn.decomposition import TruncatedSVD
from sklearn.preprocessing import normalize


# ─────────────────────────────────────────────
# STOPWORDS (built-in, no NLTK required)
# ─────────────────────────────────────────────
STOPWORDS = set([
    "a","about","above","after","again","against","all","am","an","and","any","are","aren't",
    "as","at","be","because","been","before","being","below","between","both","but","by",
    "can't","cannot","could","couldn't","did","didn't","do","does","doesn't","doing","don't",
    "down","during","each","few","for","from","further","get","got","had","hadn't","has",
    "hasn't","have","haven't","having","he","he'd","he'll","he's","her","here","here's",
    "hers","herself","him","himself","his","how","how's","i","i'd","i'll","i'm","i've","if",
    "in","into","is","isn't","it","it's","its","itself","let's","me","more","most","mustn't",
    "my","myself","no","nor","not","of","off","on","once","only","or","other","ought","our",
    "ours","ourselves","out","over","own","same","shan't","she","she'd","she'll","she's",
    "should","shouldn't","so","some","such","than","that","that's","the","their","theirs",
    "them","themselves","then","there","there's","these","they","they'd","they'll","they're",
    "they've","this","those","through","to","too","under","until","up","very","was","wasn't",
    "we","we'd","we'll","we're","we've","were","weren't","what","what's","when","when's",
    "where","where's","which","while","who","who's","whom","why","why's","will","with",
    "won't","would","wouldn't","you","you'd","you'll","you're","you've","your","yours",
    "yourself","yourselves","also","however","therefore","thus","hence","whereas","whereby",
    "furthermore","moreover","nevertheless","nonetheless","although","though","since","using",
    "used","use","within","without","across","among","based","may","might","shall","can",
    "said","per","et","al","fig","table","section","paper","study","research","approach",
    "method","result","results","show","shows","shown","propose","proposed","present",
    "work","works","two","three","four","five","one","new","high","low","large","small",
])


# ─────────────────────────────────────────────
# TEXT EXTRACTION
# ─────────────────────────────────────────────
def extract_text_from_file(filepath):
    """Extract raw text from .txt, .pdf, or .docx files."""
    ext = filepath.rsplit('.', 1)[-1].lower()

    if ext == 'txt':
        with open(filepath, 'r', encoding='utf-8', errors='ignore') as f:
            return f.read()

    elif ext == 'pdf':
        try:
            import PyPDF2
            text = []
            with open(filepath, 'rb') as f:
                reader = PyPDF2.PdfReader(f)
                for page in reader.pages:
                    text.append(page.extract_text() or '')
            return '\n'.join(text)
        except Exception as e:
            return f"[PDF extraction error: {e}]"

    elif ext == 'docx':
        try:
            from docx import Document
            doc = Document(filepath)
            return '\n'.join([p.text for p in doc.paragraphs])
        except Exception as e:
            return f"[DOCX extraction error: {e}]"

    return ""


# ─────────────────────────────────────────────
# TEXT PREPROCESSING
# ─────────────────────────────────────────────
def preprocess(text):
    """Clean and normalize text."""
    text = text.lower()
    text = re.sub(r'[^a-z\s]', ' ', text)
    tokens = text.split()
    tokens = [t for t in tokens if t not in STOPWORDS and len(t) > 2]
    return ' '.join(tokens)


def tokenize(text):
    """Simple tokenizer returning a list of meaningful words."""
    text = text.lower()
    text = re.sub(r'[^a-z\s]', ' ', text)
    return [t for t in text.split() if t not in STOPWORDS and len(t) > 2]


# ─────────────────────────────────────────────
# KEYWORD EXTRACTION (TF-IDF based)
# ─────────────────────────────────────────────
def extract_keywords(text, top_n=10):
    """Extract top N meaningful keywords using TF-IDF on single document."""
    tokens = tokenize(text)
    if not tokens:
        return []

    freq = Counter(tokens)
    total = len(tokens)

    # TF
    tf = {word: count / total for word, count in freq.items()}

    # IDF approximation (log-based inverse frequency within document)
    # For single-doc keyword extraction, we use log(total/freq) as a proxy
    scored = {}
    for word, count in freq.items():
        idf = math.log((total + 1) / (count + 1)) + 1
        scored[word] = tf[word] * idf

    sorted_keywords = sorted(scored.items(), key=lambda x: x[1], reverse=True)
    return [word for word, score in sorted_keywords[:top_n]]


# ─────────────────────────────────────────────
# TOPIC DETECTION (rule-based + keyword clustering)
# ─────────────────────────────────────────────
TOPIC_SEEDS = {
    "Machine Learning & AI": ["neural", "learning", "classification", "training", "model", "deep",
                               "algorithm", "prediction", "accuracy", "dataset", "feature", "layer",
                               "network", "gradient", "optimizer", "inference", "transformer"],
    "Natural Language Processing": ["text", "language", "nlp", "sentiment", "corpus", "token",
                                     "embedding", "word", "sentence", "parsing", "semantic",
                                     "syntax", "translation", "summarization", "named", "entity"],
    "Computer Vision": ["image", "pixel", "detection", "segmentation", "recognition", "visual",
                         "convolutional", "object", "camera", "video", "face", "annotation"],
    "Data Science & Analytics": ["data", "analysis", "statistical", "regression", "clustering",
                                   "visualization", "exploratory", "correlation", "distribution",
                                   "hypothesis", "variable", "database", "query", "pandas"],
    "Cybersecurity": ["security", "attack", "vulnerability", "encryption", "threat", "malware",
                       "intrusion", "firewall", "password", "authentication", "breach", "risk"],
    "Software Engineering": ["software", "development", "code", "testing", "architecture",
                               "deployment", "agile", "scrum", "version", "bug", "interface",
                               "module", "api", "framework", "backend", "frontend"],
    "Healthcare & Medicine": ["patient", "clinical", "disease", "diagnosis", "treatment",
                               "medical", "health", "drug", "therapy", "symptom", "hospital",
                               "gene", "cancer", "blood", "surgery"],
    "Finance & Economics": ["financial", "market", "stock", "investment", "economic", "price",
                             "revenue", "profit", "risk", "portfolio", "trading", "currency",
                             "forecast", "inflation", "bank"],
    "Education & Pedagogy": ["student", "learning", "teaching", "curriculum", "assessment",
                              "classroom", "educator", "course", "skill", "knowledge",
                              "instruction", "university", "school", "academic"],
    "Environmental Science": ["climate", "environment", "carbon", "emission", "energy",
                               "renewable", "pollution", "ecosystem", "biodiversity",
                               "temperature", "water", "soil", "forest", "sustainability"],
}

def detect_topic(text, top_n=2):
    """Detect top N likely topics based on keyword overlap with seed vocabulary."""
    tokens = set(tokenize(text))
    scores = {}
    for topic, seeds in TOPIC_SEEDS.items():
        overlap = len(tokens.intersection(set(seeds)))
        scores[topic] = overlap

    sorted_topics = sorted(scores.items(), key=lambda x: x[1], reverse=True)
    top = [(t, s) for t, s in sorted_topics[:top_n] if s > 0]

    if not top:
        return ["General / Unclassified"]
    return [t for t, s in top]


# ─────────────────────────────────────────────
# GAP ANALYSIS
# ─────────────────────────────────────────────
def gap_analysis(query_keywords, doc_keywords, query_text, doc_text):
    """
    Identify what the query mentions that the document lacks,
    and what the document covers that the query doesn't ask about.
    """
    query_tokens = set(tokenize(query_text))
    doc_tokens = set(tokenize(doc_text))

    query_kw_set = set(query_keywords)
    doc_kw_set = set(doc_keywords)

    # Keywords in query not covered by document
    missing_in_doc = [kw for kw in query_kw_set if kw not in doc_tokens]

    # Keywords in document not mentioned in query
    extra_in_doc = [kw for kw in doc_kw_set if kw not in query_tokens]

    # Shared keywords
    shared = list(query_kw_set.intersection(doc_kw_set))

    return {
        "shared": shared[:8],
        "missing_in_doc": missing_in_doc[:6],
        "extra_in_doc": extra_in_doc[:6],
    }


# ─────────────────────────────────────────────
# READABILITY SCORE (Flesch Reading Ease approximation)
# ─────────────────────────────────────────────
def readability_score(text):
    """Approximate Flesch Reading Ease score."""
    sentences = re.split(r'[.!?]+', text)
    sentences = [s.strip() for s in sentences if len(s.strip()) > 0]
    words = text.split()

    if not sentences or not words:
        return None, "Unknown"

    avg_sentence_length = len(words) / len(sentences)

    # Count syllables (rough approximation)
    def count_syllables(word):
        word = word.lower()
        count = len(re.findall(r'[aeiou]+', word))
        return max(1, count)

    total_syllables = sum(count_syllables(w) for w in words)
    avg_syllables = total_syllables / len(words)

    score = 206.835 - (1.015 * avg_sentence_length) - (84.6 * avg_syllables)
    score = max(0, min(100, score))

    if score >= 70:
        label = "Easy to Read"
    elif score >= 50:
        label = "Moderate"
    elif score >= 30:
        label = "Difficult"
    else:
        label = "Very Complex"

    return round(score, 1), label


# ─────────────────────────────────────────────
# LATENT SEMANTIC ANALYSIS (LSA) — Extended Intelligence
# ─────────────────────────────────────────────
def lsa_similarity(query_processed, docs_processed):
    """
    Apply Latent Semantic Analysis (LSA) using TF-IDF + SVD.
    Captures latent/hidden topic relationships beyond surface keyword matching.
    Returns similarity scores for each document.
    """
    all_texts = [query_processed] + docs_processed
    
    if len(all_texts) < 2:
        return [0.0] * len(docs_processed)

    vectorizer = TfidfVectorizer(max_features=500, ngram_range=(1, 2))
    try:
        tfidf_matrix = vectorizer.fit_transform(all_texts)
    except Exception:
        return [0.0] * len(docs_processed)

    # SVD — reduce to latent concept space
    n_components = min(50, tfidf_matrix.shape[0] - 1, tfidf_matrix.shape[1] - 1)
    if n_components < 1:
        return [0.0] * len(docs_processed)

    svd = TruncatedSVD(n_components=n_components, random_state=42)
    lsa_matrix = svd.fit_transform(tfidf_matrix)
    lsa_matrix = normalize(lsa_matrix)

    query_vec = lsa_matrix[0]
    doc_vecs = lsa_matrix[1:]

    scores = []
    for doc_vec in doc_vecs:
        sim = float(np.dot(query_vec, doc_vec))
        scores.append(max(0.0, sim))

    return scores


# ─────────────────────────────────────────────
# COSINE SIMILARITY (TF-IDF baseline)
# ─────────────────────────────────────────────
def tfidf_cosine_similarity(query_processed, docs_processed):
    """Baseline TF-IDF cosine similarity."""
    all_texts = [query_processed] + docs_processed

    vectorizer = TfidfVectorizer(ngram_range=(1, 2))
    try:
        tfidf_matrix = vectorizer.fit_transform(all_texts)
    except Exception:
        return [0.0] * len(docs_processed)

    query_vec = tfidf_matrix[0]
    doc_vecs = tfidf_matrix[1:]

    scores = cosine_similarity(query_vec, doc_vecs)[0]
    return [float(s) for s in scores]


# ─────────────────────────────────────────────
# COMBINED HYBRID SCORE
# ─────────────────────────────────────────────
def hybrid_score(cosine_scores, lsa_scores, weight_cosine=0.4, weight_lsa=0.6):
    """
    Combine cosine similarity (surface-level) and LSA (semantic-level)
    into a weighted hybrid relevance score.
    """
    combined = []
    for c, l in zip(cosine_scores, lsa_scores):
        score = (weight_cosine * c) + (weight_lsa * l)
        combined.append(round(score, 4))
    return combined


# ─────────────────────────────────────────────
# RECOMMENDATION GENERATOR
# ─────────────────────────────────────────────
def generate_recommendation(rank, score_pct, doc_name, shared_kw, missing_kw, extra_kw, topics, readability_label):
    """Generate a human-readable recommendation statement for a document."""

    if score_pct >= 80:
        verdict = "Highly Relevant"
        strength = "strongly aligns"
        action = "This document is a top-tier match and is highly recommended for your query."
    elif score_pct >= 60:
        verdict = "Relevant"
        strength = "aligns well"
        action = "This document is a solid match and is recommended with minor reservations."
    elif score_pct >= 40:
        verdict = "Partially Relevant"
        strength = "partially aligns"
        action = "This document covers some aspects of your query but has notable gaps."
    elif score_pct >= 20:
        verdict = "Weakly Relevant"
        strength = "weakly aligns"
        action = "This document has limited relevance to your query. Use with caution."
    else:
        verdict = "Not Relevant"
        strength = "does not align"
        action = "This document is not recommended for your query based on the analysis."

    shared_str = ', '.join(shared_kw) if shared_kw else "none identified"
    missing_str = ', '.join(missing_kw) if missing_kw else "none"
    extra_str = ', '.join(extra_kw) if extra_kw else "none"
    topics_str = ' and '.join(topics) if topics else "unclassified"

    rec = (
        f"[Rank #{rank} — {verdict}] \"{doc_name}\" {strength} with your query at "
        f"{score_pct:.1f}% relevance. "
        f"The document primarily covers topics related to {topics_str}, "
        f"with a readability level rated as '{readability_label}'. "
        f"Shared key concepts include: {shared_str}. "
    )

    if missing_kw:
        rec += f"However, your query emphasizes concepts not sufficiently addressed in this document: {missing_str}. "

    if extra_kw:
        rec += f"Additionally, the document discusses topics beyond the query scope, such as: {extra_str}. "

    rec += action
    return rec


# ─────────────────────────────────────────────
# MAIN ANALYSIS PIPELINE
# ─────────────────────────────────────────────
def analyze(query_text, documents):
    """
    Full analysis pipeline.

    Parameters:
        query_text (str): The reference/query document text.
        documents (list of dict): Each dict has 'name' and 'text'.

    Returns:
        list of result dicts, sorted by relevance score descending.
    """
    query_processed = preprocess(query_text)
    docs_processed = [preprocess(d['text']) for d in documents]

    # Baseline: TF-IDF Cosine Similarity
    cosine_scores = tfidf_cosine_similarity(query_processed, docs_processed)

    # Extended: LSA Semantic Similarity
    lsa_scores = lsa_similarity(query_processed, docs_processed)

    # Hybrid final score
    final_scores = hybrid_score(cosine_scores, lsa_scores)

    # Query keywords and topics
    query_keywords = extract_keywords(query_text, top_n=12)
    query_topics = detect_topic(query_text)

    results = []
    for i, doc in enumerate(documents):
        doc_text = doc['text']
        doc_keywords = extract_keywords(doc_text, top_n=12)
        doc_topics = detect_topic(doc_text)
        gaps = gap_analysis(query_keywords, doc_keywords, query_text, doc_text)
        read_score, read_label = readability_score(doc_text)

        score_pct = final_scores[i] * 100

        results.append({
            "name": doc['name'],
            "cosine_score": round(cosine_scores[i] * 100, 2),
            "lsa_score": round(lsa_scores[i] * 100, 2),
            "hybrid_score": round(score_pct, 2),
            "keywords": doc_keywords,
            "topics": doc_topics,
            "shared_keywords": gaps['shared'],
            "missing_in_doc": gaps['missing_in_doc'],
            "extra_in_doc": gaps['extra_in_doc'],
            "readability_score": read_score,
            "readability_label": read_label,
            "word_count": len(doc_text.split()),
            "char_count": len(doc_text),
        })

    # Sort by hybrid score
    results.sort(key=lambda x: x['hybrid_score'], reverse=True)

    # Add rank and recommendation
    for rank, result in enumerate(results, 1):
        result['rank'] = rank
        result['recommendation'] = generate_recommendation(
            rank=rank,
            score_pct=result['hybrid_score'],
            doc_name=result['name'],
            shared_kw=result['shared_keywords'],
            missing_kw=result['missing_in_doc'],
            extra_kw=result['extra_in_doc'],
            topics=result['topics'],
            readability_label=result['readability_label'],
        )

    return {
        "query_keywords": query_keywords,
        "query_topics": query_topics,
        "results": results,
    }
