#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
test "$(python3 -c 'print(__debug__)')" = True
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
export LEAN_PATH="$tmp"
for m in Grammar Response Axes Distributed Cycle27; do
 lean --root=../.. -DwarningAsError=true -o "$tmp/$m.olean" "../../$m.lean"
done
python3 cert.py > "$tmp/Cert.lean"
if grep -nE '\b(sorry|admit|axiom|unsafe|partial|native_decide|implemented_by)\b' Delay.lean "$tmp/Cert.lean"; then exit 1;fi
for m in Delay.lean "$tmp/Cert.lean";do
 lean -DwarningAsError=true "$m" >> "$tmp/audit"
done
python3 - "$tmp/audit" <<'PY'
import re,sys
lines=open(sys.argv[1]).read().splitlines()
assert len(set(lines))==len(lines)==520
for line in lines:
 m=re.fullmatch(r"'[^']+' (?:does not depend on any axioms|depends on axioms: \[(.*)\])",line)
 assert m and (not m[1] or set(m[1].split(', '))<={'propext','Classical.choice','Quot.sound'}),line
print("Lean audit OK")
PY
cp delay.py scan.py "$tmp/"
cp ../cg07.py "$tmp/cg07.py"
mkdir "$tmp/run"
(cd "$tmp/run" && python3 ../scan.py && python3 ../delay.py > delay.log)
for f in results.json cases.csv delay.log; do diff -u "$f" "$tmp/run/$f";done
echo PASS
