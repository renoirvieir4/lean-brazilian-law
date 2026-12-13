#!/bin/sh
# Rebuild the optional audit after fetching its pinned dependencies.
set -eu
export PATH="$HOME/.elan/bin:$PATH"
cd "$(dirname "$0")/.."
lake -d audit env true
# the cross-check of the Civil Code and the criminal laws against the Constitution (CROSSCHECK.md)
python3 -I tools/cross_harvest.py > /dev/null
python3 -I tools/cross_gen.py
lake -d audit build BrCross BrCross.Axioms
python3 -I tools/cross_origin.py > /dev/null
python3 -I tools/cross_report.py
python3 -I tools/no_sorry.py
python3 -I tools/readme_render.py
