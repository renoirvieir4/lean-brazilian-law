# Brazilian Federal Constitution in Lean: report

Coverage, counts and changes, in the form of Lexifina's [lean-us-law REPORT.md](https://github.com/lexifina/lean-us-law/blob/main/REPORT.md). Every number here is computed from the data by `tools/report_md.py`; the faults themselves are in `results/faults.csv` (columns: `results/SCHEMA.md`), the logical ones described in full in [LOGIC.md](LOGIC.md).

## Coverage

| instrument | articles | units |
|---|---|---|
| Constituição da República Federativa do Brasil de 1988 | 278 | 2737 |
| Ato das Disposições Constitucionais Transitórias | 150 | 723 |
| the own articles of 148 amendments (EC 1/1992 to EC 142/2026, ECR 1 to 6/1994) | 612 (237 of them amending clauses, executed) | 1245 |

1040 articles, 4705 units (4352 in force, read); 1582 citations inside the corpus checked (2085 cited units, 29 failing); 687 figures in digits and words checked by the kernel; 79 shares, ages, years and quorums read by the kernel in 9 groups of theorems and 2 bracket tables; 4552 typed rules; every unit in force read by two readers.

Audit of the reading: every unit's words occur in the page they were read from (4608 of 4608); every unit without an amendment note was looked for in the text of 1988 as published (1585 of 1609 found word for word; the rest are listed in `results/unit-audit.json`); every unit in force was looked for in the Presidency's second page of the text in force, ConstituicaoCompilado.htm (3377 of 3380).

### Differences between printings, not counted as faults

The Presidency's two pages of the Constitution disagree in these units (the corpus reads constituicao.htm):

- CF:100 `p11`: “” / “comautoaplicabilidadeparaauniao” (letters only, accents and spaces folded; left: the page read, right: ConstituicaoCompilado.htm)
- CF:173 `p4`: “a” / “4” (letters only, accents and spaces folded; left: the page read, right: ConstituicaoCompilado.htm)
- ADCT:70 `caput`: “equ” / “” (letters only, accents and spaces folded; left: the page read, right: ConstituicaoCompilado.htm)

These units without an amendment note differ from the Chamber of Deputies' transcription of the 1988 DOU (letters only, accents, hyphens and spaces folded; left: the compilation, right: the transcription). Without the DOU scan, which the Imprensa Nacional serves only behind a captcha, the two transcriptions cannot be told apart; one becomes a fault only where a reading also finds the compiled words wrong:

