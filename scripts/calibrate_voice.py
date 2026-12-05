"""Calibrate a personal communication style profile from .txt/.md files or stdin (no Wispr Flow required)."""

from __future__ import annotations

import argparse
import re
import statistics
import sys
from collections import Counter
from pathlib import Path

CONTRACTIONS = (
    "i'm", "i've", "i'll", "i'd", "don't", "doesn't", "didn't", "can't",
    "won't", "wouldn't", "couldn't", "shouldn't", "it's", "that's", "there's",
    "we're", "we've", "they're", "you're", "isn't", "aren't", "wasn't", "let's",
)


def analyze_samples(texts: list[str]) -> str:
    """Compute quantitative voice metrics from writing samples and return Markdown."""
    combined = [t.strip() for t in texts if t.strip()]
    if not combined:
        raise ValueError("No non-empty writing samples provided.")

    entry_words = [len(re.findall(r"\b\w+(?:'\w+)?\b", t)) for t in combined]
    sent_lens: list[int] = []
    starters: Counter[str] = Counter()
    bigrams: Counter[tuple[str, str]] = Counter()
    punct: Counter[str] = Counter()
    contraction_hits = 0

    for t in combined:
        lower = t.lower()
        for c in CONTRACTIONS:
            contraction_hits += len(re.findall(rf"\b{re.escape(c)}\b", lower))
        for ch in ("\u2014", "!", "?", ";"):
            punct[ch] += t.count(ch)
        for s in re.split(r"(?<=[.!?])\s+", t):
            ws = re.findall(r"\b\w+(?:'\w+)?\b", s.lower())
            if not ws:
                continue
            sent_lens.append(len(ws))
            starters[ws[0]] += 1
            for i in range(len(ws) - 1):
                bigrams[(ws[i], ws[i + 1])] += 1

    mean_sent = statistics.mean(sent_lens) if sent_lens else 0.0
    std_sent = statistics.stdev(sent_lens) if len(sent_lens) > 1 else 0.0
    pct_short = (100.0 * sum(1 for x in sent_lens if x <= 8) / len(sent_lens)) if sent_lens else 0.0
    pct_long = (100.0 * sum(1 for x in sent_lens if x >= 20) / len(sent_lens)) if sent_lens else 0.0

    em_rule = (
        "**Never use em dashes (`—`)** — baseline is 0."
        if punct["\u2014"] == 0
        else f"Keep em dashes (`—`) proportional to your baseline ({punct['\u2014']} across samples)."
    )

    top_starters_str = ", ".join(f"`{k}` ({v})" for k, v in starters.most_common(10))
    top_bigrams_str = ", ".join(f"`{' '.join(k)}` ({v})" for k, v in bigrams.most_common(12))

    lines = [
        "# My Personal Communication Style Profile",
        "",
        f"> Calibrated locally from **{len(combined)} writing sample(s)** ({len(sent_lens)} sentences).",
        "",
        "## 1. Quantitative Voice Signature",
        f"- **Sample Length:** avg {statistics.mean(entry_words):.1f} words (median {statistics.median(entry_words):.1f})",
        f"- **Sentence Rhythm:** avg {mean_sent:.1f} words, std dev {std_sent:.1f}w | <=8w: {pct_short:.1f}% | >=20w: {pct_long:.1f}%",
        f"- **Punctuation:** em dashes (`—`): {punct['\u2014']} | `?`: {punct['?']} | `!`: {punct['!']} | `;`: {punct[';']}",
        f"- **Contractions Observed:** {contraction_hits}",
        "",
        "## 2. Recurring Starters & Phrasing",
        f"- **Top Sentence Starters:** {top_starters_str}",
        f"- **Top Bigrams:** {top_bigrams_str}",
        "",
        "## 3. Rules to Preserve When Rewriting",
        f"- Match your sentence burstiness (~{pct_short:.0f}% short sentences <=8w mixed with longer thoughts).",
        f"- {em_rule}",
        "- Preserve your natural starters, contractions, and level of directness without corporate filler.",
    ]
    return "\n".join(lines) + "\n"


def main() -> int:
    parser = argparse.ArgumentParser(description="Calibrate a voice profile from .txt/.md files or stdin.")
    parser.add_argument("files", nargs="*", type=Path, help="Sample .txt or .md files")
    parser.add_argument("--dir", type=Path, help="Directory of .txt/.md writing samples")
    parser.add_argument(
        "--out",
        type=Path,
        default=Path("references/my-voice-profile.md"),
        help="Output Markdown path (default: references/my-voice-profile.md)",
    )
    args = parser.parse_args()

    texts: list[str] = []
    for f in args.files:
        if f.is_file():
            texts.append(f.read_text(encoding="utf-8", errors="ignore"))
    if args.dir and args.dir.is_dir():
        for ext in ("*.md", "*.txt"):
            for f in sorted(args.dir.rglob(ext)):
                texts.append(f.read_text(encoding="utf-8", errors="ignore"))
    if not texts and not sys.stdin.isatty():
        texts.append(sys.stdin.read())

    if not texts:
        print("Provide sample files, --dir <folder>, or pipe text via stdin.", file=sys.stderr)
        return 1

    md = analyze_samples(texts)
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(md, encoding="utf-8")
    print(f"Wrote voice profile to {args.out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
