#!/usr/bin/env python3
"""Score a CV against a job description using keyword overlap.

Zero third-party dependencies. Reads plain text or Markdown, ignores
Markdown syntax, and prints a terminal report of overlap, matched
keywords, and missing high-signal terms.

Examples:
  python3 scripts/ats_score.py examples/sample-cv.md examples/sample-jd.txt
  python3 scripts/ats_score.py workspace/cv.md jd.txt --top 25
"""

from __future__ import annotations

import argparse
import re
import sys
from collections import Counter
from pathlib import Path

STOPWORDS = {
    "a", "an", "and", "are", "as", "at", "be", "been", "being", "but", "by",
    "for", "from", "had", "has", "have", "he", "her", "hers", "him", "his",
    "i", "if", "in", "into", "is", "it", "its", "of", "on", "or", "our",
    "ours", "she", "that", "the", "their", "them", "they", "this", "to",
    "was", "we", "were", "will", "with", "you", "your", "yours", "not",
    "no", "nor", "so", "than", "then", "too", "very", "can", "could",
    "should", "would", "may", "might", "must", "shall", "do", "does", "did",
    "doing", "done", "about", "above", "after", "again", "against", "all",
    "also", "am", "any", "because", "before", "below", "between", "both",
    "during", "each", "few", "further", "here", "how", "just", "more",
    "most", "other", "out", "over", "own", "same", "some", "such", "there",
    "these", "those", "through", "under", "until", "up", "what", "when",
    "where", "which", "while", "who", "whom", "why", "within", "without",
    "across", "per", "via", "using", "use", "used", "including", "include",
    "includes", "etc", "eg", "ie", "role", "roles", "job", "jobs", "work",
    "working", "team", "teams", "company", "looking", "seek", "seeking",
    "candidate", "candidates", "ability", "able", "strong", "experience",
    "experienced", "years", "year", "plus", "requirements", "requirement",
    "responsibilities", "responsibility", "preferred", "required", "nice",
    "well", "good", "great", "new", "us", "join", "hiring", "hire",
    "looking", "please", "apply", "application", "opportunity", "position",
    "someone", "people", "person", "within", "based", "full", "time",
    "part", "within", "about", "ideal", "successful", "success",
}

# Common verbs and filler that should not crowd the "missing keyword" list
# unless they are repeated or look like a tool name.
NOISE = {
    "improve", "partner", "similar", "response", "comfortable", "clear",
    "ship", "shipping", "support", "production", "product", "platform",
    "design", "technical", "service", "services", "docs", "documentation",
    "engineer", "engineers", "engineering", "senior", "remote", "backend",
    "frontend", "fullstack", "write", "writing", "build", "building",
    "develop", "developing", "developer", "maintain", "ensure", "help",
    "helping", "collaborate", "collaboration", "communicate", "communication",
    "across", "other", "within", "using", "including", "related", "plus",
    "environment", "environments", "skills", "skill", "knowledge", "understanding",
}

# Tokens that stay high-signal even when short.
KEEP_SHORT = {
    "ai", "ml", "qa", "ui", "ux", "go", "js", "ts", "c", "r", "bi", "hr",
    "pm", "sre", "sql", "aws", "gcp", "api", "css", "ios", "sdk", "nlp",
    "etl", "ci", "cd", "k8s", "okrs", "okr", "b2b", "b2c", "saas",
}

TOKEN_RE = re.compile(
    r"[A-Za-z][A-Za-z0-9+#]*(?:[./][A-Za-z0-9+#]+)*|[A-Za-z]\+\+",
    re.UNICODE,
)
MD_NOISE_RE = re.compile(
    r"```.*?```|`[^`]+`|!\[[^\]]*\]\([^)]+\)|\[[^\]]*\]\([^)]+\)|"
    r"^#{1,6}\s+|[*_~>|-]{1,3}",
    re.DOTALL | re.MULTILINE,
)


def read_text(path: Path) -> str:
    try:
        return path.read_text(encoding="utf-8")
    except UnicodeDecodeError:
        return path.read_text(encoding="utf-8", errors="replace")


