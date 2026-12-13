# Reproduce

Everything the repository states can be rebuilt from the official pages it read.

1. **Install Lean** with elan; the toolchain is pinned in `lean-toolchain` (Lean 4.23.0). No Mathlib. Python 3.11 or
   later, standard library only.
2. **The sources.** `data/source/` holds the Presidency's two pages of the Constitution as read on 9 December 2026
   (`constituicao.htm`, every wording with the superseded ones struck, which is the one parsed; `ConstituicaoCompilado.htm`,
   the text in force, used as a second witness); `data/source2/ec/` the Presidency's page of every amendment (EC 1/1992 to
   EC 142/2026, ECR 1 to 6/1994); `data/source2/` the Constitution and the ADCT of 1988 as published in the DOU (the
   Chamber of Deputies' transcriptions) and, in `data/source2/ec-dou/`, the DOU text of the amendments each fault was
   checked against. The SHA-256 of every page read is recorded in `data/corpus.json`. To read the pages afresh, fetch the
   URLs listed in `tools/parse.py` (`INSTRUMENTS`); a newer compilation will differ where the Constitution has changed.
3. **Build the Constitution** with `sh tools/build-all.sh`. It parses the pages, resolves the citations, gathers the faults, writes the Lean files, builds them (the kernel re-proves every list and table), checks that no
   proof uses `sorry`, `admit` or `native_decide`, prints the axioms of every headline theorem, and writes the reports
   (`results/`, `REPORT.md`, `LOGIC.md`) and the READMEs, whose numbers all come from `results/`. The kernel also reads
   the shares, schedules, ages, quorums and bracket tables of `BrConst/Quantities.lean` from the words.
   The same script runs `lake test` and `lake env lean examples/Cases.lean` to check the
   [executable models](CASES.md) and examples.
   The `BrConst` library has no code dependencies. To rebuild the optional combined audit, run
   `sh tools/build-cross.sh`. The separate package in `audit/` uses this local Constitution and fetches
   the two code revisions in `audit/lake-manifest.json`. It regenerates `BrReview/Data.lean` and the
   report and checks the quotations in all three sources with `lake -d audit build BrCross`.
4. **The readings** (the typed rules, the faults found by reading, the logic sweep) are data in `review/`: the specs
   the readers followed (`review/rules/SPEC.md`, `REVIEW.md`, `FOCUS.md`; `review/logic/SPEC.md`, `REVIEW.md`),
   their inputs, their outputs and the second readers' logs. To re-run one, give a reader the spec and the input file;
   `tools/rules_check.py` and `tools/logic_check.py` check its output mechanically before the build uses it.
5. **Search** needs nothing more: `python3 tools/search.py <words>`, or open `docs/index.html` over a local server.
