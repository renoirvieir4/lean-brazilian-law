#!/bin/sh
# Regenerate every Lean file from the data, build the library, and check that no proof uses sorry, admit or
# native_decide, then print the axioms of every headline theorem.
# Usage: sh tools/build-all.sh
set -e
export PATH="$HOME/.elan/bin:$PATH"
cd "$(dirname "$0")/.."
python3 -I tools/parse.py
python3 -I tools/refs.py
python3 -I tools/generate.py > /dev/null
python3 -I tools/harvest_faults.py
python3 -I tools/logic_harvest.py
python3 -I tools/faults_gen.py
python3 -I tools/verify_faults.py | grep "units checked"
python3 -I tools/rules_gen.py
# PL nº 4/2025: the filed bill (linted in Lean) and the avulso (linted to compare)
python3 -I tools/bill_parse.py filed
python3 -I tools/bill_parse.py avulso
python3 -I tools/bill_lint.py filed > /dev/null
python3 -I tools/bill_lint.py avulso > /dev/null
python3 -I tools/bill_verify.py | head -1
python3 -I tools/bill_faults.py
python3 -I tools/bill_gen.py
# the text index and the search page
python3 -I tools/index.py
# proofs
lake -d .. build BrLaw
lake -d .. exe law civil
(cd .. && lake env lean civil/examples/Cases.lean)
python3 -I tools/no_sorry.py
(cd .. && lake env lean civil/tools/axioms.lean)
python3 -I tools/results.py > /dev/null
# reports in the form of Lexifina's: results/faults.csv and friends, REPORT.md, LOGIC.md
python3 -I tools/report.py > /dev/null
python3 -I tools/logic_report.py
python3 -I tools/report_md.py
echo "BUILD-ALL DONE"
