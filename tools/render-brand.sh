#!/bin/sh
# Export the original vector artwork as PNG for README and social cards.
set -eu
cd "$(dirname "$0")/.."
python3 tools/brand.py
for lang in ru en; do
    for theme in light dark; do
        python3 -m cairosvg "assets/brand/cover-$lang-$theme.svg" -o "assets/brand/pointnote-$lang-$theme.png"
    done
    python3 -m cairosvg "assets/brand/social-$lang.svg" -o "docs/social-$lang.png"
done