def strip_markup(text: str) -> str:
    text = MD_NOISE_RE.sub(" ", text)
    text = text.replace("**", " ").replace("__", " ")
    return text


def tokenize(text: str) -> list[str]:
    cleaned = strip_markup(text)
    return [match.group(0).lower() for match in TOKEN_RE.finditer(cleaned)]


def is_keyword(token: str) -> bool:
    if token in STOPWORDS:
        return False
    if token in KEEP_SHORT:
        return True
    if any(ch.isdigit() for ch in token) or any(ch in token for ch in ".+#/"):
        return len(token) >= 2
    return len(token) >= 4


def is_technical(token: str) -> bool:
    if token in KEEP_SHORT:
        return True
    if any(ch.isdigit() for ch in token):
        return True
    if any(ch in token for ch in ".+#/"):
        return True
    return False


def variants(token: str) -> set[str]:
    """Light inflection folding so 'mentoring' matches 'mentored'."""
    forms = {token}
    if token.endswith("ing") and len(token) > 6:
        stem = token[:-3]
        forms.add(stem)
        forms.add(stem + "e")
    if token.endswith("ed") and len(token) > 5:
        forms.add(token[:-2])
    if token.endswith("es") and len(token) > 5:
        forms.add(token[:-2])
    if token.endswith("s") and not token.endswith("ss") and len(token) > 4:
        forms.add(token[:-1])
    return {form for form in forms if form}


def covered(token: str, vocab: set[str]) -> bool:
    if token in vocab:
        return True
    token_forms = variants(token)
    for other in vocab:
        if token_forms & variants(other):
            return True
    return False


def phrases(tokens: list[str], size: int) -> Counter[str]:
    counts: Counter[str] = Counter()
    for index in range(len(tokens) - size + 1):
        window = tokens[index : index + size]
        if not any(is_keyword(token) for token in window):
            continue
        if all(token in STOPWORDS for token in window):
            continue
        counts[" ".join(window)] += 1
    return counts


def capitalized_terms(text: str) -> set[str]:
    """Tokens the JD itself capitalized — usually tools, products, or acronyms."""
    found: set[str] = set()
    for match in TOKEN_RE.finditer(strip_markup(text)):
        raw = match.group(0)
        if raw[:1].isupper() or raw.isupper():
            token = raw.lower()
            if is_keyword(token) and token not in NOISE:
                found.add(token)
    return found


def high_signal(jd_counts: Counter[str], named: set[str]) -> list[str]:
    """Tools, repeated domain terms, and distinctive nouns — not filler verbs."""
    scored: list[tuple[int, str]] = []
    for token, count in jd_counts.items():
        technical = is_technical(token) or token in named
        if token in NOISE and not technical and count < 3:
            continue
        if not technical and token not in NOISE and count < 2 and len(token) < 8:
            continue
        weight = count * 2
        if technical:
            weight += 5
        if count >= 2:
            weight += 2
        if len(token) >= 8:
            weight += 1
        scored.append((weight, token))
    scored.sort(key=lambda item: (-item[0], item[1]))
    return [token for _, token in scored]


def bar(score: float, width: int = 24) -> str:
    filled = int(round((score / 100) * width))
    filled = max(0, min(width, filled))
    return "█" * filled + "░" * (width - filled)


def band(score: float) -> str:
    if score >= 75:
        return "strong overlap — still rewrite bullets with real proof"
    if score >= 55:
        return "workable — close the missing high-signal gaps you can defend"
    if score >= 35:
        return "thin — only apply if the core stack is truly yours"
    return "poor fit — do not stretch the CV to manufacture a match"


