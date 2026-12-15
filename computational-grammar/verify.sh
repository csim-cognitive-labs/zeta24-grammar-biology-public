#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
lean --version
sha256sum -c protocol.sha256
if grep -nE '\b(sorry|admit|axiom|unsafe|partial|native_decide|implemented_by)\b' Grammar.lean; then exit 1; fi
lake build
lake env lean -DwarningAsError=true Grammar.lean
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
{ echo 'import Grammar'; awk '/^theorem / {print "#print axioms CG."$2}' Grammar.lean; } > "$tmp/Audit.lean"
lake env lean "$tmp/Audit.lean" | tee "$tmp/axioms"
python3 - "$tmp/axioms" <<'PY'
import re,sys,pathlib
expected=set(re.findall(r'^theorem (\w+)',pathlib.Path('Grammar.lean').read_text(),re.M))
found=set()
for line in pathlib.Path(sys.argv[1]).read_text().splitlines():
    m=re.fullmatch(r"'CG\.(\w+)' (?:does not depend on any axioms|depends on axioms: \[(.*)\])",line)
    if not m: sys.exit(line)
    found.add(m[1])
    if m[2] and set(m[2].split(', '))-{'propext','Classical.choice','Quot.sound'}: sys.exit(line)
if not expected or found != expected: sys.exit('Incomplete audit')
print(len(found),'theorems audited')
PY
python3 enumerate.py > "$tmp/new.json"
diff -u results.json "$tmp/new.json"
python3 compression_check.py > "$tmp/compression.json"
diff -u compression.json "$tmp/compression.json"
echo 'Reproduction PASS'
