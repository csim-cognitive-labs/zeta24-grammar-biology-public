#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum -c protocol07.sha256
bash verify02.sh
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
if grep -nE '\b(sorry|admit|axiom|unsafe|partial|native_decide|implemented_by)\b' Axes.lean; then exit 1; fi
lake env lean -DwarningAsError=true -o .lake/build/lib/lean/Axes.olean Axes.lean
{ echo 'import Axes'; awk '/^theorem / {print "#print axioms CG."$2}' Axes.lean; } > "$tmp/Audit.lean"
lake env lean "$tmp/Audit.lean" | tee "$tmp/axioms"
python3 - "$tmp/axioms" <<'PY'
import re,sys,pathlib
expected=set(re.findall(r'^theorem (\w+)',pathlib.Path('Axes.lean').read_text(),re.M))
found=set()
for line in pathlib.Path(sys.argv[1]).read_text().splitlines():
    m=re.fullmatch(r"'CG\.(\w+)' (?:does not depend on any axioms|depends on axioms: \[(.*)\])",line)
    if not m: sys.exit(line)
    found.add(m[1])
    if m[2] and set(m[2].split(', '))-{'propext','Classical.choice','Quot.sound'}: sys.exit(line)
if not expected or found != expected: sys.exit('Incomplete audit')
print(len(found),'theorems audited')
PY
python3 experiments07.py > "$tmp/new.json"
diff -u results07.json "$tmp/new.json"
python3 unbounded.py > "$tmp/more.json"
diff -u unbounded.json "$tmp/more.json"
echo 'CG07 reproduction PASS'
