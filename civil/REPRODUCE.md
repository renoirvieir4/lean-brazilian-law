# Reproduce from the official source

*Em português: [REPRODUCE.pt-BR.md](REPRODUCE.pt-BR.md).*

## 1. The source

The Civil Code as compiled by the Presidency of the Republic (Casa Civil, Subchefia para Assuntos Jurídicos), the
current text with every amendment noted beside the unit it changed:

```
https://www.planalto.gov.br/ccivil_03/leis/2002/l10406compilada.htm
```

The page read for this build is saved at `data/source/l10406compilada.htm` (Windows-1252, as served). Its SHA-256
is recorded in `data/cc.json` and in the header of `BrLaw/Code.lean`. To fetch a fresh copy (the server resets
connections from clients that send no browser user agent):

```sh
curl -L -A "Mozilla/5.0" -H "Accept-Language: pt-BR" \
  -o data/source/l10406compilada.htm \
  https://www.planalto.gov.br/ccivil_03/leis/2002/l10406compilada.htm
```

A fresh copy will differ when the Code has been amended since; every count is regenerated from it.

The independent sources each fault is checked against are in `data/source2/`: the Câmara dos Deputados transcription
of the Code as published in the DOU (`camara-original.html`, from
`https://www2.camara.leg.br/legin/fed/lei/2002/lei-10406-10-janeiro-2002-432893-publicacaooriginal-1-pl.html`), the
Planalto pages of the amending laws (Leis 13.146/2015, 13.105/2015, 13.777/2018, 11.127/2005), the Planalto page of the
Code with superseded wording struck through, and the Civil Code of 1916 (`L3071.htm`).

The reform bill, PL nº 4/2025, comes from the Senate's open-data API (matter 166998). The two texts linted are:

```sh
# the bill as filed ("Projeto de Lei Ordinária", 31 Jan 2025)
curl -L -o data/bill/pl4-2025-inicial.pdf \
  https://legis.senado.leg.br/sdleg-getter/dadosabertos/documento/90974bb3-27e0-46af-976a-99a7ebe3584d
# the avulso ("Avulso inicial da matéria", 7 Feb 2025)
curl -L -o data/bill/pl4-2025-avulso.pdf \
  https://legis.senado.leg.br/sdleg-getter/dadosabertos/documento/e5bd7def-215d-4fa1-a8c0-cde022119b5e
# every document of the matter, to find later versions
curl -H "Accept: application/json" https://legis.senado.leg.br/dadosabertos/materia/textos/166998
```

`pdftotext` (poppler) reads the PDFs; `-layout` is required (the plain mode reorders the bill's Art. 20).

## 2. Regenerate and build

Python 3 (standard library only) and Lean 4.23.0 (pinned in `lean-toolchain`; install with
[elan](https://github.com/leanprover/elan)).

On the first build Lake fetches the Constitution revision in `lake-manifest.json`.
Each build checks `BrLaw/Compatibility.lean` and the quotations under review.
To upgrade the reference, change `rev` in `lakefile.toml`, run `lake update` and rebuild.

```sh
sh tools/build-all.sh
```

which runs, in order:

| step | program | output |
|---|---|---|
| structure | `tools/parse.py` | `data/cc.json`: articles, units, words, notes, status |
| references | `tools/refs.py` (+ `data/refs-overrides.json`) | `data/refs.json` |
| Lean data and checks | `tools/generate.py` | `BrLaw/Code/*.lean`, `BrLaw/Code.lean`, `BrLaw/Refs.lean`, `BrLaw/Checks.lean` |
| faults found by reading | `tools/harvest_faults.py` | `data/faults-reading.json`, `results/fault-candidates.json` |
| faults and figures | `tools/faults_gen.py` (+ `data/faults-curated.json`; each fault's origin from `tools/verify_faults.py`) | `BrLaw/Faults.lean`, `BrLaw/Figures.lean`, `results/faults.*` |
| origin audit | `tools/verify_faults.py` (against `data/source2/`) | `results/fault-origin.json`: each fault's origin, and every unit checked against the page and the enacted text |
| rules layer | `tools/rules_gen.py` (from `review/rules/out/`) | `BrLaw/Rules/B*.lean` |
| the bill | `tools/bill_parse.py filed` / `avulso` | `data/bill/pl4.json`, `pl4-avulso.json`: instructions, Livro VI, revocations |
| the bill's lint | `tools/bill_lint.py filed` / `avulso` | `data/bill/lint*.json`, `amended*.json`, `refs*.json` (the expected lists) |
| the bill's parse, checked | `tools/bill_verify.py` | `data/bill/verify.json`: every article's units read afresh from both PDFs |
| the bill's findings | `tools/bill_faults.py` (+ `review/bill/`) | `results/bill-lint.*`, `results/bill-faults.json` |
| the bill in Lean | `tools/bill_gen.py` | `BrLaw/Bill/Data*.lean`, `BrLaw/Bill/Amended.lean`, `BrLaw/Bill/Lint/*.lean` |
| index | `tools/index.py` | `index/`, `docs/search.json` |
| proof | `lake build BrLaw` | every theorem checked by the kernel |
| cases | `lake test`, `lake env lean examples/Cases.lean` | [executable rules](CASES.md), boundary tests and examples |
| audit | `tools/no_sorry.py`, `tools/axioms.lean` | no forbidden tactic; the axioms each headline theorem uses |

Then `python3 -I tools/results.py` writes `results/counts.json`, the source of every number in the README. The reading
lint of the bill (`review/bill/`) is a reading, like the rules layer: `review/bill/SPEC.md` is its spec,
`review/bill/out/` the first reading's findings, `review/bill/second/` the second reading's verdicts, and
`tools/bill_check.py --all` re-runs its mechanical checks.

## 3. The rules layer

The rules layer is a reading, not a program: `review/rules/SPEC.md` is the encoding spec the first reader followed,
`review/rules/REVIEW.md` the protocol of the second reading, `review/rules/input/` the words each reader was given,
`review/rules/out/` the reviewed encoding (one file per article), and `review/rules/review/` the second reader's log,
unit by unit. `tools/rules_check.py --all` re-runs the mechanical checks on it; the kernel re-runs them in
`BrLaw/Rules/`.
