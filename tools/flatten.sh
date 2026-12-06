#!/usr/bin/env bash
# Copy every file under project/ into one flat folder, as the claude.ai project
# holds them, so links between pages (which use bare file names) work when the
# pages are opened locally.
# Usage: bash tools/flatten.sh [output_dir]   (default: ./flat, git-ignored)
set -euo pipefail

cd "$(dirname "$0")/.."
python3 tools/check_layout.py project >/dev/null || {
  echo "Layout check failed; run: python3 tools/check_layout.py" >&2
  exit 1
}

out="${1:-flat}"
rm -rf "$out"
mkdir -p "$out"
find project -type f ! -name .gitkeep ! -name MANIFEST.md -exec cp -p {} "$out"/ \;
echo "$(find "$out" -type f | wc -l) files copied to $out/; open $out/sa_curriculum.html to browse"
