#!/usr/bin/env bash
# Fetch the restricted-license portion of the benchmark corpus.
#
# These files are NOT redistributed in this repository for license reasons
# (GPL project test data, or upstream repositories with no license grant).
# This script clones each upstream repository at the exact pinned commit used
# in the benchmark and materializes only the referenced files under
# external-corpus/<source>/.
#
# Usage: scripts/fetch_restricted_corpus.sh [dest-dir]   (default: external-corpus)
set -euo pipefail
DEST="${1:-external-corpus}"
mkdir -p "$DEST/.clones"

clone_at() { # repo-url commit name
  local url="$1" commit="$2" name="$3"
  local dir="$DEST/.clones/$name"
  if [ ! -d "$dir/.git" ]; then
    git clone --filter=blob:none --quiet "$url" "$dir"
  fi
  git -C "$dir" checkout --quiet "$commit" 2>/dev/null || {
    git -C "$dir" fetch --quiet origin "$commit" && git -C "$dir" checkout --quiet "$commit"
  }
}

clone_at https://github.com/LibreDWG/libredwg.git bb17971e1952 libredwg
clone_at https://github.com/vjmap/vjmap-playground.git c52df094e58c vjmap-playground
clone_at https://github.com/Mozahid-AIUB/architectural-electrical-mechanical-Autocad_Design.git 6400cf384978 aem-autocad-design
clone_at https://github.com/storytold/cadcraft-corpus.git d62336b8a369 cadcraft-corpus
clone_at https://github.com/akaiHuang/cad-intelligent-recognizer.git 3b085eecab73 cad-intelligent-recognizer
clone_at https://github.com/haiha-ux/cad-sample-tests.git 150f4dce05a4 cad-sample-tests
clone_at https://github.com/qinchuan1122/cad-dwg-reader.git b22d8c28e92d cad-dwg-reader
clone_at https://github.com/gujiu502/AutoCAD-Control-Engineering.git d8962c82fdf5 AutoCAD-Control-Engineering

missing=0; present=0
while IFS= read -r rel; do
  src="${rel%%/*}"; rest="${rel#*/}"
  dst="$DEST/$rel"
  mkdir -p "$(dirname "$dst")"
  if [ -f "$DEST/.clones/$src/$rest" ]; then
    [ -f "$dst" ] || cp "$DEST/.clones/$src/$rest" "$dst"
    present=$((present+1))
  else
    echo "WARN missing upstream: $rel" >&2
    missing=$((missing+1))
  fi
done < "$(dirname "$0")/../manifests/restricted-corpus-files.txt"
echo "restricted corpus: $present files materialized, $missing missing upstream"
