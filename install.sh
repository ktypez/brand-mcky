#!/usr/bin/env bash
# Copy the icon set into each project's public/ folder.
# Default is a dry run: pass --apply to actually write.
set -euo pipefail
ROOT="$(cd "$(dirname "$0")" && pwd)"
APPLY=0
[[ "${1:-}" == "--apply" ]] && APPLY=1

declare -A TARGETS=(
  [mcky.space]="$HOME/projects/mcky.space/public"
  [truck]="$HOME/projects/truck/apps/web-svelte/public"
  [data]="$HOME/projects/data-ledger/web/public"
  [portal]="$HOME/projects/portal/public"
  [vaultctl]="$HOME/projects/vaultctl/vaultctl/web/public"
)

for brand in "${!TARGETS[@]}"; do
  dst="${TARGETS[$brand]}"
  [[ -d "$dst" ]] || { echo "skip $brand ($dst missing)"; continue; }
  for size in icon-512 icon-192 apple-180 favicon-32; do
    src="$ROOT/png/$brand-$size.png"
    echo "$brand: $(basename "$src") -> $dst/"
    if (( APPLY )); then cp -n "$src" "$dst/"; fi
  done
  echo "$brand: $brand-icon.svg -> $dst/"
  if (( APPLY )); then cp -n "$ROOT/svg/$brand-icon.svg" "$dst/"; fi
done
# mem serves its UI from Go (ui.go) and has no public/ folder; wire the SVG into the binary embed by hand.
echo "mem: assets stay in $ROOT; add them to mem's embedded UI when you want them served"
