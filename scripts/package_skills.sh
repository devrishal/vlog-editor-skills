#!/usr/bin/env bash
# Build one uploadable .zip per skill into dist/ (for Claude.ai / Claude desktop: Settings > Capabilities > Skills).
set -euo pipefail
cd "$(dirname "$0")/.."
rm -rf dist && mkdir -p dist
for dir in skills/*/; do
  name=$(basename "$dir")
  (cd skills && zip -qr "../dist/${name}.zip" "$name")
  echo "dist/${name}.zip"
done
