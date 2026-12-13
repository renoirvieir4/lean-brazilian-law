# Brazilian Criminal Code and white-collar crime laws in Lean: report

Coverage, counts and changes, in the form of Lexifina's [lean-us-law REPORT.md](https://github.com/lexifina/lean-us-law/blob/main/REPORT.md). Every number here is computed from the data by `tools/report_md.py`; the faults themselves are in `results/faults.csv` (columns: `results/SCHEMA.md`), the logical ones described in full in [LOGIC.md](LOGIC.md).

## Coverage

| instrument | articles | units |
|---|---|---|
| Decreto-Lei nº 2.848, de 7 de dezembro de 1940 (Código Penal) | 434 | 1704 |
| Lei nº 7.492, de 16 de junho de 1986 (crimes contra o sistema financeiro nacional) | 35 | 85 |
| Lei nº 9.613, de 3 de março de 1998 (lavagem de dinheiro) | 28 | 159 |
| Lei nº 8.137, de 27 de dezembro de 1990 (crimes contra a ordem tributária, econômica e as relações de consumo) | 23 | 91 |
| Lei nº 6.385, de 7 de dezembro de 1976, arts. 27-C a 27-F (crimes contra o mercado de capitais) (excerpt) | 4 | 10 |
| Lei nº 12.850, de 2 de agosto de 2013 (organizações criminosas) | 36 | 172 |
| Lei nº 8.176, de 8 de fevereiro de 1991 (crimes contra a ordem econômica) | 10 | 26 |
| Lei nº 1.521, de 26 de dezembro de 1951 (crimes contra a economia popular) | 34 | 91 |
| Lei nº 4.729, de 14 de julho de 1965 (crime de sonegação fiscal) | 12 | 31 |
| Lei nº 12.846, de 1º de agosto de 2013 (Lei Anticorrupção: responsabilidade administrativa e civil de pessoas jurídicas) | 31 | 116 |
| Lei nº 9.099, de 26 de setembro de 1995, arts. 61 e 89 (infração de menor potencial ofensivo; suspensão condicional do processo) (excerpt) | 2 | 13 |
| Decreto-Lei nº 3.689, de 3 de outubro de 1941 (Código de Processo Penal), arts. 28-A (acordo de não persecução penal) e 313 (prisão preventiva) (excerpt) | 2 | 33 |

651 articles, 2531 units; 296 citations inside the corpus checked (368 cited units), 416 penalties read by the kernel, 2044 typed rules, every unit in force read by two readers.

## Faults

**96** faults: 77 the law's, 19 the compilation's.

| family | kind | proved | mechanical | reading | total |
|---|---|---|---|---|---|
| reference | `danglingRef` | 2 | 0 | 0 | 2 |
| reference | `refToInactive` | 3 | 0 | 0 | 3 |
| reference | `wrongReference` | 0 | 0 | 4 | 4 |
| numbering | `duplicateDesignation` | 1 | 0 | 0 | 1 |
| numbering | `designationGap` | 2 | 0 | 0 | 2 |
| numbering | `draftingRule` | 3 | 0 | 0 | 3 |
| wording | `wrongWord` | 0 | 0 | 17 | 17 |
| wording | `missingWord` | 0 | 0 | 2 | 2 |
| wording | `extraWord` | 1 | 0 | 1 | 2 |
| wording | `punctuation` | 2 | 0 | 14 | 16 |
| logic | `contradiction` | 1 | 0 | 1 | 2 |
| logic | `conflictingFigures` | 3 | 0 | 9 | 12 |
| logic | `vacuousCondition` | 1 | 0 | 0 | 1 |
| logic | `gap` | 0 | 0 | 2 | 2 |
| outdated | `expired` | 0 | 1 | 1 | 2 |
| outdated | `staleName` | 0 | 16 | 8 | 24 |
| outdated | `heldUnconstitutional` | 0 | 1 | 0 | 1 |
| **all** | | **19** | **18** | **59** | **96** |

Basis: `proved`, the Lean kernel proves the fault from the official structure or words (or over a model of them whose every phrase it checks); `mechanical`, a program check finds it and the kernel proves the textual half; `reading`, two independent readings agree (a reading-only fault is never marked proved).

Severity: high 15, low 45, medium 36.

## Readings

First reading of every unit in force (Claude Haiku 5.5) and a second (Claude Opus 5.5): 2027 units, 1755 encoded right, 272 corrected; flagged faults 43 confirmed, 59 rejected, 32 added by the second reader (third reading: 31 confirmed, 1 rejected).

## Changes

### 2026-12-09: The Criminal Code and the white-collar crime laws in Lean

- Corpus: the Código Penal and Leis 7.492/1986, 9.613/1998, 8.137/1990, 6.385/1976 (arts. 27-C to 27-F), 12.850/2013, 8.176/1991, 1.521/1951, 4.729/1965 and 12.846/2013, with Lei 9.099/1995 arts. 61 and 89 and CPP arts. 28-A and 313 for the procedural thresholds: every article and unit as Lean values, read from the Presidency's compiled texts.
- References inside each law and across laws, resolved and checked by the kernel; numbering and LC 95/1998 checks; figures in digits and words.
- Penalties read by the Lean kernel from the words (Sanction.read), with prescription (CP art. 109, its six bands proved to partition every maximum), lower offensive potential, suspension of the process, the non-prosecution agreement's and preventive detention's thresholds; the white-collar table proved whole.
- Every unit in force read into typed rules by Claude Haiku 5.5 and re-read by Claude Opus 5.5, with a white-collar protocol comparing every crime with the related crimes of the other laws; faults the second reader added read a third time.
- A sweep for Lexifina's five logical kinds (conflicting definitions, conflicting figures, conflicting rules, circular definitions, vacuous conditions) over the typed rules and the penalties, read by two readers; the arithmetic conflicts proved over Lean models (arts. 213, 337-P, 44/54/60, 226).
- Every fault checked against the enacted texts (the DOU of 1940, 1951 and 1990, and the amending laws): the law's, or the compilation's; the parser audited against the pages it read and the DOU texts.
- Reports in the form of Lexifina's lean-us-law: results/faults.csv and .jsonl, results/by-family/, results/logical.csv, results/summary.json, results/SCHEMA.md, REPORT.md, LOGIC.md; search and index in text, SQLite and Lean.

