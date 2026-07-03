#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
OUT="${1:-research-skills.tar.gz}"
TMPDIR="$(mktemp -d)"
trap 'rm -rf "$TMPDIR"' EXIT

mkdir -p "$TMPDIR/research-skills"
cp -R "$SCRIPT_DIR"/agents "$TMPDIR/research-skills/"
cp -R "$SCRIPT_DIR"/references "$TMPDIR/research-skills/"
cp -R "$SCRIPT_DIR"/scripts "$TMPDIR/research-skills/"
cp "$SCRIPT_DIR"/SKILL.md "$TMPDIR/research-skills/"
cp "$SCRIPT_DIR"/install.sh "$TMPDIR/research-skills/"

tar czf "$OUT" -C "$TMPDIR" research-skills
echo "Created package: $OUT"
