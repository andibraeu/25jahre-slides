#!/usr/bin/env bash
# Baut alle Module (oder die angegebenen) als ODP und PDF nach build/,
# ohne Argumente zusätzlich alle Vorträge aus vortraege/*.yaml.
# PPTX dient nur als Zwischenformat, weil Pandoc nicht direkt ODP schreibt.
#
# Benötigt: pandoc, LibreOffice (soffice)
# Aufruf:   scripts/build.sh                     # alle Module
#           scripts/build.sh 01-vision-und-werte  # nur ein Modul
set -euo pipefail

root="$(cd "$(dirname "$0")/.." && pwd)"
out="$root/build"
tmp="$(mktemp -d)"
trap 'rm -rf "$tmp"' EXIT
mkdir -p "$out"

# Module werden im Layout LAYOUT gebaut (Standard: freifunk)
layout="${LAYOUT:-freifunk}"
ref=(--reference-doc "$root/template/$layout/reference.pptx")

if [ $# -gt 0 ]; then modules=("$@"); else
  modules=(); for d in "$root"/module/*/; do modules+=("$(basename "$d")"); done
fi

for m in "${modules[@]}"; do
  dir="$root/module/$m"
  [ -f "$dir/folien.md" ] || { echo "Überspringe $m (keine folien.md)"; continue; }
  echo "Baue $m"
  (cd "$dir" && pandoc folien.md "${ref[@]}" -o "$tmp/$m.pptx")
  soffice --headless --convert-to odp --outdir "$out" "$tmp/$m.pptx" >/dev/null
  soffice --headless --convert-to pdf --outdir "$out" "$tmp/$m.pptx" >/dev/null
done

if [ $# -eq 0 ]; then
  for v in "$root"/vortraege/*.yaml; do
    [ -e "$v" ] || continue
    echo "Baue Vortrag $(basename "$v" .yaml)"
    "$root/scripts/vortrag.py" "$v"
  done
fi

echo "Fertig: $out"
