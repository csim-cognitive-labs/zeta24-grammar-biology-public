#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum -c plan27.sha256
bash verify08.sh
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
if grep -nE '\b(sorry|admit|axiom|unsafe|partial|native_decide|implemented_by)\b' Cycle27.lean; then exit 1; fi
lake env lean -DwarningAsError=true -o .lake/build/lib/lean/Cycle27.olean Cycle27.lean
{ echo 'import Cycle27'; awk '/^theorem / {print "#print axioms CG."$2}' Cycle27.lean; } > "$tmp/Audit.lean"
lake env lean "$tmp/Audit.lean" | tee "$tmp/axioms"
python3 - "$tmp/axioms" <<'PY'
import re,sys,pathlib
expected=set(re.findall(r'^theorem (\w+)',pathlib.Path('Cycle27.lean').read_text(),re.M))
found=set()
for line in pathlib.Path(sys.argv[1]).read_text().splitlines():
    m=re.fullmatch(r"'CG\.(\w+)' (?:does not depend on any axioms|depends on axioms: \[(.*)\])",line)
    if not m: sys.exit(line)
    found.add(m[1])
    if m[2] and set(m[2].split(', '))-{'propext','Classical.choice','Quot.sound'}: sys.exit(line)
if not expected or found != expected: sys.exit('Incomplete audit')
print(len(found),'theorems audited')
PY
cp cycle27.py check27.py experiments07.py experiments08.py "$tmp/"
(cd "$tmp" && python3 cycle27.py && python3 check27.py)
diff -u results27.json "$tmp/results27.json"
diff -u certificates27.json "$tmp/certificates27.json"
echo 'CG01-27 reproduction PASS'
