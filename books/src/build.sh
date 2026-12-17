#!/usr/bin/env bash
# Rebuild every book: ./build.sh [out_dir]   (default: ../)
set -euo pipefail
cd "$(dirname "$0")"
OUT="${1:-..}"
TMP="$(mktemp -d)"
for b in bonjou respire soccer; do
  [ -f "$b.py" ] || continue
  python3 "$b.py" "$TMP/$b.html"
done
[ -f "$TMP/bonjou.html" ]  && node render.cjs "$TMP/bonjou.html"  "$OUT/Bonjou_My_First_Kreyol_Words.pdf"
[ -f "$TMP/respire.html" ] && node render.cjs "$TMP/respire.html" "$OUT/Respire_ak_Mwen_Breathe_With_Me.pdf"
[ -f "$TMP/soccer.html" ]  && node render.cjs "$TMP/soccer.html"  "$OUT/Ann_Jwe_Foutbol_Lets_Play_Soccer.pdf"
rm -rf "$TMP"
