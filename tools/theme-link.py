#!/usr/bin/env python3
"""Turns a theme .toml into an astral://theme link you can open on your phone.

    python3 theme-link.py my-theme.toml

Needs Python 3.11 or newer and nothing else.
"""

import base64
import json
import sys
import zlib

try:
    import tomllib
except ModuleNotFoundError:
    sys.exit("This needs Python 3.11 or newer.")

PREFIX = "astral://theme?data="
LONGEST_LINK = 16 * 1024
# astral keeps only these parts of a shared theme.
SHARED = (
    "name", "description", "colors", "background", "radius", "font",
    "tint", "tokens", "elements", "living", "glass",
)


def main():
    if len(sys.argv) != 2:
        sys.exit("usage: theme-link.py <theme.toml>")

    with open(sys.argv[1], "rb") as file:
        theme = tomllib.load(file)

    if not theme.get("name") or not isinstance(theme.get("colors"), dict):
        sys.exit("A theme needs a name and a [colors] section (it may be empty).")

    kept = {key: theme[key] for key in SHARED if key in theme}
    text = json.dumps(kept, separators=(",", ":"), ensure_ascii=False)
    packed = zlib.compress(text.encode(), 9)
    link = PREFIX + base64.urlsafe_b64encode(packed).decode().rstrip("=")

    if len(link) > LONGEST_LINK:
        sys.exit(f"The link is {len(link)} characters; astral takes up to {LONGEST_LINK}.")

    print(link)


if __name__ == "__main__":
    main()
