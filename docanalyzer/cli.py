"""
SCHOLAR LENS — Command Line Interface
Intelligent Document Relevance Analyzer

Usage:
    python cli.py --query "your query text" --docs doc1.txt doc2.pdf doc3.docx
    python cli.py --query-file query.txt --docs doc1.txt doc2.txt
    python cli.py --demo
"""

import argparse
import os
import sys
import textwrap
from analyzer import extract_text_from_file, analyze


# ─────────────────────────────────────────────
# TERMINAL COLORS
# ─────────────────────────────────────────────
class C:
    RESET   = "\033[0m"
    BOLD    = "\033[1m"
    DIM     = "\033[2m"
    GOLD    = "\033[33m"
    BLUE    = "\033[34m"
    CYAN    = "\033[36m"
    GREEN   = "\033[32m"
    RED     = "\033[31m"
    YELLOW  = "\033[33m"
    MAGENTA = "\033[35m"
    WHITE   = "\033[37m"
    BG_BLUE = "\033[44m"
    BG_DARK = "\033[40m"


def clear_line(): print("\r" + " " * 60 + "\r", end="")


def banner():
    print(f"""
{C.BLUE}{C.BOLD}
╔═══════════════════════════════════════════════════════════╗
║                                                           ║
║   ███████╗ ██████╗██╗  ██╗ ██████╗ ██╗      █████╗ ██████╗ ║
║   ██╔════╝██╔════╝██║  ██║██╔═══██╗██║     ██╔══██╗██╔══██╗║
║   ███████╗██║     ███████║██║   ██║██║     ███████║██████╔╝║
║   ╚════██║██║     ██╔══██║██║   ██║██║     ██╔══██║██╔══██╗║
║   ███████║╚██████╗██║  ██║╚██████╔╝███████╗██║  ██║██║  ██║║
║   ╚══════╝ ╚═════╝╚═╝  ╚═╝ ╚═════╝ ╚══════╝╚═╝  ╚═╝╚═╝  ╚═╝║
║                          L E N S                          ║
║      Intelligent Document Relevance Analyzer              ║
║    TF-IDF  ·  Cosine Similarity  ·  LSA / SVD            ║
╚═══════════════════════════════════════════════════════════╝
{C.RESET}""")


def separator(char="─", width=65, color=C.DIM):
    print(f"{color}{char * width}{C.RESET}")


def score_bar(score_pct, width=40):
    """Visual ASCII progress bar."""
    filled = int((score_pct / 100) * width)
    bar = "█" * filled + "░" * (width - filled)
    if score_pct >= 60:
        color = C.GREEN
    elif score_pct >= 30:
        color = C.YELLOW
    else:
        color = C.RED
    return f"{color}{bar}{C.RESET}"


def rank_badge(rank):
    badges = {1: f"{C.GOLD}★ RANK #1{C.RESET}", 2: f"{C.WHITE}◈ RANK #2{C.RESET}", 3: f"{C.MAGENTA}◇ RANK #3{C.RESET}"}
    return badges.get(rank, f"{C.DIM}  RANK #{rank}{C.RESET}")


def print_result(r, total):
    separator("═")
    print(f"  {rank_badge(r['rank'])}  {C.BOLD}{r['name']}{C.RESET}")
    separator()

    # Topics
    topics_str = "  ".join([f"{C.CYAN}[{t}]{C.RESET}" for t in r['topics']])
    print(f"  Topics   : {topics_str}")

    # Scores
    print()
    print(f"  {C.BOLD}HYBRID SCORE   {C.RESET}{score_bar(r['hybrid_score'])} {C.BOLD}{r['hybrid_score']:.1f}%{C.RESET}")
    print(f"  {C.DIM}TF-IDF Cosine  {C.RESET}{score_bar(r['cosine_score'])} {r['cosine_score']:.1f}%")
    print(f"  {C.DIM}LSA Semantic   {C.RESET}{score_bar(r['lsa_score'])} {r['lsa_score']:.1f}%")

    # Keywords
    print()
    if r['shared_keywords']:
        kws = "  ".join([f"{C.GREEN}✓{C.RESET} {k}" for k in r['shared_keywords'][:6]])
        print(f"  Shared     : {kws}")
    if r['missing_in_doc']:
        kws = "  ".join([f"{C.RED}✕{C.RESET} {k}" for k in r['missing_in_doc'][:5]])
        print(f"  Missing    : {kws}")
    if r['extra_in_doc']:
        kws = "  ".join([f"{C.BLUE}+{C.RESET} {k}" for k in r['extra_in_doc'][:5]])
        print(f"  Extra      : {kws}")

    # Meta
    print()
    print(f"  Words      : {C.DIM}{r['word_count']:,}{C.RESET}   Readability : {C.DIM}{r['readability_label']} ({r['readability_score']}){C.RESET}")

    # Recommendation
    print()
    print(f"  {C.GOLD}⬡ RECOMMENDATION{C.RESET}")
    wrapped = textwrap.fill(r['recommendation'], width=62, initial_indent="    ", subsequent_indent="    ")
    print(f"{C.DIM}{wrapped}{C.RESET}")


