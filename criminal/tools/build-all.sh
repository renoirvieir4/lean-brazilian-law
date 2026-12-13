#!/bin/sh
# Regenerate every Lean file from the data, build the library, check that no proof uses sorry, admit or native_decide,
# print the axioms of every headline theorem, and write the reports and the READMEs.
# Usage: sh tools/build-all.sh
set -e
export PATH="$HOME/.elan/bin:$PATH"
cd "$(dirname "$0")/.."
python3 -I tools/parse.py
python3 -I tools/refs_corpus.py
python3 -I tools/generate.py > /dev/null
python3 -I tools/penalties_gen.py > /dev/null
python3 -I tools/harvest_faults.py
python3 -I tools/logic_harvest.py
python3 -I tools/faults_gen.py
python3 -I tools/rules_gen.py
python3 -I tools/audit_units.py > /dev/null
# the text index and the search page
python3 -I tools/index.py
# proofs
lake -d .. build BrPenal
lake -d .. exe law criminal
(cd .. && lake env lean criminal/examples/Cases.lean)
python3 -I tools/no_sorry.py
(cd .. && lake env lean criminal/tools/axioms.lean)
# reports in the form of Lexifina's, and the READMEs (every number from results/)
python3 -I tools/results.py > /dev/null
python3 -I tools/report.py > /dev/null
python3 -I tools/logic_report.py
python3 -I tools/report_md.py
python3 -I tools/readme_render.py
echo "BUILD-ALL DONE"
