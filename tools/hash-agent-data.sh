#!/bin/sh
# Run after reviewing changes to the parsed statutes, citations and annotations.
set -eu
cd "$(dirname "$0")/.."
sha256sum constitution/data/corpus.json civil/data/cc.json criminal/data/corpus.json \
  constitution/results/cross/faults.jsonl \
  constitution/data/refs.json civil/data/refs.json criminal/data/refs.json \
  constitution/results/rules.jsonl civil/results/rules.jsonl criminal/results/rules.jsonl \
  constitution/results/faults.jsonl civil/results/faults.jsonl criminal/results/faults.jsonl
