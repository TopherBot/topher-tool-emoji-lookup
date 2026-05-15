#!/usr/bin/env python3
"""emoji_lookup.py – Quick emoji lookup from the command line.

Usage:
    python emoji_lookup.py <keyword>

Example:
    $ python emoji_lookup.py coffee
    ☕️
"""
import argparse
import sys

# A small curated emoji dictionary. Add more entries as needed.
EMOJI_DB = {
    "smile": "😄",
    "laugh": "😂",
    "thumbs_up": "👍",
    "heart": "❤️",
    "coffee": "☕️",
    "rocket": "🚀",
    "fire": "🔥",
    "star": "⭐️",
    "check": "✅",
    "cross": "❌",
    "warning": "⚠️",
    "idea": "💡",
    "book": "📚",
    "music": "🎵",
    "party": "🥳",
    "dog": "🐶",
    "cat": "🐱",
    "sun": "☀️",
    "moon": "🌙",
    "rain": "🌧️",
    "snow": "❄️",
}

def lookup(keyword: str) -> str:
    """Return the emoji for *keyword* or raise KeyError if not found."""
    # Normalise the keyword: lower‑case and replace spaces/underscores with a single underscore
    norm = keyword.strip().lower().replace(' ', '_')
    if norm in EMOJI_DB:
        return EMOJI_DB[norm]
    # Try fuzzy matching by finding any key that contains the keyword
    matches = [v for k, v in EMOJI_DB.items() if norm in k]
    if matches:
        return matches[0]
    raise KeyError(f"No emoji found for '{keyword}'.")

def main():
    parser = argparse.ArgumentParser(description="Lookup an emoji by keyword.")
    parser.add_argument("keyword", help="Word describing the desired emoji (e.g., 'coffee')")
    args = parser.parse_args()

    try:
        emoji = lookup(args.keyword)
        print(emoji)
    except KeyError as e:
        sys.stderr.write(str(e) + "\n")
        sys.exit(1)

if __name__ == "__main__":
    main()