def print_summary(output):
    print()
    banner()
    print(f"\n  {C.BOLD}QUERY PROFILE{C.RESET}")
    separator()
    topics = "  ".join([f"{C.CYAN}[{t}]{C.RESET}" for t in output['query_topics']])
    print(f"  Topics   : {topics}")
    kws = "  ".join(output['query_keywords'][:10])
    print(f"  Keywords : {C.DIM}{kws}{C.RESET}")
    print()
    print(f"  {C.BOLD}DOCUMENT RANKINGS  ({len(output['results'])} documents){C.RESET}")

    for r in output['results']:
        print_result(r, len(output['results']))

    separator("═")
    print(f"\n  {C.GREEN}Analysis complete.{C.RESET} {len(output['results'])} documents ranked.\n")


# ─────────────────────────────────────────────
# DEMO MODE (uses built-in sample text)
# ─────────────────────────────────────────────
DEMO_QUERY = """
Deep learning for medical image classification using convolutional neural networks.
Applications in clinical diagnosis, disease detection, and automated radiology.
"""

DEMO_DOCS = [
    {
        "name": "deep_learning_medical.txt",
        "text": """
        Convolutional Neural Networks in Medical Image Analysis.
        This paper presents a comprehensive review of deep learning architectures
        applied to medical imaging tasks including disease classification, tumor
        segmentation, and diagnostic automation. We evaluate CNN, ResNet, and
        Vision Transformer models on radiology and pathology datasets.
        Results show 94.2% accuracy on chest X-ray classification.
        """
    },
    {
        "name": "nlp_sentiment_analysis.txt",
        "text": """
        Sentiment Analysis Using Transformer Models.
        We propose a BERT-based approach for sentiment classification in social media
        text. The model achieves state-of-the-art performance on Twitter and Amazon
        review datasets. We apply fine-tuning strategies with low-rank adaptation.
        This study focuses entirely on text-based natural language processing.
        """
    },
    {
        "name": "image_segmentation_survey.txt",
        "text": """
        A Survey of Image Segmentation Methods for Clinical Applications.
        This work reviews pixel-wise segmentation techniques including U-Net,
        Mask R-CNN, and DeepLab applied to CT and MRI scans for organ detection.
        We discuss clinical deployment, annotation challenges, and model robustness
        in hospital settings. Deep learning significantly improves diagnostic speed.
        """
    },
    {
        "name": "stock_market_prediction.txt",
        "text": """
        Predicting Stock Market Trends Using LSTM Networks.
        This paper applies long short-term memory networks to financial time series
        forecasting. We test on NYSE and S&P500 data over a 10-year period.
        Results indicate 71% directional accuracy. The model uses technical indicators
        as input features. Portfolio optimization is discussed as a downstream task.
        """
    },
]


# ─────────────────────────────────────────────
# MAIN
# ─────────────────────────────────────────────
def main():
    parser = argparse.ArgumentParser(
        description="ScholarLens — Intelligent Document Relevance Analyzer",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python cli.py --demo
  python cli.py --query "machine learning in healthcare" --docs paper1.txt paper2.pdf
  python cli.py --query-file my_query.txt --docs doc1.txt doc2.docx doc3.pdf
        """
    )
    parser.add_argument('--query', type=str, help='Query text string')
    parser.add_argument('--query-file', type=str, help='Path to query file (.txt/.pdf/.docx)')
    parser.add_argument('--docs', nargs='+', help='Paths to documents to analyze')
    parser.add_argument('--demo', action='store_true', help='Run with built-in demo content')

    args = parser.parse_args()

    if args.demo:
        print(f"\n{C.CYAN}Running in DEMO mode with sample documents...{C.RESET}")
        output = analyze(DEMO_QUERY, DEMO_DOCS)
        print_summary(output)
        return

    # Get query
    query_text = ""
    if args.query_file:
        if not os.path.exists(args.query_file):
            print(f"{C.RED}Error: Query file not found: {args.query_file}{C.RESET}")
            sys.exit(1)
        print(f"  Loading query file: {args.query_file}")
        query_text = extract_text_from_file(args.query_file)
    elif args.query:
        query_text = args.query
    else:
        print(f"{C.RED}Error: Please provide --query, --query-file, or --demo{C.RESET}")
        parser.print_help()
        sys.exit(1)

    # Get documents
    if not args.docs:
        print(f"{C.RED}Error: Please provide --docs{C.RESET}")
        sys.exit(1)

    documents = []
    for path in args.docs:
        if not os.path.exists(path):
            print(f"{C.YELLOW}Warning: File not found, skipping: {path}{C.RESET}")
            continue
        print(f"  Loading: {path}")
        text = extract_text_from_file(path)
        if text.strip():
            documents.append({"name": os.path.basename(path), "text": text})

    if not documents:
        print(f"{C.RED}Error: No valid documents loaded.{C.RESET}")
        sys.exit(1)

    print(f"\n  {C.CYAN}Analyzing {len(documents)} document(s)...{C.RESET}\n")
    output = analyze(query_text, documents)
    print_summary(output)


if __name__ == '__main__':
    main()
