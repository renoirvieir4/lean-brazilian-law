# Lean Brazilian Criminal Code

[![Lean CI](https://github.com/renoirvieir4/lean-brazilian-criminal-code/actions/workflows/lean.yml/badge.svg?branch=main&event=push)](https://github.com/renoirvieir4/lean-brazilian-criminal-code/actions/workflows/lean.yml)

**O Código Penal brasileiro e as leis de crimes de colarinho branco em Lean.** The Brazilian Criminal Code (Decreto-Lei
nº 2.848, de 7 de dezembro de 1940) and the laws on white-collar, financial and money-laundering crime, written in
Lean 4, so a proof checker can check what the law says about itself and find where it fails.

Every article and every unit below it (caput, incisos, alíneas, parágrafos, and every penalty line, "Pena - reclusão,
de 2 (dois) a 8 (oito) anos, e multa") is a Lean value: its words, its marginal heading, the amendment notes the
official compilation prints beside it, and whether it is in force, revoked or vetoed. Every cross-reference is read
and resolved, inside each law and across laws, and the kernel proves exactly which ones point at nothing or at law no
longer in force. **Every penalty is read by the Lean kernel itself from the law's words**, and what follows from it
(prescription, the Juizado, suspension of the process, non-prosecution agreement, preventive detention) is computed and
proved. Every unit in force is encoded as typed rules (crimes, penalty changes, extinctions of punishability, duties,
definitions, ...) by one reader and checked by a second. Faults are listed with their evidence, in the form of
Lexifina's reports, and with where they come from: the law, or the compilation the Presidency publishes.

This is the second project of its kind for Brazilian law, after
[lean-brazilian-civil-code](https://github.com/renoirvieir4/lean-brazilian-civil-code).

*Leia em português: [README.pt-BR.md](README.pt-BR.md).*

**The [Federal Constitution](https://github.com/renoirvieir4/lean-brazilian-federal-constitution) governs this model.**
The project imports a pinned revision. Each build checks [compatibility proofs](BrPenal/Compatibility.lean)
for criminal legality, retroactivity, age and the limits on prescription.
Use [`compatibility` and `review`](CASES.md) to compare citations and inspect the 12 recorded findings.
The constitutional rule prevails in a direct conflict on the same issue. The proofs cover the modeled rules.

## Executable rules and reasoning in Lean

Check a proposed non-prosecution agreement, substitution of a custodial sentence, the balance on
conversion or a prescription period. The example applies the 30-day floor after credit for time served.

```sh
lake exe cases '{"balance":{"imposedDays":360,"servedDays":340}}'
lake exe cases
lake test
```

The first command evaluates one case. The second prints sample inputs and outputs for every query.
The third checks the [regression examples](BrPenal/Cases/Tests.lean). Results distinguish missing evidence,
judgments reserved for a reader and a rule blocked by a fact or exception.

The [case guide](CASES.md) maps the code to the [Lean Law Map](https://lszoszk.github.io/lean-law-map/).
Alongside the structural checks (A) it covers executable rules with all-input proofs (B), defeasible
reasoning (C) and proofs about the logic of duty, permission and prohibition (D).

## Inconsistencies found in the law

**{{faultsLaw}} inconsistencies in the law itself**, each checked against the text as enacted (the Code as published in
the Diário Oficial da União in 1940, Leis 8.137/1990 and 1.521/1951 as published, or the amending law that wrote the
words), and **{{faultsComp}} more in the official compilation only**. None is an artifact of this project (see
[Law or implementation?](#law-or-implementation)). By family, in the law: {{law_reference}} citations that lead nowhere
they should, {{law_numbering}} numbering faults, {{law_wording}} wording slips, {{law_logic}} logical faults and
{{law_outdated}} outdated provisions. The ones that change what the law does:

- **The procurement crimes are in the Code twice, with different penalties.** Lei 14.133/2021 added a chapter of
  procurement crimes (arts. 337-E to 337-P) and left the 1940 articles on the same acts in force. Removing a bidder by
  violence, threat, fraud or the offer of an advantage is *detenção* of six months to two years, or a fine, under art.
  335, and *reclusão* of three to five years and a fine under art. 337-K; a bidder who abstains for the advantage
  offered, the same (art. 335, parágrafo único, against art. 337-K, parágrafo único); obstructing or defrauding the
  bidding, six months to two years or a fine (art. 335) against six months to three years and a fine (art. 337-I);
  breaching the secrecy of a bid, three months to a year (art. 326) against two to three years (art. 337-J). Nothing in
  either text says which applies.
- **Tax evasion and the consumer crimes, twice.** The same false or omitted tax declaration is a crime of Lei 4.729/1965,
  art. 1º, I (six months to two years, and a fine of two to five times the tax, or a fine alone for a first offender) and
  of Lei 8.137/1990, art. 2º, I (six months to two years and a fine in dias-multa). Three crimes against consumers are
  printed in nearly the same words in Lei 1.521/1951, art. 2º, II, III and V and Lei 8.137/1990, art. 7º, I to III,
  with different penalties.
- **A fine floor above the fine ceiling** (art. 337-P, proved in Lean): the procurement crimes' fine must follow the
  Code's dias-multa method and be at least 2% of the contract; the method caps any fine at 5,400 minimum wages, so for a
  contract above 270,000 minimum wages no fine meets both rules.
- **A restriction that restricts nothing** (art. 213, § 1º, proved in Lean): rape carries 8 to 12 years instead of 6 to
  10 "se a vítima é menor de 18 (dezoito) ou maior de 14 (catorze) anos". Joined by "ou", the bounds hold for every
  age; the Code writes the same band with "e" in arts. 218-B, 227 and 230.
- **Two limits for one substitution** (proved in Lean): restrictive penalties replace a custodial penalty below one
  year under art. 54 and up to four years under art. 44, I; a fine replaces one up to six months under art. 60, § 2º
  and up to a year under art. 44, § 2º. Lei 9.714/1998 rewrote art. 44 and left arts. 54 and 60 as they were.
- **A graver harm, a lighter range** (art. 129, § 13): bodily harm against a woman for reasons of her sex is 2 to 5
  years, and the words reach the grave forms too (§ 8º-A had to except one of them from the same "a lesão"); for a harm
  causing permanent incapacity (§ 2º, 2 to 8) or death (§ 3º, 4 to 12) the later paragraph carries the lower range, and
  nothing settles it, as § 10 does for the domestic-violence paragraph with the same framing.
- **Two increases for one circumstance** (art. 226, proved in Lean): a crime against sexual dignity committed by two or
  more people is increased by a quarter (I) and by a third to two thirds (IV, a); the fractions do not overlap.
- **Citations of provisions that no longer exist** (proved): art. 58, parágrafo único, cites the parágrafo único of art.
  44, which Lei 9.714/1998 replaced; art. 147-A cites art. 121, § 2º-A, revoked in 2024; Lei 8.137, art. 9º, II cites
  its arts. 5º and 6º, revoked in 2011; Lei 1.521, art. 6º cites "art. 69, IV" of the Code, which since 1984 has no
  incisos.
- **Fines in currencies that no longer exist.** Lei 8.137/1990 fixes the dia-multa and its fines in BTN, an index
  abolished five weeks after it was enacted; Lei 8.176 of 8 February 1991 fixes its dia-multa in BTN, abolished a week
  before; Lei 1.521/1951 sets crime thresholds in cruzeiros ("desde que a importância exceda de quinze cruzeiros").
- **A provision held unconstitutional, still printed in force**: Lei 9.613, art. 17-D (automatic removal of an indicted
  public servant), struck down by the Supreme Federal Court in ADI 4.911 (2020).

The full list is in [results/faults.csv](results/faults.csv), in the columns of Lexifina's reports
([results/SCHEMA.md](results/SCHEMA.md)); the logical faults are described one by one in [LOGIC.md](LOGIC.md); counts and
changes in [REPORT.md](REPORT.md).

## White-collar, financial and money-laundering crime

The corpus holds, beside the Code, every law Brazil prosecutes white-collar crime under: Lei 7.492/1986 (the financial
system), Lei 9.613/1998 (money laundering), Lei 8.137/1990 (tax and economic order, consumer relations), Lei 6.385/1976
arts. 27-C to 27-F (market manipulation, insider trading, unauthorized activity), Lei 12.850/2013 (criminal
organizations), Lei 8.176/1991 (economic order, fuels), Lei 1.521/1951 (popular economy, usury), Lei 4.729/1965 (tax
evasion), and Lei 12.846/2013 (the Anticorruption Law: liability of legal entities). They were read in batches of their
own, whose readers also compared every crime with the related crimes in the other laws (`review/rules/WHITECOLLAR.md`),
and every same-conduct conflict was put to Lexifina's test: two provisions that apply to one act, nothing deciding which.

**Every white-collar penalty, with what follows from it, proved.** [index/colarinho-branco.md](index/colarinho-branco.md)
lists the {{whiteCollar}} penalties of these laws and of the Code's crimes against the public administration and public
faith: range, fine, prescription period (art. 109), lower offensive potential (Lei 9.099, art. 61), suspension of the
process (art. 89), minimum below four years for a non-prosecution agreement (CPP art. 28-A) and maximum above four
years for preventive detention (CPP art. 313, I). The theorem `BrPenal.whiteCollar_table` proves the whole table: the
kernel reads each penalty from the words and applies each statute's threshold, whose own words it also checks.

**{{wcFaults}} faults in the special laws** ({{wcFaultsLaw}} the law's own), among them the same-conduct conflicts and the
outdated currencies above, the gap in Lei 9.613, art. 4º-A, § 5º (seized assets: the deposit after a conviction and after
an acquittal that extinguishes punishability is provided for, after an ordinary acquittal it is not), its § 12 citing
"entidades a que se refere o caput" where the caput names none, and the crime "quadrilha" still named in Leis 7.492 and
8.137 although Lei 12.850/2013 renamed it "associação criminosa". Cross-law candidates that failed the test are in the second
readers' logs (`review/rules/review/`) and in [LOGIC.md](LOGIC.md), each with the reason: a financial-system crime that
needs a financial institution or its officers, a tax crime that needs the tax result, a special law that says it adds to
the Code.

## Logical faults: the five kinds Lexifina looked for

Conflicting definitions, conflicting figures, conflicting rules, circular definitions and vacuous conditions, looked for
across the whole corpus with Lexifina's criteria and evidence, and described one by one in **[LOGIC.md](LOGIC.md)**:

| kind | found | proved in Lean |
|---|---|---|
| conflicting definitions | {{k_conflictingDefinition}} | |
| conflicting figures | {{k_conflictingFigures}} | arts. 54/44, 60/44, 226 |
| conflicting rules (contradictions) | {{k_contradiction}} | art. 337-P |
| circular definitions | {{k_circular}} | |
| vacuous conditions | {{k_vacuousCondition}} | art. 213, § 1º |
| gaps (a case no branch reaches) | {{k_gap}} | |

They were found two ways: by reading every unit (two readers, a third for what the second added), and by a sweep
([tools/logic_sweep.py](tools/logic_sweep.py)) that gathered every definition, every pair of rules or crimes on one
subject with different figures or opposite force, and every bounded condition, for a first and a second reader to judge.
As Lexifina found, *a pattern is not an error*: most candidates were a rule and its exception or a special crime beside a
general one, and [LOGIC.md](LOGIC.md) lists them with the reason each was rejected.

## Penalties, read by the kernel

The kernel reads every penalty in the corpus ({{penalties}}: {{custodial}} custodial, the rest a fine alone or a penalty
by reference) from the words of its unit (`Sanction.read`, in [BrPenal/Kernel/Penalty.lean](BrPenal/Kernel/Penalty.lean)):
the kind of custody, the least and the most, the fine. The tables in `BrPenal/Penalties/` are proved entry by entry, so
nothing in them rests on the program that wrote them. On top:

- **Art. 109's six prescription bands cover every maximum and never overlap** (`art109_partition`, for every maximum,
  by `omega`), and `prescricao` gives each band's period. Of the custodial penalties, {{presc20}} prescribe in 20 years,
  {{presc16}} in 16, {{presc12}} in 12, {{presc8}} in 8, {{presc4}} in 4 and {{presc3}} in 3.
- **Thresholds**: {{menorPotencial}} are of lower offensive potential (maximum not above two years), {{suspensao}} allow
  the process to be suspended (minimum not above one year), {{anpp}} have a minimum below four years (the non-prosecution
  agreement's threshold) and {{preventiva}} a maximum above four years (preventive detention's). The kernel checks each
  threshold against the words of art. 109, Lei 9.099 arts. 61 and 89 and CPP arts. 28-A and 313.
- **Ranges run forwards**, and **no qualified form is milder than its base** ({{qualifiedChecked}} checked) **nor any
  negligent form harsher** ({{negligentChecked}} checked), proved.

## Purpose

To check the law the way software is checked. A citation either lands on a provision in force or it does not; a penalty
either fits a prescription band or it does not; two provisions either give one act two penalties or they do not. Lean's
kernel decides the questions the words settle, and two independent readers, then a third, decide the ones only reading
can. The result is a list of faults a legislator, a court or a compiler can act on, each with its evidence and its
origin, and a corpus anyone can search and build on.

## The projects this follows

- **Lexifina, United States.** [Formally detecting logical errors in US law](https://lexifina.com/blog/logical-errors-in-us-law)
  and [lexifina/lean-us-law](https://github.com/lexifina/lean-us-law): the US Code and the CFR in Lean, faults found by
  proof, by program and by reading, reported by family, kind and basis. This project uses its taxonomy, its criteria for
  the logical kinds, its evidence standard (a reading-only fault is never marked proved) and the form of its reports.
- **Canada.** [richardsondx/lean-canadian-law](https://github.com/richardsondx/lean-canadian-law): Canadian statutes in
  Lean, with exact fault lists proved by the kernel; the "exact list" theorems here follow it.
- **Brazil, civil law.** [lean-brazilian-civil-code](https://github.com/renoirvieir4/lean-brazilian-civil-code): the Civil
  Code by the same method; this project shares its kernel, its parser and its reading protocol.

## How to use it

Build (Lean 4.23, no Mathlib):

```sh
lake build BrPenal
```

Search, from the shell ([tools/search.py](tools/search.py), over a SQLite FTS5 index that ignores accents):

```sh
python3 tools/search.py lavagem
python3 tools/search.py "instituição financeira" --ins L7492
python3 tools/search.py --art L9613:1
python3 tools/search.py staleName --field faults
```

or on the search page (`docs/`, served by GitHub Pages), or in Lean:

```lean
import BrPenal
open BrPenal BrPenal.Index
#eval search "instituicao financeira"      -- every unit that says it, accents ignored
#eval show! "L9613:1"                      -- the article: headings, units, notes
#eval penaltyOf "L7492:4"                  -- its penalties: range, fine, prescription, thresholds
#eval citedBy "CP:44"                      -- who cites art. 44 of the Code
#eval faultsOf "L8137:9"                   -- its faults, with origin
#eval (Sanction.read "reclusão, de 3 (três) a 10 (dez) anos, e multa.")
#eval prescricao (10 * year)              -- 16
```

Every article has a page in [index/artigos/](index/artigos/) (`artigos/CP/121.md`, `artigos/L9613/1.md`).

## Repository layout

| path | what |
|---|---|
| `BrPenal/Kernel/` | the hand-written kernel: units, places, references, numbering checks, penalties (`Penalty.lean`), fault kinds and evidence, rules |
| `BrPenal/Data/`, `BrPenal/Corpus.lean` | every instrument as Lean values, and the corpus (generated) |
| `BrPenal/Refs.lean`, `Checks.lean`, `Figures.lean`, `Faults.lean` | references, numbering checks, figures, faults, with their theorems (generated) |
| `BrPenal/Penalties/`, `BrPenal/Penalties.lean` | every penalty as read, the consequences, the white-collar table (generated) |
| `BrPenal/Rules/` | the rules layer, one module per batch (generated from `review/rules/out/`) |
| `BrPenal/Logic.lean` | models proving the arithmetic conflicts (arts. 213, 337-P, 44/54/60, 226, 109) |
| `BrPenal/Index.lean` | search and lookup in Lean |
| `tools/` | the parser, the reference finder, the generators, the checks, the reports, the build script |
| `data/` | the source pages, the parsed corpus, the references and their corrections, the curated faults |
| `data/source2/` | the independent sources each fault was checked against: the enacted texts, the amending laws |
| `review/rules/` | the reading: spec, white-collar protocol, inputs, encodings, second-reading logs, the third reading's input |
| `review/logic/` | the sweep for the five logical kinds: spec, candidates, the first, second and third readings |
| `results/` | the faults in Lexifina's columns, by family, the logic family, counts, penalties, audits |
| `index/`, `docs/` | the text index (a page per article, the white-collar table, the faults) and the search page |
| `REPORT.md`, `LOGIC.md` | counts and changes; every logical fault described in full |

## What was formalized

| instrument | articles | units |
|---|---|---|
| Código Penal (Decreto-Lei nº 2.848/1940) | 434 | 1,704 |
| Lei 7.492/1986, crimes against the financial system | 35 | 85 |
| Lei 9.613/1998, money laundering | 28 | 159 |
| Lei 8.137/1990, tax and economic order, consumer relations | 23 | 91 |
| Lei 6.385/1976, arts. 27-C to 27-F (capital market) | 4 | 10 |
| Lei 12.850/2013, criminal organizations | 36 | 172 |
| Lei 8.176/1991, economic order | 10 | 26 |
| Lei 1.521/1951, popular economy | 34 | 91 |
| Lei 4.729/1965, tax evasion | 12 | 31 |
| Lei 12.846/2013, Anticorruption Law | 31 | 116 |
| Lei 9.099/1995, arts. 61 and 89; CPP, arts. 28-A and 313 (thresholds) | 4 | 46 |

{{articles}} articles and {{units}} units in all, each as compiled by the Presidency of the Republic (Planalto), with
the SHA-256 of every page read recorded in `data/corpus.json`.

## How the checking works

1. **Structure.** The parser (`tools/parse.py`) reads each compiled page: articles, units, marginal headings, penalty
   lines, amendment notes, struck-out text (dropped), the wording of provisional measures that lapsed (dropped), text
   an article quotes as another law's new wording (kept with that article). The numbering is checked in Lean: no
   designation skipped or repeated, LC 95/1998's forms.
2. **References.** {{refsChecked}} citations inside the corpus ({{refsTargets}} cited units, {{refsAcross}} across laws)
   are read and resolved; the kernel proves the exact list of those that fail ({{refsFailing}}). The second readers
   checked the machine's readings; {{refsCorrected}} were corrected from their logs.
3. **Penalties.** Read by the kernel from the words, as above.
4. **Figures.** Every figure printed in digits and words ({{figures}}) agrees, proved; two whose parenthesis takes in
   more than the number are faults.
5. **Rules.** {{rules}} typed rules, one reader (Claude Haiku 5.5) and a second (Claude Opus 5.5); the kernel proves every
   rule sits on a unit in force, quotes its words exactly, cites provisions that exist, and that every unit in force is
   covered.
6. **Faults.** Each with its evidence (`proved`, `mechanical` or `reading`, as Lexifina's reports put it), checked in Lean
   (`faults_ok`), and with its origin.
7. **Logic.** The sweep and the models above.

## Results

{{faults}} faults: {{faultsLaw}} the law's, {{faultsComp}} the compilation's; by evidence, {{proved}} proved, {{mechanical}}
mechanical, {{reading}} by reading. By family (all): reference {{all_reference}}, numbering {{all_numbering}}, wording
{{all_wording}}, logic {{all_logic}}, outdated {{all_outdated}}. The table, with every count by kind and basis, is in
[REPORT.md](REPORT.md); every fault in [results/faults.csv](results/faults.csv) and, by instrument, in
[index/defeitos.md](index/defeitos.md).

## Law or implementation?

Every fault was checked against sources the parser never read (`tools/verify_faults.py`, result in
`results/fault-origin.json`, sources in `data/source2/`):

1. **The parser reads the page.** Every unit's words, as parsed, occur in the page they were read from:
   {{pageFound}} of {{pageUnits}} (`tools/audit_units.py`, `results/unit-audit.json`).
2. **The page and the law.** The unannotated units of the Code, Lei 8.137 and Lei 1.521 were compared with the DOU texts
   (the Code's General Part with Lei 7.209/1984, which rewrote it): {{douFound}} of {{douUnits}} match word for word
   (accents and punctuation aside); the rest are listed with the difference: fine amounts the compilation dropped as Lei
   7.209/1984, art. 2º ordered, figures spelt out, spelling reforms, and a few wordings that differ from the DOU text.
3. **Each fault's words** were looked up in the text that wrote them: the amending law named in the unit's notes, or the
   instrument as enacted. Found there, the fault is the law's; in the compilation only, the compilation's. Where the
   words were enacted but a later law cancelled them (the fine amounts of 1940 and 1951) and the compilation still prints
   them, the fault is the compilation's. Result: **{{faultsLaw}} the law's, {{faultsComp}} the compilation's, none the
   implementation's.** The compilation's include art. 43 listing "limitação de fim de semana" twice (Lei 9.714/1998 made
   inciso III "(VETADO)"), the homicide penalty printed twice, and slips the DOU text does not have.
4. **Implementation faults found and fixed**: the audit and the readers caught a citation reader that took "§ 3º-A" for
   "§ 3º" and missed a law named in lower case, an inline penalty form the reader skipped ("incorre na pena de detenção"),
   a parenthesis doubled around an editorial note read as the law's, and two units stored with combining accents; all
   are fixed and none is in the fault list.

## Models

Claude Haiku 5.5 (first reading) and Claude Opus 5.5 (second and third), both at extra-high effort. Second reading of the
{{reviewUnits}} units in force: {{reviewOk}} encoded right, {{reviewFixed}} corrected; of the faults the first reader
flagged, {{reviewConfirmed}} confirmed and {{reviewRejected}} rejected; the second added {{reviewAdded}}, of which the third
confirmed {{thirdConfirmed}} and rejected {{thirdRejected}}. Machine-read citations the second readers found wrong:
{{wrongCitations}}.

## Search and index

[index/](index/): a page per article (text, penalty and consequences, citations both ways, rules, faults with origin), a
table of contents per instrument, the white-collar table, every fault; `index/search.jsonl` and `index/penal.sqlite`
(FTS5, accents ignored); the search page in `docs/`; `BrPenal.Index` in Lean.

## Build

```sh
sh tools/build-all.sh     # parse, resolve, generate, build, check for sorry, print the axioms, write the reports
```

No proof uses `sorry`, `admit` or `native_decide` (`tools/no_sorry.py`); `tools/axioms.lean` prints the axioms of every
headline theorem: the kernel checks (`decide +kernel`) use none or only `propext`, the arithmetic proofs (`omega`) Lean's
standard `propext`, `Quot.sound` and `Classical.choice`. The readings
are not re-run by the build: their outputs are data (`review/`). Step by step: [REPRODUCE.md](REPRODUCE.md).

## Sources

The compiled texts of the Presidency of the Republic (www.planalto.gov.br/ccivil_03), read on 8 December 2026: the
Criminal Code, Leis 7.492, 9.613, 8.137, 6.385, 12.850, 8.176, 1.521, 4.729, 12.846, 9.099 and the Code of Criminal
Procedure. The enacted texts used to check origins: the Chamber of Deputies' transcriptions of the DOU (the Criminal Code
of 1940, Leis 8.137 and 1.521), and the amending laws on the Presidency's site (data/source2/).

## Limits

- **The corpus is the laws named above.** Other criminal laws (drugs, environment, the Lei de Contravenções Penais, the
  ECA's crimes) are not in it; a citation of them is recorded as external and not checked. A citation range ("arts. 4º a
  7º") is checked at its two ends.
- **Readings are readings.** A fault found by reading is listed when two readers agree; the kernel proves its words are
  there, not that the readers are right. The same holds for the typed rules.
- **Penalty tables.** A line with several ranges (one per case, "se o documento é público ... se o documento é particular")
  keeps them all, and the consequences use the highest maximum and the lowest minimum among them; a line has one fine
  mode; a penalty set by reference to another ("a cominada à falsificação") is not computed. The consequences use
  the statutory range only: the non-prosecution agreement and preventive detention have conditions the range does not
  show (no violence; an intentional crime). The separate case models ask for the applicable range for
  prescription and additional facts for a non-prosecution agreement.
- **Court holdings are curated, not surveyed.** One is recorded (ADI 4.911). Decisions that read a provision in
  conformity with the Constitution without striking it are not faults.
- **Compilation, not the DOU.** The corpus is the compiled text; the DOU texts were used to check origins.

## Em português

[README.pt-BR.md](README.pt-BR.md).
