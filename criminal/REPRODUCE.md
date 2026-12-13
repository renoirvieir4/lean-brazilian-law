# Reproduce

Everything the repository states can be rebuilt from the official pages it read.

1. **Install Lean** with elan; the toolchain is pinned in `lean-toolchain` (Lean 4.23.0). No Mathlib. Python 3.11 or
   later, standard library only.
   On the first build Lake fetches the Constitution revision in `lake-manifest.json`.
   Each build checks `BrPenal/Compatibility.lean` and the quotations under review.
   To upgrade the reference, change `rev` in `lakefile.toml`, run `lake update` and rebuild.
2. **The sources.** `data/source/` holds the Presidency's compiled pages as read on 8 December 2026 (their SHA-256 is
   recorded in `data/corpus.json`); `data/source2/` the enacted texts and amending laws each fault was checked against.
   To read the pages afresh, fetch the URLs listed in `tools/parse.py` (`INSTRUMENTS`) into `data/source/`; a newer
   compilation will differ where the law has changed since.
3. **Build everything:** `sh tools/build-all.sh`. It parses the pages, resolves the citations, reads every penalty,
   gathers the faults, writes the Lean files, builds them (the kernel re-proves every list and table), checks that no
   proof uses `sorry`, `admit` or `native_decide`, prints the axioms of every headline theorem, and writes the reports
   (`results/`, `REPORT.md`, `LOGIC.md`) and the READMEs, whose numbers all come from `results/`.
   The same script runs `lake test` and `lake env lean examples/Cases.lean` to check the
   [executable models](CASES.md) and examples.
4. **The readings** (the typed rules, the faults found by reading, the logic sweep) are data in `review/`: the specs
   the readers followed (`review/rules/SPEC.md`, `REVIEW.md`, `WHITECOLLAR.md`; `review/logic/SPEC.md`, `REVIEW.md`),
   their inputs, their outputs and the second readers' logs. To re-run one, give a reader the spec and the input file;
   `tools/rules_check.py` and `tools/logic_check.py` check its output mechanically before the build uses it.
5. **Search** needs nothing more: `python3 tools/search.py <words>`, or open `docs/index.html` over a local server.