def build_report(cv_path: Path, jd_path: Path, top: int) -> str:
    cv_tokens = tokenize(read_text(cv_path))
    jd_tokens = tokenize(read_text(jd_path))
    if not jd_tokens:
        raise SystemExit(f"error: job description has no readable words: {jd_path}")
    if not cv_tokens:
        raise SystemExit(f"error: CV has no readable words: {cv_path}")

    jd_counts = Counter(token for token in jd_tokens if is_keyword(token))
    cv_set = {token for token in cv_tokens if is_keyword(token)}
    if not jd_counts:
        raise SystemExit("error: job description has no keywords after filtering")

    matched = sorted(token for token in jd_counts if covered(token, cv_set))
    coverage = (len(matched) / len(jd_counts)) * 100

    # Weight repeated JD terms more heavily so stuffing a rare word does not dominate.
    weighted_total = sum(jd_counts.values())
    weighted_hit = sum(count for token, count in jd_counts.items() if covered(token, cv_set))
    weighted = (weighted_hit / weighted_total) * 100
    score = round((coverage * 0.6) + (weighted * 0.4), 1)

    signals = high_signal(jd_counts, capitalized_terms(read_text(jd_path)))
    missing_signals = [token for token in signals if not covered(token, cv_set)][:top]
    present_signals = [token for token in signals if covered(token, cv_set)][:top]

    cv_text = " ".join(cv_tokens)
    bigrams: Counter[str] = Counter()
    for line in read_text(jd_path).splitlines():
        bigrams.update(phrases(tokenize(line), 2))
    missing_phrases = []
    for phrase, count in bigrams.most_common(60):
        parts = phrase.split()
        if count < 1 or phrase in cv_text:
            continue
        if not all(is_keyword(part) and part not in NOISE for part in parts):
            continue
        if not any(is_technical(part) or len(part) >= 6 for part in parts):
            continue
        missing_phrases.append(phrase)
        if len(missing_phrases) == 8:
            break

    lines = [
        "",
        "ATS keyword overlap",
        "───────────────────",
        f"CV   {cv_path}",
        f"JD   {jd_path}",
        "",
        f"Score  {score:5.1f} / 100   {bar(score)}",
        f"Band   {band(score)}",
        "",
        f"JD keywords        {len(jd_counts)}",
        f"Matched            {len(matched)}",
        f"Coverage           {coverage:.1f}%",
        f"Frequency-weighted {weighted:.1f}%",
        "",
        "Present high-signal keywords",
    ]
    if present_signals:
        lines.append("  " + ", ".join(present_signals))
    else:
        lines.append("  (none)")
    lines.append("")
    lines.append("Missing high-signal keywords")
    if missing_signals:
        for token in missing_signals:
            lines.append(f"  - {token}  (jd ×{jd_counts[token]})")
    else:
        lines.append("  (none — every high-signal keyword already appears)")
    if missing_phrases:
        lines.append("")
        lines.append("JD phrases not found as a sequence in the CV")
        for phrase in missing_phrases:
            lines.append(f"  - {phrase}")
    lines.extend(
        [
            "",
            "Rules",
            "  - Add a keyword only if the candidate can defend it in an interview.",
            "  - Never invent tools, metrics, dates, or employers to raise this score.",
            "  - Re-run after rewriting bullets. Then ask the human before any submit.",
            "",
        ]
    )
    return "\n".join(lines)


def parse_args(argv: list[str]) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        prog="ats_score.py",
        description=(
            "Compare a CV (text or Markdown) with a job description and "
            "print a keyword-overlap score plus missing high-signal terms."
        ),
    )
    parser.add_argument("cv", type=Path, help="CV text or Markdown file")
    parser.add_argument("jd", type=Path, help="Job description text file")
    parser.add_argument(
        "--top",
        type=int,
        default=20,
        help="How many high-signal keywords to list (default: 20)",
    )
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    args = parse_args(sys.argv[1:] if argv is None else argv)
    if args.top < 1:
        print("error: --top must be at least 1", file=sys.stderr)
        return 2
    for label, path in (("CV", args.cv), ("job description", args.jd)):
        if not path.is_file():
            print(f"error: {label} file not found: {path}", file=sys.stderr)
            return 1
    print(build_report(args.cv, args.jd, args.top))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
