#!/bin/sh
# Run the same checks locally and on GitHub. All inputs are public, synthetic or statutory.
set -eu
cd "$(dirname "$0")/.."
export LEAN_NUM_THREADS="${LEAN_NUM_THREADS:-2}"
for area in constitution civil criminal; do
    python3 -I "$area/tools/no_sorry.py"
done
if grep -nwE 'admit|sorry|native_decide' Main.lean BrazilLaw.lean BrazilLaw/*.lean tests/*.lean; then
    exit 1
fi
LEAN_NUM_THREADS=1 lake build +BrLaw.Bill.Lint.LintRefs +BrLaw.Bill.Lint.BillRefsSites
lake build BrConst BrReview BrReview.Json
lake build
lake test
for example in constitution/examples/*.lean civil/examples/*.lean criminal/examples/*.lean; do
    lake env lean "$example"
done
for area in constitution civil criminal; do
    lake env lean "$area/tools/axioms.lean"
done
lake env lean tests/Axioms.lean
python3 -I -m unittest discover -s tests -v
