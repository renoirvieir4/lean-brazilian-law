# Brazilian Civil Code in Lean: report

Coverage, counts and changes, in the form of Lexifina's [lean-us-law REPORT.md](https://github.com/lexifina/lean-us-law/blob/main/REPORT.md). Every number here is computed from the data by `tools/report_md.py`; the faults themselves are in `results/faults.csv` (columns: `results/SCHEMA.md`), the logical ones described in full in [LOGIC.md](LOGIC.md).

## Coverage

2092 articles and 3866 units of the Civil Code; every citation checked; 4189 typed rules; every unit in force read by two readers.

## Faults

**45** faults: 44 the law's, 1 the compilation's.

| family | kind | proved | mechanical | reading | total |
|---|---|---|---|---|---|
| reference | `refToInactive` | 4 | 0 | 0 | 4 |
| reference | `wrongReference` | 0 | 0 | 4 | 4 |
| wording | `wrongWord` | 0 | 0 | 19 | 19 |
| wording | `extraWord` | 0 | 0 | 2 | 2 |
| wording | `punctuation` | 2 | 0 | 0 | 2 |
| logic | `contradiction` | 1 | 0 | 0 | 1 |
| logic | `conflictingDefinition` | 0 | 0 | 1 | 1 |
| logic | `gap` | 1 | 0 | 1 | 2 |
| outdated | `expired` | 1 | 0 | 2 | 3 |
| outdated | `staleName` | 0 | 0 | 3 | 3 |
| outdated | `heldUnconstitutional` | 0 | 1 | 0 | 1 |
| outdated | `supersededByAmendment` | 0 | 3 | 0 | 3 |
| **all** | | **9** | **4** | **32** | **45** |

Basis: `proved`, the Lean kernel proves the fault from the official structure or words (or over a model of them whose every phrase it checks); `mechanical`, a program check finds it and the kernel proves the textual half; `reading`, two independent readings agree (a reading-only fault is never marked proved).

Severity: high 4, low 26, medium 15.

## Readings

First reading of every unit in force (Claude Haiku 5.5) and a second (Claude Opus 5.5): 3764 units, 3406 encoded right, 358 corrected; flagged faults 14 confirmed, 8 rejected, 20 added by the second reader.

## Changes

### 2026-12-09: Logical faults, Lexifina's five kinds; reports in Lexifina's format

- A sweep for conflicting definitions, conflicting figures, conflicting rules, circular definitions and vacuous conditions (tools/logic_sweep.py): 278 definitions, 58 pairs of rules setting different figures, 109 pairs with opposite force and 551 conditions read by a first reader (Claude Haiku 5.5) and a second (Claude Opus 5.5), with a third reading where the two differed. Its 8 first-reading findings were all rejected by the second reading (a special rule beside a general one in each case); the second reading's one addition (arts. 39, p.u. and 1.822) was rejected by the third. No new logical fault: the ones listed were already known.
- Two findings the Lean models had proved but the fault list did not count are now faults, with the new `model` evidence: the conflict inside art. 1.790 (contradiction: the caput confines the companion to goods acquired for value, inciso IV gives the whole estate; read as the caput says, art. 1.844 leaves the other goods to no one), and art. 1.551 (gap: the marriage below the minimum age forbidden 'em qualquer caso' by art. 1.520 since 2019 keeps no sanction when it resulted in pregnancy). Faults: 43 to 45; the law's: 42 to 44.
- Reports in the form of Lexifina's lean-us-law: results/faults.csv and .jsonl with its columns (family, kind, basis, citation, words, target_citation, explanation, severity, source, shape, screen_note, featured) plus origin; results/by-family/, results/logical.csv, results/summary.json and .csv, results/SCHEMA.md; this REPORT.md; LOGIC.md, every logical fault described in full.

### 2026-12-08: PL nº 4/2025 linted; search and index

- The reform bill as filed, applied to the Code in Lean and linted: 224 findings (87 proved, 1 counted, 136 read by two readers). Every article indexed and searchable, in text (index/, SQLite FTS5, docs/ search page) and in Lean (BrLaw.Index).

### 2026-12-08: Origin of every fault

- Every fault checked against the text as enacted (DOU 2002, Câmara transcription) and the amending laws: 42 the law's, 1 the compilation's, none the implementation's.

### 2026-12-08: The Civil Code in Lean

- 2,092 articles and 3,866 units as Lean values; citations, numbering, figures and 4,189 typed rules proved or checked by the kernel; 43 faults.

