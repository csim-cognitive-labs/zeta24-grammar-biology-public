#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
test "$(python3 -c 'print(__debug__)')" = True
if grep -nE '\b(sorry|admit|axiom|unsafe|partial|native_decide|implemented_by)\b' Witness.lean; then exit 1;fi
lean -DwarningAsError=true Witness.lean > "$tmp/audit.log"
for m in search fronts; do python3 "$m.py" > "$tmp/$m.log";done
for m in search fronts audit;do diff -u "$m.log" "$tmp/$m.log";done
echo PASS
