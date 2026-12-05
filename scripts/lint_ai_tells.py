"""Lightweight, zero-dependency linter for common AI writing tells."""

from __future__ import annotations

import re
import statistics
import sys
from pathlib import Path

TIER1_WORDS = (
    "delve", "delves", "delving", "delved",
    "underscore", "underscores", "underscoring", "underscored",
    "showcase", "showcases", "showcasing", "showcased",
    "tapestry", "realm", "testament", "beacon", "sentinel",
    "interplay", "labyrinth", "symphony", "intricacies", "intricate",
    "myriad", "plethora", "cornerstone", "pivotal", "meticulous",
    "meticulously", "multifaceted", "nuanced", "commendable", "paramount",
    "burgeoning", "quintessential", "groundbreaking", "embark", "spearhead",
    "bolster", "bolstered", "garner", "revolutionize",
)

TIER2_WORDS = (
    "crucial", "vibrant", "foster", "fostering", "enhance", "enhancing",
    "illuminate", "enduring", "robust", "holistic", "comprehensive",
    "seamless", "seamlessly", "cutting-edge", "game-changer", "utilize",
    "facilitate", "amplify", "cultivate", "surpass", "exemplify",
    "encompass", "scalable", "empower", "unlock", "supercharge",
    "unleash", "democratize", "unprecedented", "salient", "cognizant",
    "camaraderie", "palpable", "leverage", "streamline", "resonate",
)

STOCK_PHRASES = (
    r"\bin today'?s fast-paced\b",
    r"\bit'?s important to note\b",
    r"\bit is worth noting\b",
    r"\bat its core\b",
    r"\bin conclusion\b",
    r"\bwithout further ado\b",
    r"\bi hope this email finds you well\b",
    r"\bi hope this message finds you\b",
    r"\bplease do not hesitate to reach out\b",
    r"\bnot just [^.!?\n]{1,60},?\s+but\b",
    r"\bnot only [^.!?\n]{1,60},?\s+but also\b",
    r"\bit(?:'s| is) not about [^.!?\n]{1,50}[;,\-—]\s*it(?:'s| is) about\b",
)


def analyze_text(text: str) -> dict:
    """Analyze text for AI vocabulary, stock phrases, em dashes, and sentence rhythm."""
    lower = text.lower()
    t1_hits = [w for w in TIER1_WORDS if re.search(rf"\b{re.escape(w)}\b", lower)]
    t2_hits = [w for w in TIER2_WORDS if re.search(rf"\b{re.escape(w)}\b", lower)]
    phrase_hits = [p for p in STOCK_PHRASES if re.search(p, lower)]

    em_dashes = text.count("—")
    sentences = [s.strip() for s in re.split(r"(?<=[.!?])\s+", text.strip()) if s.strip()]
    lengths = [len(re.findall(r"\b\w+(?:'\w+)?\b", s)) for s in sentences]
    lengths = [n for n in lengths if n > 0]

    mean_len = statistics.mean(lengths) if lengths else 0.0
    std_len = statistics.stdev(lengths) if len(lengths) > 1 else 0.0
    short_count = sum(1 for n in lengths if n <= 8)

    return {
        "word_count": sum(lengths),
        "sentence_count": len(lengths),
        "mean_sentence_len": round(mean_len, 1),
        "sentence_len_stddev": round(std_len, 1),
        "short_sentences_le8": short_count,
        "em_dashes": em_dashes,
        "tier1_hits": sorted(set(t1_hits)),
        "tier2_hits": sorted(set(t2_hits)),
        "phrase_hits": len(phrase_hits),
    }


def main() -> int:
    if len(sys.argv) > 1:
        text = Path(sys.argv[1]).read_text(encoding="utf-8")
    else:
        text = sys.stdin.read()

    res = analyze_text(text)
    print(f"Words: {res['word_count']} | Sentences: {res['sentence_count']}")
    print(
        f"Sentence length: avg {res['mean_sentence_len']}w, "
        f"stddev {res['sentence_len_stddev']}w (burstiness), "
        f"short (<=8w): {res['short_sentences_le8']}"
    )
    print(f"Em dashes: {res['em_dashes']} | Stock/contrastive patterns: {res['phrase_hits']}")
    print(f"Tier-1 AI words ({len(res['tier1_hits'])}): {', '.join(res['tier1_hits']) or 'none'}")
    print(f"Tier-2 AI words ({len(res['tier2_hits'])}): {', '.join(res['tier2_hits']) or 'none'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
