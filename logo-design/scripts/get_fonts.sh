#!/usr/bin/env bash
# Downloads the open-licence (SIL OFL) Google Fonts used in the test runs into ./fonts
set -e
mkdir -p fonts && cd fonts
base=https://raw.githubusercontent.com/google/fonts/main/ofl
for f in "manrope/Manrope[wght].ttf" "spacegrotesk/SpaceGrotesk[wght].ttf" "familjengrotesk/FamiljenGrotesk[wght].ttf" \
  "archivo/Archivo[wdth,wght].ttf" "fraunces/Fraunces[SOFT,WONK,opsz,wght].ttf" "instrumentserif/InstrumentSerif-Regular.ttf" \
  "instrumentserif/InstrumentSerif-Italic.ttf" "dmserifdisplay/DMSerifDisplay-Regular.ttf" "ibmplexmono/IBMPlexMono-Medium.ttf" \
  "hind/Hind-SemiBold.ttf" "youngserif/YoungSerif-Regular.ttf" "syne/Syne[wght].ttf" "unbounded/Unbounded[wght].ttf"; do
  u=$(echo "$f" | sed 's/\[/%5B/g; s/\]/%5D/g; s/,/%2C/g')
  curl -sfL "$base/$u" -o "$(basename "$f")" && echo "ok  $(basename "$f")" || echo "skip $(basename "$f")"
done
