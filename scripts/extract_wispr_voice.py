"""Extract a personal communication style profile from local Wispr Flow history (read-only)."""

from __future__ import annotations

import argparse
import os
import re
import sqlite3
import statistics
import sys
from collections import Counter
from pathlib import Path


def default_db_path() -> Path | None:
    """Locate Wispr Flow's local SQLite database on Windows or macOS."""
    candidates: list[Path] = []
    if sys.platform == "win32":
        appdata = os.environ.get("APPDATA")
        if appdata:
            candidates.append(Path(appdata) / "Wispr Flow" / "flow.sqlite")
    elif sys.platform == "darwin":
        candidates.append(
            Path.home() / "Library" / "Application Support" / "Wispr Flow" / "flow.sqlite"
        )
    else:
        candidates.append(Path.home() / ".config" / "Wispr Flow" / "flow.sqlite")

    for path in candidates:
        if path.exists():
            return path
    return None


def extract_profile(db_path: Path) -> str:
    """Analyze Wispr Flow History & Dictionary tables and return Markdown profile."""
    uri = f"file:{db_path.as_posix()}?mode=ro"
    conn = sqlite3.connect(uri, uri=True)
    conn.row_factory = sqlite3.Row

    rows = conn.execute(
        """
        SELECT asrText, formattedText, editedText, timestamp, app, language, detectedLanguage
        FROM History
        WHERE COALESCE(formattedText, asrText, '') != ''
        ORDER BY timestamp ASC
        """
    ).fetchall()

    if not rows:
        raise ValueError("No dictation entries found in History table.")

    langs = Counter((r["detectedLanguage"] or r["language"] or "unknown") for r in rows)
    apps = Counter((r["app"] or "unknown") for r in rows)

    texts = [r["editedText"] or r["formattedText"] or r["asrText"] for r in rows]
    entry_words = [len(re.findall(r"\b\w+(?:'\w+)?\b", t)) for t in texts]

    sent_lens: list[int] = []
    starters: Counter[str] = Counter()
    bigrams: Counter[tuple[str, str]] = Counter()
    punct: Counter[str] = Counter()

    for t in texts:
        for ch in ("\u2014", "!", "?", ";"):
            punct[ch] += t.count(ch)
        for s in re.split(r"(?<=[.!?])\s+", t.strip()):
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

    lang_summary = ", ".join(f"`{k}` ({v})" for k, v in langs.most_common(4))
    app_summary = ", ".join(f"`{k}` ({v})" for k, v in apps.most_common(5))
    top_starters = ", ".join(f"`{k}` ({v})" for k, v in starters.most_common(10))
    top_bigrams = ", ".join(f"`{' '.join(k)}` ({v})" for k, v in bigrams.most_common(12))

    dict_terms: list[str] = []
    try:
        for d in conn.execute("SELECT phrase FROM Dictionary WHERE isDeleted = 0").fetchall():
            if d["phrase"]:
                dict_terms.append(d["phrase"])
    except sqlite3.Error:
        pass

    em_rule = (
        "**Never use em dashes (`—`)** — baseline is 0."
        if punct["\u2014"] == 0
        else f"Keep em dashes (`—`) proportional to your baseline ({punct['\u2014']} total)."
    )

    lines = [
        "# My Personal Communication Style Profile",
        "",
        f"> Extracted locally from **{len(rows)} Wispr Flow entries** ({len(sent_lens)} sentences).",
        "",
        "## 1. Quantitative Voice Signature",
        f"- **Languages:** {lang_summary}",
        f"- **Top Contexts / Apps:** {app_summary}",
        f"- **Entry Length:** avg {statistics.mean(entry_words):.1f} words (median {statistics.median(entry_words):.1f})",
        f"- **Sentence Rhythm:** avg {mean_sent:.1f} words, std dev {std_sent:.1f}w | <=8w: {pct_short:.1f}% | >=20w: {pct_long:.1f}%",
        f"- **Punctuation:** em dashes (`—`): {punct['\u2014']} | `?`: {punct['?']} | `!`: {punct['!']} | `;`: {punct[';']}",
        "",
        "## 2. Recurring Starters & Phrasing",
        f"- **Top Sentence Starters:** {top_starters}",
        f"- **Top Bigrams:** {top_bigrams}",
    ]
    if dict_terms:
        lines.append(f"- **Custom Dictionary Terms:** {', '.join(f'`{t}`' for t in dict_terms)}")

    lines.extend(
        [
            "",
            "## 3. Rules to Preserve When Rewriting",
            f"- Match your sentence burstiness (~{pct_short:.0f}% short sentences <=8w mixed with longer thoughts).",
            f"- {em_rule}",
            "- Preserve your natural starters, contractions, and language mix without adding corporate filler.",
        ]
    )
    return "\n".join(lines) + "\n"


def main() -> int:
    parser = argparse.ArgumentParser(description="Extract a voice profile from local Wispr Flow history.")
    parser.add_argument("--db", type=Path, help="Path to Wispr Flow flow.sqlite")
    parser.add_argument(
        "--out",
        type=Path,
        default=Path("references/my-voice-profile.md"),
        help="Output Markdown path (default: references/my-voice-profile.md)",
    )
    args = parser.parse_args()

    db_path = args.db or default_db_path()
    if not db_path or not db_path.exists():
        print("Could not find Wispr Flow flow.sqlite. Pass --db <path>.", file=sys.stderr)
        return 1

    md = extract_profile(db_path)
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(md, encoding="utf-8")
    print(f"Wrote voice profile to {args.out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
