# Lean Brazilian Federal Constitution

[![Lean CI](https://github.com/renoirvieir4/lean-brazilian-federal-constitution/actions/workflows/lean.yml/badge.svg?branch=main&event=push)](https://github.com/renoirvieir4/lean-brazilian-federal-constitution/actions/workflows/lean.yml)

**A Constituição da República Federativa do Brasil de 1988 em Lean.** The Brazilian Federal Constitution of 1988, the
Ato das Disposições Constitucionais Transitórias (ADCT) and the own articles of every one of its 148 amendments (EC 1/1992
to EC 142/2026, and the six revision amendments of 1994), written in Lean 4, so a proof checker can check what the
Constitution says about itself and find where it fails.

Every article and every unit below it (caput, incisos, alíneas, itens, parágrafos) is a Lean value: its words, the
amendment notes the official compilation prints beside it, and whether it is in force or revoked. Every cross-reference
is read and resolved, between the permanent text, the ADCT and the amendments, and the kernel proves exactly which ones
point at nothing or at text no longer in force. **The kernel reads the Constitution's figures itself**: every figure
printed in digits and words agrees with itself ({{figures}} of them), the revenue shares of art. 159 add up to their
total, the FUNDEB phase-in of ADCT art. 60 adds up year by year and ends where art. 212-A stands, the tax reform's
schedules fit their periods, every court's appointment window closes before compulsory retirement, and the population
brackets of arts. 29 and 29-A are checked value by value at every boundary. Every unit in force is encoded as typed rules
(rights, duties, competences, allocations of public money, transitions, ...) by one reader and checked by a second.
Faults are listed with their evidence, in the form of Lexifina's reports, and with where they come from: the
Constitution as promulgated or amended, or the compilation the Presidency publishes.

**The Constitution governs both code projects.** The [Civil Code](https://github.com/renoirvieir4/lean-brazilian-civil-code)
and the [criminal laws](https://github.com/renoirvieir4/lean-brazilian-criminal-code) import this library
and prove selected rules against its [constitutional guarantees](BrConst/Guarantees.lean).
[Constitutional priority](BrConst/Compatibility.lean) resolves a direct conflict on the same issue.
`BrConst` builds independently. Run `sh tools/build-cross.sh` for the optional [combined audit](CROSSCHECK.md),
which preserves unresolved findings for review.

*Leia em português: [README.pt-BR.md](README.pt-BR.md).*

## Executable rules and reasoning in Lean

Check quorums, the two rounds of an amendment, selected candidacy conditions, military service and
municipal limits. With 81 members the example needs 49 votes, so 48 fall short.

```sh
lake exe cases '{"vote":{"quorum":"amendment","members":81,"yes":48}}'
lake exe cases
lake test
```

The first command evaluates one case. The second prints sample inputs and outputs for every query.
The third checks the [regression examples](BrConst/Cases/Tests.lean). Results distinguish missing evidence,
judgments reserved for a reader and a rule blocked by a fact or exception.

The [case guide](CASES.md) maps the code to the [Lean Law Map](https://lszoszk.github.io/lean-law-map/).
Alongside the structural checks (A) it covers executable rules with all-input proofs (B), defeasible
reasoning (C) and proofs about the logic of duty, permission and prohibition (D).

## Inconsistencies found in the Constitution

**{{faultsLaw}} inconsistencies in the Constitution itself**, each checked against the text as promulgated (the
Constitution and the ADCT of 1988 as published in the Diário Oficial, or the amendment that wrote the faulty words),
and **{{faultsComp}} more in the official compilation only**. None is an artifact of this project (see
[Law or implementation?](#law-or-implementation)). By family, in the law: {{law_reference}} citations that lead nowhere
they should, {{law_numbering_en}}, {{law_wording}} wording slips, {{law_logic}} logical faults and
{{law_outdated}} outdated provisions.

{{HIGHLIGHTS_EN}}

The full list is in [results/faults.csv](results/faults.csv) (columns: [results/SCHEMA.md](results/SCHEMA.md)), by
family in [results/by-family/](results/by-family/), with counts and the log of changes in [REPORT.md](REPORT.md); every
logical fault is described in full in [LOGIC.md](LOGIC.md).

## Logical faults: the five kinds Lexifina looked for

Lexifina's [post on logical errors in US law](https://lexifina.com/blog/logical-errors-in-us-law) names five kinds:
conflicting definitions, conflicting figures, conflicting rules, circular definitions and vacuous conditions. They were
looked for here with the same criteria ("two rules that cannot both be followed, nothing deciding which wins"; "one term
given two meanings in overlapping scopes, with no rule of priority"; a rule and its exception, or a special rule beside a
general one, is not a conflict) and the same evidence standard (a fault found only by reading is never marked proved):

| kind | in the Constitution |
|---|---|
| conflicting definitions | {{k_conflictingDefinition}} |
| conflicting figures | {{k_conflictingFigures}} |
| conflicting rules (contradictions) | {{k_contradiction}} |
| circular definitions | {{k_circular}} |
| vacuous conditions | {{k_vacuousCondition}} |
| gaps (a case no branch reaches) | {{k_gap}} |

{{k_logicProved}} of them are proved by the Lean kernel over models whose every phrase and figure it reads in the
official words. [LOGIC.md](LOGIC.md) describes each, lists every candidate the readings considered and rejected, and
gives the numbers of the sweep.

## The Civil Code and the criminal laws, checked against the Constitution

[CROSSCHECK.md](CROSSCHECK.md) reads every article in force of the Civil Code and of the criminal laws of
[lean-brazilian-criminal-code](https://github.com/renoirvieir4/lean-brazilian-criminal-code) against this Constitution,
with Lexifina's kinds and evidence standards: {{x_articles}} articles in {{x_batches}} batches, two readers and a third
for every finding they did not share, and the Supreme Court's decisions researched with sources. It lists
**{{x_total}}** faults, {{x_cc}} in the Civil Code and {{x_penal}} in the criminal laws:

| kind | faults |
|---|---|
| Conflicting rules | {{x_contradiction}} |
| Conflicting figures | {{x_conflictingFigures}} |
| Conflicting definitions | {{x_conflictingDefinition}} |
| Circular definitions | {{x_circular}} |
| Vacuous conditions | {{x_vacuousCondition}} |
| Gaps | {{x_gap}} |
| Stale names | {{x_staleName}} |
| Held unconstitutional or not received, still printed in force | {{x_heldUnconstitutional}} |

The Lean library `BrCross` imports the three projects and proves that every fault's words are printed in force where
the report says, that every citation of the Constitution in the codes lands on a unit in force, and that the figures the
codes share with the Constitution are the same numbers. The rows are in `results/cross/`, the readings in `review/cross/`.

## Figures, read by the kernel

`BrConst/Quantities.lean` names each figure by its unit and its exact words; the kernel checks the words are printed
there, reads their value itself (percentages with decimals, fractions, "avos", ages, years, quorums) and proves:

- **Revenue sharing** (art. 159, I): the six shares of the income tax and the IPI, four printed in words alone, add up
  to the 50% of the caput (`cf159_shares_sum`).
- **FUNDEB** (art. 212-A, V): 10 + 10,5 + 2,5 points make the Union's 23% (`cf212A_sum`); ADCT art. 60's six-year
  phase-in adds up every year, rises every year, and ends where art. 212-A stands (`adct60_years`, `adct60_meets_212A`).
- **Tax reform** (EC 132/2023): ADCT art. 128 phases the ICMS and ISS rates down 9/10, 8/10, 7/10, 6/10 over 2029–2032
  (`adct128_falling`); ADCT art. 131's retention of the IBS, 80% then 90% then 1/45 less a year, ends with its period in
  2077 (`adct131_reduction_ends_with_period`).
- **Ages**: the seven courts whose members are appointed "com mais de trinta e cinco e menos de setenta anos" all close
  their window at least five years before compulsory retirement at 75 (`windows_before_retirement`); the minimum ages to
  be elected fall from 35 to 18, the voting age (`eligibility_floor_is_voting_age`).
- **Quorums**: absolute majority < three fifths < two thirds (`quorums_ladder`).
- **Brackets**: the {{brackets}} population tables (arts. 29, IV and 29-A) are read row by row and every value at or
  beside a bound is placed; the kernel finds {{bracketFaults}} values that fall in two brackets or in none
  (`cf29_councillors_boundaries`, `cf29A_spending_boundaries`).

## Purpose

To check the Constitution the way software is checked. A citation either lands on a provision in force or it does not;
shares either add up to their total or they do not; a population either falls in exactly one bracket or it does not.
Lean's kernel decides the questions the words settle, and two independent readers, then a third, decide the ones only
reading can. The result is a list of faults a legislator, a court or a compiler can act on, each with its evidence and
its origin, and a corpus anyone can search and build on.

## The projects this follows

- **Lexifina, United States.** [Formally detecting logical errors in US law](https://lexifina.com/blog/logical-errors-in-us-law)
  and [lexifina/lean-us-law](https://github.com/lexifina/lean-us-law): the US Code and the CFR in Lean, faults found by
  proof, by program and by reading, reported by family, kind and basis. This project uses its taxonomy, its criteria for
  the logical kinds, its evidence standard and the form of its reports.
- **Canada.** [richardsondx/lean-canadian-law](https://github.com/richardsondx/lean-canadian-law): Canadian statutes in
  Lean, with exact fault lists proved by the kernel; the "exact list" theorems here follow it.
- **Brazil.** [lean-brazilian-civil-code](https://github.com/renoirvieir4/lean-brazilian-civil-code) and
  [lean-brazilian-criminal-code](https://github.com/renoirvieir4/lean-brazilian-criminal-code): the Civil and Criminal
  Codes by the same method; this project shares their kernel, parser and reading protocol.

## How to use it

Build (Lean 4.23, no Mathlib):

```sh
lake build BrConst
```

Search, from the shell ([tools/search.py](tools/search.py), over a SQLite FTS5 index that ignores accents):

```sh
python3 tools/search.py precatório
python3 tools/search.py aposentadoria --ins EC103
python3 tools/search.py --art CF:5
python3 tools/search.py heldUnconstitutional --field faults
```

or on the [search page](https://renoirvieir4.github.io/lean-brazilian-federal-constitution/) (`docs/`), or in Lean:

```lean
import BrConst
open BrConst BrConst.Index
#eval search "precatorio"                  -- every unit that says it, accents ignored
#eval show! "CF:14"                        -- the article: headings, units, notes
#eval figuresOf "ADCT:60"                  -- its figures in digits and words, checked by the kernel
#eval citedBy "CF:100"                     -- who cites art. 100
#eval faultsOf "CF:29-A"                   -- its faults, with origin
#eval pctValue "21,5% (vinte e um inteiros e cinco décimos por cento)"   -- some 21500
```

Every article has a page in [index/artigos/](index/artigos/) (`artigos/CF/5.md`, `artigos/ADCT/107-A.md`,
`artigos/EC103/20.md`); [index/emendas.md](index/emendas.md) lists every amendment and its own articles;
[index/financas-publicas.md](index/financas-publicas.md) gathers public finance, the economic order, social security and
the transitions.

## Repository layout

| path | what |
|---|---|
| `BrConst/Kernel/` | the hand-written kernel: units, places, references, numbering checks, figures and quantities (`Words.lean`, `Quantity.lean`), fault kinds and evidence, rules |
| `BrConst/Data/`, `BrConst/Corpus.lean` | the Constitution, the ADCT and each amendment as Lean values, and the corpus (generated) |
| `BrConst/RefsData/`, `BrConst/Refs.lean` | every citation, in proved chunks (generated) |
| `BrConst/Checks.lean`, `Figures.lean`, `Faults.lean` | numbering checks, figures, faults, with their theorems (generated) |
| `BrConst/Quantities.lean` | shares, schedules, ages, quorums and bracket tables read by the kernel (generated) |
| `BrConst/Rules/` | the rules layer, one module per batch (generated from `review/rules/out/`) |
| `BrConst/Logic.lean` | models proving logical faults (art. 14, § 8º) |
| `BrConst/Index.lean` | search and lookup in Lean |
| `tools/` | the parser, the citation reader, the generators, the checks, the reports, the build script |
| `data/` | the source pages, the parsed corpus, the citations and their corrections, the curated faults |
| `data/source2/` | the independent sources each fault was checked against: the Constitution and ADCT of 1988 as published, the amendments |
| `review/rules/` | the reading: spec, focus protocol, inputs, encodings, second-reading logs, the third reading |
| `review/logic/` | the sweep for the five logical kinds: spec, candidates, the first, second and third readings |
| `results/` | the faults in Lexifina's columns, by family, the logic family, counts, quantities, audits |
| `index/`, `docs/` | the text index (a page per article, the amendments, public finance, the figures, the faults) and the search page |
| `REPORT.md`, `LOGIC.md` | counts and changes; every logical fault described in full |

## What was formalized

| instrument | articles | units |
|---|---|---|
| Constituição da República Federativa do Brasil de 1988 | {{cfArticles}} | {{cfUnits}} |
| Ato das Disposições Constitucionais Transitórias | {{adctArticles}} | {{adctUnits}} |
| the own articles of the {{amendments}} amendments (transitions, effective dates, revocations) | {{ecOwn}} | {{ecUnits}} |

{{articles}} articles and {{units}} units in all, as compiled by the Presidency of the Republic (Planalto) on 9 December
2026, up to EC 142 of 3 December 2026; the SHA-256 of every page read is recorded in `data/corpus.json`. An amendment's
articles that only write text into the Constitution ({{ecAmending}} of them) are kept as their lead-ins, so citations of
them resolve; their text is read where it now stands.

## How the checking works

1. **Structure.** The parser (`tools/parse.py`) reads the Presidency's page of the Constitution with every wording
   (superseded wordings struck, and dropped), the ADCT on the same page, and every amendment's page; the amendment notes,
   struck text, lettered units ("V-A", "§ 2º-A") and units printed without their dash or sign. Numbering is checked
   against LC 95/1998 and the text's own conventions: designations in sequence, ordinals, signs, and list items that
   end with a full stop although another item follows (`check_listStop`), all proved.
2. **References.** {{refsChecked}} citations inside the corpus ({{refsTargets}} cited units, {{refsAcross}} across the
   Constitution, the ADCT and the amendments) are read and resolved; the kernel proves the exact list of those that fail
   ({{refsFailing}}). The second readers checked the machine's readings; {{refsCorrected}} were corrected from their logs.
3. **Figures and quantities.** Every figure printed in digits and words ({{figures}}) agrees, proved, but one whose
   parenthesis takes in the unit; shares, schedules, ages, quorums and bracket tables are read and checked by the kernel.
4. **Rules.** {{rules}} typed rules, one reader (Claude Haiku 5.5) and a second (Claude Opus 5.5); the kernel proves every
   rule sits on a unit in force, quotes its words exactly, cites units that exist, and that every unit in force is
   covered.
5. **Faults.** From the kernel's checks, from programs (self-references, spacing, court holdings), from the two readings
   and from the sweep for the five logical kinds, each with its evidence.

## Results

{{faults}} faults: {{faultsLaw}} the Constitution's, {{faultsComp}} the compilation's; by evidence, {{proved}} proved,
{{mechanical}} mechanical, {{reading}} by reading. By family (all): reference {{all_reference}}, numbering
{{all_numbering}}, wording {{all_wording}}, logic {{all_logic}}, outdated {{all_outdated}}. The table, with every count
by kind and basis, is in [REPORT.md](REPORT.md).

## Law or implementation?

Every fault was traced to where its words come from:

1. **The parser read the page right**: every unit's words occur in the page they were read from,
   {{pageFound}} of {{pageUnits}} (`tools/audit_units.py`, `results/unit-audit.json`).
2. **The compilation is the Constitution**: every unit without an amendment note was looked for in the Constitution or
   the ADCT of 1988 as published in the DOU: {{douFound}} of {{douUnits}} match word for word; the rest differ by
   spelling, by an amendment that rewrote a sibling unit, or by a word the compilation changed without a note.
3. **Each fault's words were looked up** in the text that wrote them: the 1988 DOU for the original text, the amendment
   as published (the Chamber of Deputies' transcription of the DOU, or the amendment's page) for amended text. Found
   there, the fault is the Constitution's; found only in the compilation, the compilation's. Result:
   **{{faultsLaw}} the Constitution's, {{faultsComp}} the compilation's, none the implementation's** (a fault traced to
   this project's reading stops the build).

## Models

{{reviewUnits}} units in force: {{reviewOk}} encoded right, {{reviewFixed}} corrected; of the faults the first reader
flagged, {{reviewConfirmed}} confirmed and {{reviewRejected}} rejected; the second added {{reviewAdded}}, of which the
third confirmed {{thirdConfirmed}} and rejected {{thirdRejected}}, and {{addedProved}} repeat a fault a
program proves at the same unit (reported with that evidence). Machine-read citations the second readers found
wrong: {{wrongCitations}}.

## Search and index

- [index/](index/): a page per article ({{articles}}), the tables of contents, the amendments, public finance, the
  figures and the faults; `index/search.jsonl` and `index/constituicao.sqlite` (FTS5, accents ignored).
- [Search page](https://renoirvieir4.github.io/lean-brazilian-federal-constitution/) (`docs/`).
- In Lean: `BrConst.Index` (`search`, `searchIn`, `show!`, `citedBy`, `cites`, `rulesOf`, `faultsOf`, `figuresOf`).

## Build

```sh
sh tools/build-all.sh   # parse, resolve, generate, build, check for sorry, print axioms, write the reports
```

Every headline theorem depends on no axiom beyond Lean's standard ones (propext, Quot.sound, Classical.choice); most
are `decide +kernel` proofs that depend on none. No `sorry`, `admit` or `native_decide`.

## Sources

- The Constitution, as compiled by the Presidency: <https://www.planalto.gov.br/ccivil_03/constituicao/constituicao.htm>
  and the text in force <https://www.planalto.gov.br/ccivil_03/constituicao/ConstituicaoCompilado.htm>.
- Every amendment: <https://www.planalto.gov.br/ccivil_03/constituicao/Emendas/Emc/> (and `ECR/`).
- The Constitution and the ADCT as published in 1988, and amendments as published, in the Chamber of Deputies'
  Legislação Informatizada (`data/source2/`).
- Court holdings: the Supreme Federal Court's decisions as the Senate's and the Chamber's records publish them, cited in
  each fault.

## Limits

- The corpus is the text: the Constitution, the ADCT and the amendments' own articles. Complementary laws, the
  regimentos and case law are outside it, except the holdings of unconstitutionality cited as faults.
- A provision the Supreme Court struck down is a fault only where the Court's record, as published, names it; the
  Court's own pages refuse automated reading, so one holding (ADCT art. 107-A) rests on the OAB's report of the acórdão.
- Transitional rules of the ADCT and of the amendments whose period has ended are spent by design and not counted as
  faults; the expired-deadline check applies to the permanent text only.
- The typed rules are readings, checked by a second reader; they are not proofs of meaning.

## Em português

Ver [README.pt-BR.md](README.pt-BR.md).
