#!/usr/bin/env python3
"""
finalize_brief.py — Stamps a portfolio asset brief with metadata and validates structure.

Takes a draft .txt with the canonical section headers and:
  1. Substitutes {DATE} placeholders with today's date
  2. Validates that all required sections are present (in order)
  3. Numbers source citations sequentially
  4. Sorts the SOURCES section alphabetically by publication name
  5. Warns if a CRITICAL ALERT block exists (so the user notices)
  6. Writes the final file with a deterministic name: {TICKER}_brief_{YYYY-MM-DD}.txt

Usage:
  python finalize_brief.py \\
    --draft /path/to/draft.txt \\
    --ticker BTC \\
    --output-dir /mnt/user-data/outputs

Exit codes:
  0 — success
  1 — missing required sections
  2 — file I/O error
"""

import argparse
import re
import sys
from datetime import date
from pathlib import Path

REQUIRED_SECTIONS = [
    "EXECUTIVE SUMMARY",
    "1. PRICE ACTION & TECHNICALS",
    "2. RECENT NEWS & NARRATIVE",
    "3. UPCOMING CATALYSTS",
    "4. ON-CHAIN / FUNDAMENTALS",
    "5. RISK FACTORS",
    "6. MACRO / SECTOR CONTEXT",
    "7. SENTIMENT",
    "8. WHAT TO WATCH",
    "SOURCES",
    "DISCLAIMER",
]

CRITICAL_ALERT_MARKER = "⚠  CRITICAL ALERT"


def validate_section_order(text):
    """Check that all required sections appear in the correct order."""
    last_pos = -1
    missing = []
    out_of_order = []
    for section in REQUIRED_SECTIONS:
        pos = text.find(section)
        if pos == -1:
            missing.append(section)
        elif pos < last_pos:
            out_of_order.append(section)
        else:
            last_pos = pos
    return missing, out_of_order


def parse_sources_section(text):
    """Extract the SOURCES section and return its lines for sorting."""
    match = re.search(
        r"---+\nSOURCES\n---+\n(.+?)(?=\n---+|\Z)",
        text,
        re.DOTALL,
    )
    if not match:
        return None, None, None
    block = match.group(1).strip()
    # Split into entries (assumes [N] {Author}, "{Title}." pattern, one per line)
    entries = [line.strip() for line in block.split("\n") if line.strip()]
    return match.start(1), match.end(1), entries


def sort_sources(entries):
    """Sort source entries alphabetically by author/publication, ignoring [N] prefix."""
    def sort_key(entry):
        # Strip [N] prefix if present
        cleaned = re.sub(r"^\[\d+\]\s*", "", entry)
        # Strip leading "The" / "A" / "An" for sorting
        cleaned = re.sub(r"^(The|A|An)\s+", "", cleaned, flags=re.IGNORECASE)
        return cleaned.lower()
    sorted_entries = sorted(entries, key=sort_key)
    # Renumber sequentially
    renumbered = []
    for i, entry in enumerate(sorted_entries, 1):
        cleaned = re.sub(r"^\[\d+\]\s*", "", entry)
        renumbered.append(f"[{i}] {cleaned}")
    return renumbered


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--draft", required=True)
    parser.add_argument("--ticker", required=True)
    parser.add_argument("--output-dir", default="/mnt/user-data/outputs")
    parser.add_argument("--strict", action="store_true",
                        help="Fail on missing sections (default: warn)")
    args = parser.parse_args()

    draft_path = Path(args.draft)
    if not draft_path.exists():
        print(f"Error: draft not found: {draft_path}", file=sys.stderr)
        sys.exit(2)

    text = draft_path.read_text(encoding="utf-8")

    # Validate structure
    missing, out_of_order = validate_section_order(text)
    if missing:
        msg = f"Missing required sections: {', '.join(missing)}"
        if args.strict:
            print(f"Error: {msg}", file=sys.stderr)
            sys.exit(1)
        print(f"Warning: {msg}", file=sys.stderr)
    if out_of_order:
        print(f"Warning: sections out of order: {', '.join(out_of_order)}",
              file=sys.stderr)

    # Stamp dates
    today = date.today()
    today_iso = today.isoformat()
    today_human = today.strftime("%B %d, %Y")
    text = text.replace("{DATE}", today_human)

    # Sort + renumber sources
    sources_start, sources_end, source_entries = parse_sources_section(text)
    if source_entries:
        sorted_sources = sort_sources(source_entries)
        new_block = "\n".join(sorted_sources)
        text = text[:sources_start] + new_block + "\n" + text[sources_end:]
        print(f"Sorted and renumbered {len(sorted_sources)} sources")

    # Detect critical alert
    if CRITICAL_ALERT_MARKER in text:
        print("⚠  CRITICAL ALERT detected in this brief — surface prominently to user",
              file=sys.stderr)

    # Write output
    output_dir = Path(args.output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / f"{args.ticker.upper()}_brief_{today_iso}.txt"
    output_path.write_text(text, encoding="utf-8")

    print(f"Brief written to: {output_path}")
    print(f"Date stamped: {today_human}")


if __name__ == "__main__":
    main()
