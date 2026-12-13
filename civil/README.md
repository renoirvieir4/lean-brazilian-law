# Lean Brazilian Civil Code

> Run `lake` commands from the [project root](../README.md) and data scripts in this directory.

[![Lean CI](https://github.com/renoirvieir4/lean-brazilian-law/actions/workflows/lean.yml/badge.svg?branch=main&event=push)](https://github.com/renoirvieir4/lean-brazilian-law/actions/workflows/lean.yml)

**O Código Civil brasileiro em Lean.** The Brazilian Civil Code, Lei nº 10.406, de 10 de janeiro de 2002, written in
Lean 4, so a proof checker can check what the Code says about itself and find where it fails.

Every article and every unit below it (caput, incisos, alíneas, parágrafo único, parágrafos) is a Lean value: its
words, the amendment notes the official compilation prints beside it, and whether it is in force, revoked or
vetoed. Every cross-reference in the words is read and resolved, and the kernel proves exactly which ones point at
nothing or at law no longer in force. Every unit in force is encoded as typed rules (duties, prohibitions,
permissions, definitions, invalidities, ...), by one reader and checked by a second. Faults are listed with their
evidence, and with the law that introduced them where the compilation records it.

*Leia em português: [README.pt-BR.md](README.pt-BR.md).*

**The [Federal Constitution](../constitution/) governs this model.**
Both codes import the local Constitution. Each build checks [compatibility proofs](BrLaw/Compatibility.lean)
for urban and rural acquisition by possession and the protection of public property.
Use [`compatibility` and `review`](CASES.md) to compare citations and inspect the 12 recorded findings.
The constitutional rule prevails in a direct conflict on the same issue. The proofs cover the modeled rules.

## Executable rules and reasoning in Lean

Calculate the period for a claim, check a contractual penalty or notice period, or test a route to
acquisition by possession. In the rent example, two credited years leave one year in the model.

```sh
lake exe law civil '{"prescription":{"claim":"rent","creditedYears":2}}'
lake exe law civil
lake test
```

The first command evaluates one case. The second prints sample inputs and outputs for every query.
The third checks the [regression examples](BrLaw/Cases/Tests.lean). Results distinguish missing evidence,
judgments reserved for a reader and a rule blocked by a fact or exception.

The [case guide](CASES.md) maps the code to the [Lean Law Map](https://lszoszk.github.io/lean-law-map/).
Alongside the structural checks (A) it covers executable rules with all-input proofs (B), defeasible
reasoning (C) and proofs about the logic of duty, permission and prohibition (D).

## Inconsistencies found in the law

**44 inconsistencies in the Civil Code itself**, each checked against the text as enacted (the Code as published in
the Diário Oficial da União in 2002, or the amending law that wrote the words), none of them an artifact of this
project (see [Law or implementation?](#law-or-implementation-verifying-each-fault)):

- **8 citations that lead nowhere they should.** Four cite provisions no longer in force: art. 1.781 cites art. 1.772,
  revoked by the 2015 Code of Civil Procedure; arts. 1.559 and 1.560, III cite art. 1.557, IV, revoked by the
  Estatuto da Pessoa com Deficiência (Lei 13.146/2015); art. 1.358-L, § 2º cites a paragraph vetoed in the same law
  that enacted both (Lei 13.777/2018). Four cite a provision in force that cannot be the one meant: art. 1.829, I
  (art. 1.640, p.u., for the mandatory separation regime of art. 1.641), arts. 1.182, 1.349 and 1.943.
- **22 wording slips** whose meaning is still clear, among them "idade núbia" for "idade núbil" (art. 1.550, § 2º,
  written by Lei 13.146/2015), "comissão" for "comistão" (arts. 1.273, 1.274), "abatido" for "abstido" (art. 862),
  "Em ambos os casos" where there is one case (art. 496, p.u.), "demostrando" (art. 1.792), and "Art. 1337." printed
  without its thousands point.
- **4 logic faults**: "coligada" defined two incompatible ways (arts. 1.097 and 1.099); art. 1.790 confining the
  surviving companion to goods acquired for value in its caput and giving "a totalidade da herança" in its inciso IV,
  so that, read as the caput says, the other goods go to no one (proved in Lean); a marriage below the minimum age,
  forbidden "em qualquer caso" since 2019 (art. 1.520), left with no sanction when it resulted in pregnancy (art.
  1.551, proved in Lean); and a notice period no branch of art. 599 reaches.
- **10 outdated provisions**: art. 1.790 printed in force though the Supreme Federal Court held it unconstitutional;
  arts. 1.571, III and 1.580 still making divorce wait on separação judicial, which Constitutional Amendment 66/2010
  removed; three provisions still naming the concordata that Lei 11.101/2005 abolished; three transitional deadlines
  (arts. 2.029, 2.031, 2.042) long spent.

One more slip, "Art 1.636." without the point of "Art.", is in the Planalto compilation only, not in the law, and is
listed separately. The full list, with the words, the evidence and the law that introduced each one, is below and in
[results/faults.csv](results/faults.csv), in the columns of Lexifina's reports ([results/SCHEMA.md](results/SCHEMA.md));
counts and changes are in [REPORT.md](REPORT.md).

## Logical faults: the five kinds Lexifina looked for

Conflicting definitions, conflicting figures, conflicting rules, circular definitions and vacuous conditions, looked
for across the whole Code with Lexifina's criteria and evidence standards, and described one by one in
**[LOGIC.md](LOGIC.md)**:

| kind | found | evidence |
|---|---|---|
| conflicting definitions | **1**: "coligada" is the whole class of linked companies in art. 1.097 and a synonym of "filiada" (10% or more, no control) in art. 1.099, in the same chapter, with no rule of priority | two readings agree |
| conflicting figures | none | |
| conflicting rules | **1**: art. 1.790, caput (the companion takes only goods acquired for value) against its inciso IV ("a totalidade da herança"); with art. 1.844, the caput's reading leaves the other goods to no one | proved over a model (`BrLaw.Logic.Succession`) |
| circular definitions | none | |
| vacuous conditions | none | |

Two gaps go with them (a case the rule plainly means to cover that none of its branches reaches): art. 599's notice
periods, and the marriage below the minimum age that art. 1.551 leaves without its sanction (proved over a model).

How they were found: a program ([tools/logic_sweep.py](tools/logic_sweep.py)) gathered every place one of the five
could be, from the typed rules: the 278 definitions grouped by the term they define (113 whose term recurs in their
own words), 58 pairs of rules setting different figures for close subjects, 109 pairs with opposite force, and 551
conditions setting a bound, an age, a period or a status. A first reader (Claude Haiku 5.5) went through every
candidate, a second (Claude Opus 5.5) judged each finding and read the candidates afresh, and a third reading settled
the one finding the two did not share. As Lexifina found, *a pattern is not an error*: the first reading's eight
candidate conflicts of figures were each a special rule beside a general one (the limitada's quorum against the
sociedade simples', a specific prescription period against the general one, and so on), and were rejected with their
reasons, which [LOGIC.md](LOGIC.md) lists.

## The reform bill, PL nº 4/2025, linted

The bill that would rewrite the Code (PL nº 4/2025, as filed in the Senate on 31 January 2025: 900 articles
rewritten, 303 added, 202 provisions revoked) was linted the way Lexifina linted a bill before Congress: its
instructions are applied to the Code **in Lean**, and the kernel proves what the result breaks. Two readings then read
every article it writes. **224 findings**, every one checked against the bill's own PDF and against the avulso the
Senate published a week later ([results/bill-lint.csv](results/bill-lint.csv); details in
[Lint of PL nº 4/2025](#lint-of-pl-nº-42025-the-reform-bill)):

- **Proved in Lean (87), and one counted:** 30 articles or units whose revoked or vetoed number the bill reuses, against LC 95/1998,
  art. 12, III, c (22 of them insurance articles that Lei 15.040/2024 revoked before the bill was filed); 11 citations
  that would point at nothing or at law not in force once the bill is applied (art. 1.560, III cites art. 1.557,
  which the same bill revokes); 20 articles left with a "parágrafo único" beside numbered paragraphs; 6 skipped and
  2 repeated designations; 15 malformed designations ("Ar. 609-D."); a dotted line that keeps a unit that does not
  exist; the 86 articles of the new Livro VI printed with no number ("Art. ."); and no "(NR)" on any of the 900
  rewritten articles, which LC 95/1998, art. 12, III, d requires (counted in both PDFs).
- **Read, two readings agreeing (136):** 44 wrong words, 34 punctuation slips, 25 missing or extra words, 12 misaimed
  citations (the bill's Art. 20 sends Livro IV's new headings to "art. 1º desta Lei", which has none), 6
  contradictions, 4 gaps and 11 other logic faults.
- **The two published texts differ.** The avulso corrects 12 of the findings silently (it numbers Livro VI 2.027-A to
  2.027-CH, fixes "Ar. 609-D." and three skipped or repeated designations); the other 212 are in both.

## Search the Code

Every article, rule, fault and proposed change is indexed and searchable, in text and in Lean:
**[search page](https://renoirvieir4.github.io/lean-brazilian-civil-code/)** · `python3 tools/search.py usucapiao` · `#eval BrLaw.Index.search "usucapiao"` · one
page per article in [index/artigos/](index/artigos/) ([table of contents](index/codigo-civil.md)). See
[Search and index](#search-and-index).

## Purpose

Laws are amended for decades by different hands, and their text drifts: a citation is left pointing at a revoked
article, a word is mistyped and never corrected, a deadline expires but is still worded as live, an institution is
abolished but still named. Lawyers find these one at a time. This project makes the Civil Code checkable as a whole:
the text becomes data a proof checker reads, the checks that can be proved are proved, and the rest is read
carefully, twice, and recorded with its evidence. The aims are

- **a list of the Code's faults**, each with the words, the evidence and, where the record shows it, the law that
  introduced it: material for whoever drafts the next amendment, or the reform of the Code now in Congress;
- **a machine-readable Civil Code**: every unit, its words, its amendment history and its status, plus a typed rule
  for every provision in force, which other tools (search, comparison of versions, legal AI evaluation) can build on;
- **a method that can be repeated** on a new version of the Code, or on another Brazilian code, by running the same
  tools.

## The two projects this follows

- **Lexifina, United States.** [Formally detecting logical errors in US law](https://lexifina.com/blog/logical-errors-in-us-law)
  and [lexifina/lean-us-law](https://github.com/lexifina/lean-us-law) put the US Constitution, the US Code and the
  Code of Federal Regulations in Lean: about 300,000 sections, every cross-reference with a theorem that it names a
  provision that exists and is in force, every section's words as typed rules (duties, permissions, definitions,
  penalties), and a list of the logical errors found, each proved or confirmed by a second reading. It also linted a
  bill before Congress (H.R. 930) by applying its amendments in Lean. This project takes from it the kernel design
  (places with positions, references proved sound, faults with evidence, families of fault kinds) and the rule of
  two readings for anything not proved.
- **Canada.** [richardsondx/lean-canadian-law](https://github.com/richardsondx/lean-canadian-law) did the same for
  every consolidated Canadian federal Act and regulation, in English and in French, from the Justice Canada XML: the
  structure, kernel-proved reference checks per instrument with exact fault lists, executable checks for duplicates
  and English/French divergence, a measured finder for plain-text citations, and a pilot of the rules layer on two
  Acts. This project takes from it the exact-fault-list theorems, the position form of the checks, the measured
  precision of every program that reads text, and the habit of stating every limit.

This repo is independent work from the Brazilian official source. Unlike those two, it covers one code rather than a
whole body of federal law, and so it goes further on that code: the rules layer covers every unit in force (the
Canadian build piloted 63 rules), a drafting-rules layer checks the Code against the law on how laws are written (LC
95/1998), figures written in words are read by the kernel, a small semantic layer proves how some provisions fit
together, and the amendment notes give each fault its origin.

## How to use it

**Read the results.** No tools needed:

- [results/faults.csv](results/faults.csv): the 45 faults (also [faults.json](results/faults.json)), with words,
  evidence, origin and a note;
- [results/rules.jsonl](results/rules.jsonl): the 4,189 typed rules, one JSON object per line (`art`, `path`, `kind`,
  `who`, `what`, `cond`, `exc`, `when`, `amt`, `scope`, `refs`, `quote`);
- [data/cc.json](data/cc.json): the whole Code as structured data (articles, units, words, notes, status);
- [data/refs.json](data/refs.json): every citation, its words and the units it resolves to;
- [results/counts.json](results/counts.json): every number in this README.

For example, every rule of art. 1.829 with `jq`, or every prohibition in the family law book with Python:

```sh
jq -c 'select(.art == "1.829") | {path, kind, what}' results/rules.jsonl
python3 -c "import json; [print(r['art'], r['path'], r['what']) for r in map(json.loads, open('results/rules.jsonl'))
  if r['kind'] == 'prohibition' and 1511 <= int(r['art'].split('-')[0].replace('.', '')) <= 1783]"
```

**Use it in Lean.** Build once (`lake build BrLaw`), then import it:

```lean
import BrLaw
open BrLaw

#eval Logic.wordsAt "1.829" "I"                    -- the words of art. 1.829, I
#eval badRefs code refs                            -- the references that fail, as proved
#eval (faults.filter (·.kind == .staleName)).map (fun f => (f.site.label, f.words))
```

More in [examples/Use.lean](examples/Use.lean) (`lake env lean civil/examples/Use.lean`). To state and prove a new fact
about the Code, write a theorem over `code` and prove it with `decide +kernel`, as `BrLaw/Checks.lean` does; to model a
provision, follow `BrLaw/Logic/`, tying each definition to its words with `says`.

**Search.** The [search page](https://renoirvieir4.github.io/lean-brazilian-civil-code/) searches every unit in the browser (accents and case ignored), by the words
in force, the typed rules, the faults or the bill's proposed words. From the command line:

```sh
python3 tools/search.py usucapiao                         # the Code's words, accents ignored
python3 tools/search.py companheiro --in 'heading:"LIVRO V"'
python3 tools/search.py prohibition --field rules          # typed rules
python3 tools/search.py convivente --field bill            # what PL nº 4/2025 would write
python3 tools/search.py --art 1.829                        # everything about one article
sqlite3 index/codigo-civil.sqlite "SELECT id FROM units_fts WHERE units_fts MATCH 'usucapiao'"
```

In Lean, `BrLaw.Index` ([BrLaw/Index.lean](BrLaw/Index.lean)): `search`, `searchIn`, `show!`, `cites`, `citedBy`,
`rulesOf`, `rulesOfKind`, `faultsOf`, `billOf` (examples in [examples/Search.lean](examples/Search.lean)). Every
article's value carries its text as a docstring, so hovering over `art_1_829` or `#print`-ing it shows the law.

**Rerun it on a new version of the Code.** Fetch the compilation again and run `sh tools/build-all.sh`
([REPRODUCE.md](REPRODUCE.md)). Structure, references, numbering, figures and the reference faults are regenerated and
re-proved. Rules for articles whose words changed fail the quote check, which shows exactly which encodings to
re-read.

## Repository layout

| path | what |
|---|---|
| `BrLaw/Kernel/` | the hand-written kernel: types, places, references, numbering and drafting checks, fault kinds and evidence, rules |
| `BrLaw/Code/`, `BrLaw/Code.lean` | the Code as Lean values (generated) |
| `BrLaw/Refs.lean`, `BrLaw/Checks.lean`, `BrLaw/Figures.lean`, `BrLaw/Faults.lean` | references, numbering checks, figures and faults, with their theorems (generated) |
| `BrLaw/Rules/` | the rules layer, one module per batch of articles (generated from `review/rules/out/`) |
| `BrLaw/Logic/` | hand-written models of a few provisions |
| `tools/` | the parser, the reference finder, the generators, the checks, the build script |
| `data/` | the source page, the parsed Code, the references, the curated faults and the readers' confirmations |
| `data/source2/` | the independent sources each fault was checked against: the enacted text, the amending laws, the 1916 Code |
| `review/` | the readers' specs, inputs, encodings and logs: everything behind the rules layer and the reference census |
| `results/` | generated lists and counts, and the build log |
| `BrLaw/Bill/` | PL nº 4/2025: the instruction types and `amend` (Basic), the bill as data (Data), the Code as the bill would leave it (Amended), and the lint's theorems (Lint) |
| `BrLaw/Index.lean` | search and lookup functions over the Code, its rules, faults and the bill |
| `data/bill/` | the bill's two PDFs (as filed, and the avulso), their parse, the amended Code, the lint's data |
| `review/bill/` | the reading lint of the bill: spec, inputs, first-reading findings, second-reading verdicts |
| `index/` | the text index: one page per article, the table of contents, the bill's findings page, `search.jsonl`, `codigo-civil.sqlite` |
| `docs/` | the search page (GitHub Pages) and its data |
| `REPORT.md`, `LOGIC.md` | counts and changes; every logical fault described in full |
| `results/faults.csv`, `results/faults.jsonl`, `results/by-family/`, `results/logical.csv`, `results/summary.json`, `results/SCHEMA.md` | the faults in the columns of Lexifina's reports, by family, the logic family alone, the counts, the columns' meaning |
| `review/logic/` | the logic sweep: its spec, the candidates, the first, second and third readings |

## What was formalized

Counts are generated from the official page by the tools, not typed by hand. Full machine-readable counts:
[results/counts.json](results/counts.json).

- Articles: 2,092 (arts. 1 to 2.046, plus 46 lettered articles added by later laws, 48-A to 1.815-A)
  - in force 2,017; revoked 74; vetoed 1
- Units: 3,866 (2,092 caputs, 857 incisos, 12 alíneas, 380 parágrafos únicos, 525 numbered paragraphs)
  - in force 3,764; revoked 95; vetoed 7
  - 495 units carry the compilation's amendment notes (302 "Incluído", 99 "Redação dada", 95 "Revogado")
- Cross-references: 330 citations read in the words, 322 of them internal, resolving to 446 cited units; 8 cite
  another law
- Figures printed in digits and words: 23
- Typed rules: 4,189, covering every one of the 3,764 units in force (188 of them lead-ins or units with no rule of
  their own, each with a note saying why)
- Faults: 45, listed below, each with its evidence: 44 in the law itself, 1 in the compilation only

## How the checking works

Seven layers. Each states where its evidence comes from: **proved** means the Lean kernel checked it with `decide`;
**read** means a reading of the words, by one reader and checked by a second, never presented as a proof.

1. **Structure** (`tools/parse.py` → `BrLaw/Code/`). The parser reads the compilation's HTML into articles and
   units, with each unit's path (`"I"`, `"pu"`, `"p2/I"`), words, notes and status. The compilation prints only the
   current text; a revoked unit is printed as "(Revogado pela Lei nº ...)" and a vetoed one as "(VETADO)". Each
   article is one Lean value; `code` is the Code in order.
2. **References** (`tools/refs.py` → `BrLaw/Refs.lean`). The Code's citations are plain text: nothing in the page
   tags them, unlike the LIMS XML Canada had. A finder reads the forms the Code uses ("inciso II do § 1º do art.
   1.829", "arts. 1.829 a 1.844", "artigo antecedente", "seu § 1º", "§ 2º" alone), resolves each to a unit, and the
   generator writes each reference with its target's position. The kernel then proves: every citing place exists;
   every relative citation resolves as its words say (the article before, after, or itself: `Ref.formOk`); and
   **exactly** these references fail (`refs_bad`), out of all of them. The finder is a program, so its reading was
   measured: an independent second reader judged every one of its citations and every keyword it did not read (see
   Results).
3. **Numbering and drafting rules** (`BrLaw/Kernel/Numbering.lean` → `BrLaw/Checks.lean`, proved). Brazilian law
   states how laws are numbered: Lei Complementar nº 95/1998, art. 10 (articles and paragraphs ordinal to the ninth,
   cardinal from the tenth; a single paragraph is "parágrafo único"; incisos in Roman numerals, alíneas in letters)
   and art. 12, III, b (an added article takes the number before it and a capital letter, in order). The kernel
   checks every article and unit against these rules, and for skipped and repeated designations.
4. **Figures** (`BrLaw/Figures.lean`, proved). Where the Code prints a figure in digits and words ("16 (dezesseis)
   anos", "2% (dois por cento)", "2/3 (dois terços)", "R$ 200,00 (duzentos reais)"), the kernel reads the Portuguese
   words as a number (`ptValue`) and proves every pair agrees.
5. **Rules** (`review/rules/` → `BrLaw/Rules/`, read, then checked). Every unit in force is encoded as typed rules: the
   kind of norm, who bears it, what it says (in Portuguese, in our words), its conditions, exceptions, periods,
   amounts, the provisions it relies on, and a quote of its words. The first reading was made by Claude Haiku 5.5, the
   second reading by Claude Opus 5.5, both at extra-high effort, batch by batch, under a written spec
   (`review/rules/SPEC.md`) and review protocol (`review/rules/REVIEW.md`). The kernel then proves, for every batch:
   every rule sits on a unit in force; every quote occurs word for word in its unit; every cited provision exists;
   every unit in force is accounted for. The rule's content is a reading, not a proof.
6. **Models** (`BrLaw/Logic/`, proved over a reading). A few provisions are modelled as Lean definitions, each tied to
   the words it models by a theorem that those words occur at that place in the official text. The theorems about the
   model are ordinary proofs (see Results).
7. **Faults** (`BrLaw/Faults.lean`). Every fault, with its evidence: proved outright where the evidence is the
   official structure or words (a cited unit absent or revoked, a printing slip, a past date); for a court's holding,
   a constitutional amendment, or a reading confirmed by a second reading, the kernel checks the half the official
   text can show (the provision is still printed in force; the quoted words are there) and the rest is recorded.
   `faults_cover_refs` proves the reference faults are exactly the failing references.

## Results

### The numbering is clean

The kernel proves the Code's numbering against the drafting rules of LC 95/1998 and finds no fault (`BrLaw/Checks.lean`):
the articles run from 1 to 2.046 with every added article lettered after the one before it (48-A, 49-A, 1.358-A to
1.358-U, 1.368-A to 1.368-F, 1.510-A to 1.510-E, ...); no designation is skipped or repeated inside any article; no
article or paragraph breaks the ordinal-to-ninth, cardinal-from-tenth rule; no article has a lone "§ 1º" or a
"parágrafo único" beside numbered paragraphs. The two printing slips below are in how two designations are printed,
not in the numbering: one is in the enacted text (art. 1.337), the other only in the compilation (art. 1.636).

### Every figure agrees with its words

All 23 figures the Code prints in digits and words agree, read by the kernel (`figures_agree`): "16 (dezesseis)",
"1/5 (um quinto)", "180 (cento e oitenta)", "2/3 (dois terços)", "2% (dois por cento)", "R$ 500,00 (quinhentos
reais)", "70 (setenta)" and the rest ([results/figures.json](results/figures.json)).

### References

Of the 446 cited units, exactly 4 are not in force (`refs_bad`, proved). All four are real: three broke later, when a
law revoked the cited unit and left the citing words as they were, and one was born broken: Lei 13.777/2018 added both art. 1.358-J and art. 1.358-L, the
President vetoed § 5º of art. 1.358-J, and § 2º of art. 1.358-L, enacted by the same law, still cites it. No citation points at a unit that does not exist.

Measured precision of the finder: an independent second reader judged all 328 citations it read and all 99 keyword
occurrences it did not ([review/refs-census-verdicts.json](review/refs-census-verdicts.json)). Every target it
produced was the unit the words cite (0 wrong); 19 citations were only partly read (16 of them plural "artigos
antecedentes", which the finder reduced to one article) and 3 were missed. All 22 are corrected from that reading in
[data/refs-overrides.json](data/refs-overrides.json), and each corrected reference records it.

### The rules layer

4,189 typed rules ([results/rules.jsonl](results/rules.jsonl)): effect 993, duty 650, procedure 504, permission 475,
right 406, prohibition 282, definition 278, power 155, exemption 155, invalidity 143, presumption 84, other 64.

The second reading judged every unit in force, field by field ([review/rules/review/](review/rules/review/)): **3,406
of 3,764 units (90.5 percent) were right on every field at the first reading**; 358 were fixed. The fields most often
wrong: references (111 units, mostly provisions the words do not cite), conditions (104, mostly alternatives "ou"
read as if all were required, and concessive "ainda que" clauses read as conditions), the statement itself (93),
amounts (44), exceptions (37) and kind (31). By batch, the first reading was right on 86 to 94 percent of units.

### Faults

45 faults: 44 in the law itself, 1 in the compilation only. A fault found by reading is listed only when two independent readings agree on it: the first reader
flagged 22 candidates, of which the second confirmed 14 and rejected 8 (among them two claimed contradictions and
three claimed conflicting figures, each in fact a rule and its special exception, or two rules on different matters,
that can both be followed); the second reader added 20, of which a third
confirmed 19 and rejected 1. The full list, with every reason, is [results/faults.csv](results/faults.csv) and
[results/faults.json](results/faults.json); every candidate and its fate is in
[results/fault-candidates.json](results/fault-candidates.json).

**In the law** (44):

| family | kind | where | words | evidence | introduced by |
|---|---|---|---|---|---|
| reference | refToInactive | art. 1.358-L, § 2º | § 5º do art. 1.358-J | proved | vetoed at sanction; the citing words came in with the same law (Incluído pela Lei nº 13.777, de 2018) |
| reference | refToInactive | art. 1.559 | incisos III e IV do art. 1.557 | proved | Revogado (Lei nº 13.146, de 2015) (broke later: the citing words were left as they were) |
| reference | refToInactive | art. 1.560, III | incisos I a IV do art. 1.557 | proved | Revogado (Lei nº 13.146, de 2015) (broke later: the citing words were left as they were) |
| reference | refToInactive | art. 1.781 | art. 1.772 | proved | Revogado pela Lei n º 13.105, de 2015 (broke later: the citing words were left as they were) |
| reference | wrongReference | art. 1.182 | Sem prejuízo do disposto no art. 1.174 | quote proved, two readings agree | Lei nº 10.406, de 2002 (original text) |
| reference | wrongReference | art. 1.349 | especialmente convocada para o fim estabelecido no § 2 o do artigo ... | quote proved, two readings agree | Lei nº 10.406, de 2002 (original text) |
| reference | wrongReference | art. 1.829, I | (art. 1.640, parágrafo único) | words proved, intent read | Lei nº 10.406, de 2002 (original text) |
| reference | wrongReference | art. 1.943 | nas condições do artigo antecedente | quote proved, two readings agree | Lei nº 10.406, de 2002 (original text) |
| wording | extraWord | art. 496, p.u. | Em ambos os casos | quote proved, two readings agree | Lei nº 10.406, de 2002 (original text) |
| wording | extraWord | art. 1.078 | nos quatro meses seguintes à ao término do exercício social | quote proved, two readings agree | Lei nº 10.406, de 2002 (original text) |
| wording | punctuation | art. 1.337 | Art. 1337. | proved | Lei nº 10.406, de 2002 (original text) |
| wording | wrongWord | art. 301 | salvo as garantias prestadas por terceiros, exceto se este conhecia... | quote proved, two readings agree | Lei nº 10.406, de 2002 (original text) |
| wording | wrongWord | art. 465 | Se o estipulante não der execução ao contrato preliminar | quote proved, two readings agree | Lei nº 10.406, de 2002 (original text) |
| wording | wrongWord | art. 698 | com as pessoas com que houver tratado em nome do comitente | quote proved, two readings agree | Lei nº 10.406, de 2002 (original text) |
| wording | wrongWord | art. 862 | ainda quando se houvesse abatido | quote proved, two readings agree | Lei nº 10.406, de 2002 (original text) |
| wording | wrongWord | art. 872 | Nas despesas do enterro | quote proved, two readings agree | Lei nº 10.406, de 2002 (original text) |
| wording | wrongWord | art. 890 | termos e formalidade prescritas | quote proved, two readings agree | Lei nº 10.406, de 2002 (original text) |
| wording | wrongWord | art. 1.098, II | possuídas por sociedades ou sociedades por esta já controladas | quote proved, two readings agree | Lei nº 10.406, de 2002 (original text) |
| wording | wrongWord | art. 1.117 | A deliberação dos sócios da sociedade incorporada deverá aprovar as... | quote proved, two readings agree | Lei nº 10.406, de 2002 (original text) |
| wording | wrongWord | art. 1.187, p.u. | desde que se preceda, anualmente, à sua amortização | quote proved, two readings agree | Lei nº 10.406, de 2002 (original text) |
| wording | wrongWord | art. 1.224 | se abstém de retornar a coisa | quote proved, two readings agree | Lei nº 10.406, de 2002 (original text) |
| wording | wrongWord | art. 1.273 | Se a confusão, comissão ou adjunção se operou de má-fé | quote proved, two readings agree | Lei nº 10.406, de 2002 (original text) |
| wording | wrongWord | art. 1.274 | à confusão, comissão ou adjunção aplicam-se as normas dos arts. 1.2... | quote proved, two readings agree | Lei nº 10.406, de 2002 (original text) |
| wording | wrongWord | art. 1.339 | correspondentes as unidades imobiliárias | quote proved, two readings agree | Lei nº 10.406, de 2002 (original text) |
| wording | wrongWord | art. 1.550, § 2º | em idade núbia | quote proved, two readings agree | Lei nº 13.146, de 2015 |
| wording | wrongWord | art. 1.573 | Podem caracterizar a impossibilidade da comunhão de vida a ocorrênc... | quote proved, two readings agree | Lei nº 10.406, de 2002 (original text) |
| wording | wrongWord | art. 1.642, I | com as limitações estabelecida no inciso I do art. 1.647 | quote proved, two readings agree | Lei nº 10.406, de 2002 (original text) |
| wording | wrongWord | art. 1.717 | constituídos como bem da família | quote proved, two readings agree | Lei nº 10.406, de 2002 (original text) |
| wording | wrongWord | art. 1.792 | demostrando o valor dos bens herdados | quote proved, two readings agree | Lei nº 10.406, de 2002 (original text) |
| wording | wrongWord | art. 1.968, § 2º | de preferencia aos outros | quote proved, two readings agree | Lei nº 10.406, de 2002 (original text) |
| logic | conflictingDefinition | art. 1.099 | Diz-se coligada ou filiada a sociedade de cujo capital outra socied... | quote proved, two readings agree | Lei nº 10.406, de 2002 (original text) |
| logic | contradiction | art. 1.790 | quanto aos bens adquiridos onerosamente na vigência da união estável | proved over a model of the words | Lei nº 10.406, de 2002 (original text) |
| logic | gap | art. 599, p.u., III | de véspera, quando se tenha contratado por menos de sete dias. | quote proved, two readings agree | Lei nº 10.406, de 2002 (original text) |
| logic | gap | art. 1.551 | Não se anulará, por motivo de idade, o casamento de que resultou gr... | proved over a model of the words | Lei nº 13.811, de 2019 (rewrote art. 1.520 and left art. 1.551) |
| outdated | expired | art. 2.029 | Até dois anos após a entrada em vigor deste Código | quote proved, two readings agree | Lei nº 10.406, de 2002 (original text) |
| outdated | expired | art. 2.031 | até 11 de janeiro de 2007 | proved | Lei nº 11.127, de 2005 (redação) |
| outdated | expired | art. 2.042 | no prazo de um ano após a entrada em vigor deste Código | quote proved, two readings agree | Lei nº 10.406, de 2002 (original text) |
| outdated | heldUnconstitutional | art. 1.790 | A companheira ou o companheiro participará da sucessão do outro, qu... | in force proved, holding recorded | Lei nº 10.406, de 2002 (original text) |
| outdated | staleName | art. 1.071, VIII | o pedido de concordata. | quote proved, two readings agree | Lei nº 10.406, de 2002 (original text) (the words; the institution they name was abolished later) |
| outdated | staleName | art. 1.072, § 4º | concordata preventiva | quote proved, two readings agree | Lei nº 10.406, de 2002 (original text) (the words; the institution they name was abolished later) |
| outdated | staleName | art. 1.103, VII | confessar a falência da sociedade e pedir concordata | quote proved, two readings agree | Lei nº 10.406, de 2002 (original text) (the words; the institution they name was abolished later) |
| outdated | supersededByAmendment | art. 1.571, III | pela separação judicial; | in force proved, holding recorded | Emenda Constitucional nº 66, de 2010 (broke later) |
| outdated | supersededByAmendment | art. 1.580 | Decorrido um ano do trânsito em julgado da sentença que houver decr... | in force proved, holding recorded | Emenda Constitucional nº 66, de 2010 (broke later) |
| outdated | supersededByAmendment | art. 1.580, § 2º | no caso de comprovada separação de fato por mais de dois anos | in force proved, holding recorded | Emenda Constitucional nº 66, de 2010 (broke later) |

**In the compilation only, not in the law** (1):

| family | kind | where | words | evidence | introduced by |
|---|---|---|---|---|---|
| wording | punctuation | art. 1.636 | Art 1.636. | proved | the Planalto compilation (not the law) |

Evidence: **proved** means the kernel checks the fault itself from the official structure or words. **Words proved,
intent read**: the kernel checks that the citation's words share a term with the provision meant and not with the
one cited; that it is the one meant is the reading. **Quote proved, two readings agree**: the kernel checks that the
quoted words are at that place; what is wrong with them is the readers' judgment. **In force proved, holding
recorded**: the kernel checks that the compilation still prints the provision in force (and, for art. 1.790, that its
own note cites the case); the Court's holding is recorded, not proved. "Introduced by" comes from the compilation's
notes beside the unit; "original text" means the unit carries no amendment note.

What the list shows:

- **Most faults were born with the Code.** 34 of the 44 faults in the law sit in the original text of 2002, and several of the wording slips are departures from the 1916 Code whose wording the 2002 text carried over ("abstido"
  became "abatido" in art. 862; "retomar" became "retornar" in art. 1.224; "As despesas" became "Nas despesas" in art.
  872; "comistão" became "comissão" in arts. 1.273 and 1.274). Art. 496's "Em ambos os casos", left behind when the
  bill lost its second case, is the one the Conselho da Justiça Federal's Enunciado 177 already tells courts to
  disregard; art. 1.829, I's citation of art. 1.640 for the mandatory separation regime of art. 1.641 is a
  slip long noted in doctrine.
- **Later laws broke what was sound.** The Estatuto da Pessoa com Deficiência (Lei 13.146/2015) revoked art. 1.557,
  IV and left arts. 1.559 and 1.560, III citing it; the 2015 Code of Civil Procedure revoked art. 1.772 and left art.
  1.781 citing it; Lei 13.146/2015 also wrote "idade núbia" for "idade núbil" into art. 1.550, § 2º. The insolvency
  law of 2005 (Lei 11.101) abolished the concordata three provisions still name.
- **The Constitution and the Court overtook some of it.** Art. 1.790 (the companion's succession) is printed in
  force though the Supreme Federal Court held it unconstitutional; arts. 1.571, III and 1.580 still make divorce wait
  on separação judicial, which Constitutional Amendment 66/2010 removed.
- **Spent transitional rules.** Arts. 2.029, 2.031 and 2.042 still state deadlines that ran out between 2004 and 2007.

### Law or implementation? Verifying each fault

A fault listed here could come from the law, from the compilation the project reads, or from the project itself
(its parser, its reference finder, its readers). Each was checked against sources the parser never read
([tools/verify_faults.py](tools/verify_faults.py), result in [results/fault-origin.json](results/fault-origin.json),
sources in [data/source2/](data/source2/)):

1. **The words are in the page.** Every fault's quoted words occur in the raw compilation page, read afresh (tags
   stripped, entities decoded), not only in the parsed data: 45 of 45.
2. **The words are in the law as enacted.** The unit's words occur in the Câmara dos Deputados transcription of the
   Code as published in the DOU on 11 January 2002 or, for a unit an amendment wrote, in that amending law as
   published (Leis 13.146/2015, 13.777/2018, 11.127/2005). For the four references to provisions not in force, the
   revoking or vetoing provision is found in the amending law: Lei 13.146/2015, art. 123, V ("o inciso IV do art.
   1.557"); Lei 13.105/2015, art. 1.072, II ("1.768 a 1.773"); Lei 13.777/2018, which prints art. 1.358-J, § 5º
   "(VETADO)". Result: **44 faults are the law's own, 1 is the compilation's, 0 the implementation's.**
3. **The whole parse matches the sources.** Every one of the 3,764 units in force occurs word for word in the
   compilation page, and every unit the compilation marks with no amendment occurs word for word in the 2002 enacted
   text. So the data the kernel reasons about is the page, and the page matches the law where it says it does.
4. **Outside facts checked.** The Court's theses (Tema 809, RE 878.694, judged 10 May 2017, with Tema 498; Tema
   1.053, RE 1.167.478, judged 8 November 2023), the text of CJF Enunciado 177 on art. 496, and the 1916 Code's
   wordings cited above (arts. 522, 1.332, 1.342, and its heading "Da confusão, comistão e adjunção") were checked
   against their published texts.

The audit found three faults of the implementation, now corrected. None had produced a listed fault, but they had
changed the data: the parser dropped law text printed as a link (art. 2.041 lost "(Lei nº 3.071, de 1º de janeiro
de 1916)", and its rule was re-encoded from the corrected words), left a stray point where a note sat between a
colon and a full stop (art. 1.584, caput and I), and misread a note whose parenthesis is split around its link (art.
228, II). A model was also strengthened: the art. 1.790 / art. 1.844 result now proves that the shares fall short of
the estate, where it first compared two flags.

### Models

Proved over small models of the provisions, each tied to its words by a proved quote (`BrLaw/Logic/`):

- **Capacity (arts. 3, 4, 5).** The three classes by age, absolutely incapable, relatively incapable and capable,
  cover every age once (`capacity_partition`). Read strictly, "maiores de dezesseis" would leave a person of exactly
  sixteen in no class (`strict_reading_gap`); the Code's counting in completed years closes it. Emancipation by grant
  reaches exactly the relatively incapable minors.
- **The age of sixteen** is one figure in all six provisions that name it, arts. 3, 4 I, 5 p.u. I, 1.517, 1.552 and
  1.560 § 1 (`sixteen_everywhere`).
- **Marriage below the minimum age.** Since Lei 13.811/2019, art. 1.520 forbids it "em qualquer caso", but art. 1.551
  still bars annulment for age when a pregnancy resulted: there is a forbidden marriage the Code will not annul
  (`forbidden_yet_unannullable`). Not a contradiction, both rules can be followed; the pregnancy exception the 2019 law
  removed from art. 1.520 survives in art. 1.551.
- **Succession.** With only collaterals surviving, the companion of art. 1.790 always takes less than a spouse would
  (`companion_less_than_spouse`), the difference the Court struck down. And read as its caput says, art. 1.790 with
  art. 1.844 leaves a lone companion's non-onerous goods to no one: the shares the two articles give fall short of the
  estate whenever there are such goods (`caput_reading_leaves_goods_to_no_one`).
- **Prescription (arts. 205, 206).** § n of art. 206 sets n years, for n from 1 to 5, each shorter than art. 205's ten.

## Lint of PL nº 4/2025 (the reform bill)

**What.** PL nº 4/2025 ("Dispõe sobre a atualização da Lei nº 10.406 ... (Código Civil)"), by Senator Rodrigo Pacheco,
the text of the Senate's commission of jurists, filed on 31 January 2025 and still before a Senate committee in
December 2026. Its Art. 2 quotes 1,117 articles of the Code (900 rewritten, 217 added), and 86 more for a new Livro VI
(Do Direito Civil Digital); its Art. 20 revokes 202 provisions; 3,286 units in all. Source: the Senate's open-data API,
two PDFs: the bill as filed ("Projeto de Lei Ordinária") and the avulso published on 7 February 2025 ("Avulso inicial
da matéria"), both in [data/bill/](data/bill/). The lint is of the bill **as filed**, as Lexifina linted H.R. 930 as
introduced; every finding says whether the avulso still has it. The committee report of 3 December 2026 (588 pages,
with a substitute text) is not linted.

**How.** As Lexifina did, the instructions are applied to the official text in Lean:

1. `tools/bill_parse.py` reads the bill into instructions: per quoted article, its units in order, each kept (a dotted
   line), rewritten, or revoked; and the revocations of Art. 20, XI.
2. `BrLaw/Bill/Basic.lean` defines `amend`: the instructions merged into the Code in article order; an instruction
   with a dotted line amends in part (units it does not mention stay), one without rewrites the article whole (LC
   95/1998, art. 12, III, d); then the revocations. `BrLaw/Bill/Amended.lean`: `amended := amend code instrs revs`,
   the Code as the bill would leave it, **computed by Lean**.
3. `BrLaw/Bill/Lint/` proves, each in its own module, the exact findings of each check: every instruction against the
   Code in force (a dotted line that finds no unit; new words for a revoked or vetoed number, LC 95/1998, art. 12, III,
   c); every revocation (none revokes a missing or already revoked unit, none revokes a unit the bill rewrites); the
   numbering of `amended` and of Livro VI (sequence, gaps, repeats, LC 95/1998, art. 10); the designations the bill
   prints; and every one of the 672 citations read in the amended Code's words (`badRefs` over `amended ++ livroVI`).
4. Reading: Claude Haiku 5.5 read every article the bill writes for faults the structure cannot show
   ([review/bill/SPEC.md](review/bill/SPEC.md)); Claude Opus 5.5 judged each of the 273 candidates, both at extra-high
   effort. 136 were confirmed and are listed; 137 were rejected (mostly a rule and its special exception, or Portuguese
   that is correct as printed).

**Is a finding the bill's or ours?** Checked the way the Code's faults were:

- The parser was checked against a fresh reading of both PDFs that does not use it (`tools/bill_verify.py`): for all
  1,203 articles of the filed bill, the units it read are exactly those a plain scan of the text finds. Building that
  check found and fixed seven parser faults first (an inciso after "…; e" dropped, lettered units "IV-A" and "§ 2º-A"
  read as IV and § 2º, a bare dotted line glued to the unit before, a "§ 1º" citation at the start of a line taken for
  a paragraph, a dotted caput ending in ":" not recognised, the bill's "Ar. 609-D." typo); and the plain extraction of
  the PDF was rejected for the layout one, because it reorders Art. 20.
- Every reading finding's words occur in the filed bill as read afresh (136 of 136); every mechanical finding is
  recomputed by the kernel.
- The two texts were compared page against page: the avulso is re-typeset and corrects some slips (images of the
  pages confirm it: the filed bill prints art. 1.536, VI where the avulso prints V).

**Findings** ([results/bill-lint.csv](results/bill-lint.csv), [results/bill-lint.json](results/bill-lint.json), by
article in [index/pl-4-2025.md](index/pl-4-2025.md)):

| finding | evidence | count | still in the avulso |
|---|---|---|---|
| new words for a revoked or vetoed number (LC 95/1998, art. 12, III, c): arts. 3, I–II; 10, III; 206, § 1º, II; 757 to 801 (insurance, revoked by Lei 15.040/2024) | proved | 30 | 30 |
| a citation that fails once the bill is applied: 9 in the bill's own words (arts. 592, II; 1.057; 1.560, III ×3; 1.781; 1.832 ×3), 2 in words it leaves (arts. 1.087, 2.029) | proved | 11 | 11 |
| "parágrafo único" beside numbered paragraphs (the bill adds §§ and does not deal with the p.u.) | proved | 20 | 20 |
| designation skipped (arts. 206, § 3º; 801; 1.080-A; 1.240-A ×2; 1.536) or repeated (art. 1.801, V; Livro VI) | proved | 8 | 4 |
| designation printed in none of the Code's forms ("Ar. 609-D.", "Art. 1052-A.", "Art. 1.512–A.") | proved | 15 | 11 |
| a dotted line keeping a unit that does not exist (art. 1.080-A, § 1º); a lone § 1º (art. 1.240-A) | proved | 2 | 2 |
| Livro VI: 86 articles with no number | proved | 1 | corrected |
| no "(NR)" on any rewritten article (LC 95/1998, art. 12, III, d) | counted | 1 | 1 |
| wrong, missing or extra word; punctuation | read | 103 | 100 |
| misaimed citation (incl. the bill's Art. 20, p.u., and art. 1.368-E citing Lei 11.105 for the insolvency law 11.101) | read | 12 | 12 |
| contradiction (arts. 787, 831, 985, 1.795, 1.872, 2.015), gap (arts. 1.521, VII; 1.653-A; 1.783-D; 1.868), conflicting figures (1.822-A; 1.868, IV), circular (1.072, § 7º), vacuous condition (1.633), conflicting definition, other | read | 21 | 21 |

## Search and index

Everything above, searchable ([index/README.md](index/README.md)):

- **Text.** One Markdown page per article in [index/artigos/](index/artigos/) (2,395 pages: the Code's 2,092 articles and
  the 303 the bill would add): heading, every unit with its status and amendment notes, what it cites and what cites
  it, its typed rules, its faults with their origin, and what PL nº 4/2025 would write there with the lint's findings.
  A table of contents, [index/codigo-civil.md](index/codigo-civil.md), and the bill's findings page,
  [index/pl-4-2025.md](index/pl-4-2025.md). GitHub's own search indexes them.
- **Records.** [index/search.jsonl](index/search.jsonl): one JSON record per unit (4,783), and
  [index/codigo-civil.sqlite](index/codigo-civil.sqlite): the same in SQLite with a full-text index (FTS5, accents
  ignored), queried by `tools/search.py` or any SQLite client.
- **Web.** [The search page](https://renoirvieir4.github.io/lean-brazilian-civil-code/) (GitHub Pages, `docs/`): search in the browser, linked to the article pages.
- **Lean.** `BrLaw.Index`: search and lookup over the same data the kernel checks, and the text of every article as
  the docstring of its value.

## Build

You need Lean 4.23.0 (pinned in `lean-toolchain`) and Python 3 (standard library only).

```sh
lake build BrLaw          # every theorem, checked by the kernel
sh tools/build-all.sh     # regenerate everything (Code, bill, index) from the sources, then build and audit
```

The build uses the local Constitution.

No `sorry`, no `native_decide`, no `admit` (`tools/no_sorry.py` checks). Every data theorem is proved by
`decide +kernel`, which the kernel checks by evaluation: most depend on no axiom at all, the rest only on `propext`.
The model theorems use `omega` and `simp`, which use Lean's standard axioms (`propext`, `Quot.sound`,
`Classical.choice`). `tools/axioms.lean` prints the axioms of every headline theorem. A build before
constitutional integration is recorded in [results/build-log.txt](results/build-log.txt).

## Reproduce from the official source

See [REPRODUCE.md](REPRODUCE.md).

## Sources and provenance

- The Civil Code: Presidência da República, Casa Civil, Subchefia para Assuntos Jurídicos, the compiled text
  (texto compilado), `https://www.planalto.gov.br/ccivil_03/leis/2002/l10406compilada.htm`, read Dec 8, 2026. The
  page read is in `data/source/`; its SHA-256 is in `data/cc.json` and in `BrLaw/Code.lean`.
- The compilation is not the official text. The page itself says so: "Este texto não substitui o publicado no DOU de
  11.1.2002". Every fault was therefore checked against the enacted text: the Câmara dos Deputados transcription of
  the Code as published in the DOU ("publicação original") and the amending laws as published by Planalto, saved in
  `data/source2/`.
- Court decisions are cited from the compilation's own notes ("Vide Recurso Extraordinário nº 878.694") and from the
  Supreme Federal Court's published theses, as recorded holdings, not proofs.
- Licence of the law: Brazilian statutes are not protected by copyright (Lei nº 9.610/1998, art. 8º, IV). Code: MIT,
  see [LICENSE](LICENSE).

## Limits, stated plainly

- **Constitutional scope.** The compatibility proofs cover the models listed in [CASES.md](CASES.md).
  The index lists eight references to other laws. A full check of those laws remains outside this project.
- **The compilation, then the enacted text.** The structure is read from the Planalto compilation, which says it does
  not replace the text published in the Diário Oficial da União. Each fault was then checked against a transcription
  of the enacted text, not against an image of the DOU page itself; where the two transcriptions agree (art. 1.337)
  the slip is taken to be the law's.
- **The parser reads the page.** Every structural theorem is about `data/cc.json`, which a program read from HTML.
  The kernel proves facts about that data, not that the data is the page; the audit above checks that it is (every unit
  in force occurs word for word in the page). Six parser errors were caught and fixed: three during the build (a
  revoked unit printed "(revogado)" in lower case, one printed "( Revogado)" with a space, amendment notes printed as
  plain text), one reported by a rules-layer reader, and three by the audit (law text printed as a link, stray points
  left by notes, a split parenthesis). Each fault quotes its words so a reader can check them against the page.
- **References are plain text.** The finder is a program. Its census found every target it produced right, with 19
  citations only partly read (mostly plural "artigos antecedentes") and 3 missed; those 22 are corrected in
  `data/refs-overrides.json` from the second reading, and the correction is stated in each reference's record. A
  citation the finder did not see is not checked.
- **The rules layer is a reading.** The kernel proves the encoding's form (place, quote, references, coverage), not
  its content. The content was read by one model and checked by a second, which judged 90.5 percent of units right on
  every field and fixed the rest; there was no third full reading, so some errors remain. The catalog audit
  relies on the reader to identify rules about the same act. The reported logical faults come from the
  readings and require agreement between two readers. The logic sweep for Lexifina's five kinds read every definition, every
  pair of rules on one subject setting different figures or with opposite force, and every bounded condition the
  typed rules hold; a conflict between provisions the rules layer did not encode as rules on the same subject could
  still be missed.
- **Faults by reading are recorded, not proved.** A wrong word, a stale name, a misaimed citation, a gap: for these the
  kernel proves the words are there and the readers agree on what is wrong with them. The judgment is theirs.
- **Court holdings are curated, not surveyed.** Two lines of decisions are recorded: art. 1.790 (held
  unconstitutional, Temas 498 and 809) and the separação judicial provisions (EC 66/2010, Tema 1.053). Decisions that
  read a provision in conformity with the Constitution without striking it (for example on art. 1.723 and same-sex
  unions, or on art. 1.641, II) are not faults and are not listed. A full table of the Court's decisions on the Code
  is not built.
- **The models are small.** `BrLaw/Logic/` models a few provisions. Each model is a reading tied to the words by a
  proved quote; its theorems are proofs about the model, not about the law beyond it.
- **The bill lint.** It is of the bill as filed; the avulso is linted only to compare, and the committee report of
  December 2026 is not linted. The bill's amendments to other laws (its Arts. 3 to 10) are not checked against those
  laws. The meaning given to a unit an instruction does not mention (kept when the instruction keeps anything with a
  dotted line, gone when it rewrites the whole article) is the drafting convention, not something the bill states;
  the 321 units concerned are listed in `data/bill/lint.json`. The reading lint found what two readers agreed on; it is
  not a complete review of a 269-page bill.
- **Not done, queued:** a third full reading of the rules layer; linting the committee's substitute text; tracing each fault through the full history of amending
  laws beyond the compilation's notes; the same work for the Code of Civil Procedure.

## Em português

A versão completa deste documento em português está em [README.pt-BR.md](README.pt-BR.md).