- CF:5 `LV`: “” / “a” (another unit of the article carries an amendment's note)
- CF:7 `IV`: “” / “s” (another unit of the article carries an amendment's note)
- CF:33 `p3`: “” / “s”
- CF:84 `XXIII`: “o” / “a” (another unit of the article carries an amendment's note)
- CF:102 `I/q`: “s” / “”; “s” / “” (another unit of the article carries an amendment's note)
- CF:104 `pu/II`: “” / “dos” (another unit of the article carries an amendment's note)
- CF:105 `p1`: “funcion” / “”; “a” / “t105c”; “jun” / “mpe” (another unit of the article carries an amendment's note)
- CF:150 `p3`: “” / “m” (another unit of the article carries an amendment's note)
- CF:155 `p1/III`: “t” / “”; “” / “a” (another unit of the article carries an amendment's note)
- CF:165 `p11/I`: “subordinaseaocumprimentodedispositivosconstitucionaiselegais” / “” (another unit of the article carries an amendment's note)
- CF:165 `p11/II`: “naoseaplicanoscasosdeimpedimentosdeordemtecnicadevidamenteju” / “” (another unit of the article carries an amendment's note)
- CF:165 `p11/III`: “aplicaseexclusivamenteasdespesasprimariasdiscricionarias” / “” (another unit of the article carries an amendment's note)
- CF:166 `p3/II/c`: “” / “o” (another unit of the article carries an amendment's note)
- CF:224 `caput`: “seu” / “”
- ADCT:14 `p2`: “” / “os”
- ADCT:25 `p1`: “o” / “”; “” / “s”
- ADCT:25 `p1/II`: “” / “s”
- ADCT:25 `p1/III`: “” / “s”
- ADCT:25 `p2`: “o” / “”; “” / “s”
- ADCT:41 `p3`: “constitucional” / “”
- ADCT:47 `II`: “a” / “”; “” / “s”
- ADCT:51 `p1`: “a” / “o”
- ADCT:70 `caput`: “f” / “”; “” / “a”
- ADCT:126 `I`: “seraocobrados” / “” (another unit of the article carries an amendment's note)

## Faults

**177** faults: 122 the law's, 55 the compilation's.

| family | kind | proved | mechanical | reading | total |
|---|---|---|---|---|---|
| reference | `danglingRef` | 12 | 0 | 0 | 12 |
| reference | `refToInactive` | 16 | 0 | 0 | 16 |
| reference | `wrongReference` | 12 | 0 | 5 | 17 |
| numbering | `draftingRule` | 4 | 0 | 0 | 4 |
| wording | `wrongWord` | 0 | 0 | 20 | 20 |
| wording | `missingWord` | 0 | 2 | 5 | 7 |
| wording | `extraWord` | 0 | 0 | 1 | 1 |
| wording | `punctuation` | 46 | 19 | 21 | 86 |
| wording | `figureSlip` | 1 | 0 | 0 | 1 |
| logic | `conflictingFigures` | 2 | 0 | 0 | 2 |
| logic | `vacuousCondition` | 2 | 0 | 0 | 2 |
| logic | `gap` | 2 | 0 | 1 | 3 |
| outdated | `heldUnconstitutional` | 0 | 6 | 0 | 6 |
| **all** | | **97** | **27** | **53** | **177** |

Basis: `proved`, the Lean kernel proves the fault from the official structure or words (or over a model of them whose every phrase it checks); `mechanical`, a program check finds it and the kernel proves the textual half; `reading`, two independent readings agree (a reading-only fault is never marked proved).

Severity: high 12, medium 45, low 120.

## Readings

First reading of every unit in force (Claude Haiku 5.5) and a second (Claude Opus 5.5): 4352 units, 3902 encoded right, 450 corrected; flagged faults 41 confirmed, 10 rejected, 52 added by the second reader (third reading: 37 confirmed, 1 rejected; 14 repeat a fault a program proves at the same unit, and are reported with that evidence).

## Changes

### 2026-12-09: First release: the Constitution, the ADCT and the amendments in Lean

- Parsed the Presidency's page of the Constitution with every wording (constituicao.htm), the ADCT on the same page, and the pages of all 148 amendments (EC 1/1992 to EC 142/2026, ECR 1 to 6/1994): 1,040 articles, 4,705 units. An amendment's articles that only write text into the Constitution are kept as their lead-ins.
- Audited the parse: every unit's words occur in the page read; every unit without an amendment note was looked for in the Constitution and the ADCT of 1988 as published (the Chamber of Deputies' transcriptions of the DOU); every unit in force was looked for in the Presidency's second page of the text in force (ConstituicaoCompilado.htm).
- Parser fixes found by the audit and the readers, before any fault was published: lettered incisos printed without a dash ('V-A as causas', art. 109; 'I-A o Conselho', art. 92) had overwritten the inciso before them; units worded 'revogada' by an amendment (EC 131/2023, art. 12, § 4º, II) are revoked; the DOU's bold style with margins ('o<strong>caput</strong>deste') renders a space; a link that ends inside a word ('Constituição Federa</a>l') renders no space.
- Citation reader: lists of articles each with its own subdivisions ('arts. 37, XI, 39, § 4º, 150, II'), alíneas after incisos ('art. 102, I, a'), 'do referido artigo' and 'do mesmo artigo', the instrument a bare number means in the ADCT and in an amendment, ranges checked at their ends, amending and revoking clauses not checked; corrections from the second readers' logs applied as overrides.
- Kernel: decimal percentages, 'avos', 'e meio' and centavos read from words (figureAgrees); quantities (pctValue, natValue, fracValue), bracket tables (boundaryFaults), list items closed with a full stop (listStopFaults), paragraphs printed without their sign, amendment self-references.
- Quantities proved: art. 159, I shares; art. 212-A, V; ADCT art. 60 year by year; ADCT arts. 128 and 131; appointment windows against compulsory retirement; eligibility ages; quorums; the population brackets of arts. 29, IV and 29-A.
- Court holdings recorded from the Senate's and the Chamber's records of the acórdãos (ADIs 4.357/4.425, 3.105/3.128, 4.307) and the OAB's report of ADIs 7.047/7.064; the Court's own pages refuse automated reading.
- Reading: 25 batches, every unit in force read by Claude Haiku 5.5 and re-read by Claude Opus 5.5; the faults the second reader added went to a third, blind reading.
- Logic sweep for Lexifina's five kinds: 236 definitions, 220 pairs of differing figures, 190 pairs of opposite force and 682 conditions read by a first and a second reader, and every finding the two did not share settled by a third: of five first-reading findings, all rejected (a later amendment re-fixing the RGPS ceiling from its own date; nested interest tiers; a special rule beside a general one); one added and confirmed (ADCT art. 99, I, a row for 2015 in an amendment that took effect in 2016), proved from the dates.
- Origins settled more strictly: quotes are matched as whole words ('de 199' is not found inside 'de 1997'); a word fault is compared with its accents and crases kept (undoing only the 2009 spelling agreement), so 'Policias', 'e assegurada' and 'a manutenção' are the compilation's where the published text reads 'Polícias', 'é assegurada' and 'à manutenção'; a mark missing at the end of a unit is the compilation's where the published text ends the unit with it. Fourteen faults moved from the law to the compilation.
- DOU transcriptions added for EC 10, 12, 14, 15, 18, 24, 31, 52, 105 and 136 and ECR 2; EC 142/2026 is checked against its own page, the Chamber having no transcription yet.
- Explanations in English for every reading fault; where a reader said where a slip lies, the origin column, settled from the sources, takes its place (the reader's words stay in the evidence).

