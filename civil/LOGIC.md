# Logical faults in the Civil Code (Lei nº 10.406/2002)

Conflicting definitions, conflicting figures, conflicting rules, circular definitions and vacuous conditions: the five kinds of logical error Lexifina reported in US law ([blog](https://lexifina.com/blog/logical-errors-in-us-law), [lean-us-law](https://github.com/lexifina/lean-us-law)), looked for here with the same criteria and the same evidence standards. Every finding below quotes the official words, names the provisions in conflict, and says how it is known.

## How they were found

1. **Every unit read.** Each unit of the text was read by a first reader (Claude Haiku 5.5) into typed rules, flagging faults, and re-read by a second (Claude Opus 5.5) who confirmed or rejected each flag; a fault the second reader added went to a third, blind reading.
2. **A sweep for the five kinds.** A program (`tools/logic_sweep.py`) gathered every place one of them could be, from the typed rules: every definition grouped by the term it defines (and the ones whose term recurs in their own words), pairs of rules on the same subject that set different figures, pairs with opposite force, crimes described alike with different penalties, and every condition that sets a bound, an age, a period or a status; two bounds on one quantity joined by "ou" or "e" were checked mechanically. A first reader went through every candidate, a second reader confirmed or rejected each finding and read the candidates afresh, and a third reading settled every finding the two did not share.
3. **Proved where the words allow.** Where the conflict is arithmetic in the words themselves (bounds, fractions, limits), a Lean model proves it, and the kernel checks every phrase the model reads in the official text (`BrLaw/Logic*`).

As Lexifina put it, *a pattern is not an error*: most candidates were a rule and its exception, a special rule beside a general one, or rules for different cases, and were rejected. Not a conflict: one definition whose scope lies inside another's (the narrower governs); a rule and its stated exception; a crime with an element another lacks. A conflict: two provisions printed in force that apply to the same case, with nothing in either deciding which wins, even where doctrine reads in an implicit revocation.

## The sweep in numbers

| candidates | count |
|---|---|
| definitions read (terms defined more than once / circular candidates) | 278 (30 / 113) |
| pairs of rules setting different figures for close subjects | 58 |
| pairs of rules with opposite force | 109 |
| conditions checked (bounds checked mechanically) | 551 (0) |

First reading of the sweep: 8 findings; second reading: 0 confirmed, 8 rejected, 1 added; third reading (of findings the first two did not share): 0 confirmed, 1 rejected. Findings already found by the unit-by-unit reading are listed once.

## Summary

| kind | findings | proved | reading | the law's | the compilation's |
|---|---|---|---|---|---|
| Conflicting definitions (`conflictingDefinition`) | 1 | 0 | 1 | 1 | 0 |
| Conflicting figures (`conflictingFigures`) | 0 | 0 | 0 | 0 | 0 |
| Conflicting rules (`contradiction`) | 1 | 1 | 0 | 1 | 0 |
| Circular definitions (`circular`) | 0 | 0 | 0 | 0 | 0 |
| Vacuous conditions (`vacuousCondition`) | 0 | 0 | 0 | 0 | 0 |
| Gaps (`gap`) | 2 | 1 | 1 | 2 | 0 |

Evidence: **proved**, proved in Lean (the kernel checks every quoted phrase in the official words and proves the conflict over a model of them); **reading**, a reading, confirmed by a second reading (or added by the second and confirmed by a third); not proved; **mechanical**, found by a program check; the kernel proves the textual half.

## Conflicting definitions

*One term given two meanings in overlapping scopes, with no rule of priority.*

### 1. CC art. 1.099 ⟷ CC art. 1.097

> Diz-se coligada ou filiada a sociedade de cujo capital outra sociedade participa com dez por cento ou mais, do capital da outra, sem controlá-la.

Art. 1.097 defines 'coligadas' as the genus (controladas, filiadas or de simples participação); art. 1.099 defines 'coligada' as a synonym of 'filiada' (10% or more, without control). In the same chapter a controlled company, or one held below 10%, is 'coligada' under 1.097 but not under 1.099.

- **kind:** `conflictingDefinition`; **severity:** high
- **evidence:** reading; Lean value `CC-R-6833c901` in `BrLaw/Faults.lean`
- **origin:** law: the unit's words are in the text as enacted in 2002 (DOU, Câmara transcription)
- **words written by:** Lei nº 10.406, de 2002 (original text)

## Conflicting figures

*Two figures for one thing that disagree (two periods, amounts, fractions or penalties for the same act), nothing deciding which wins.*

None: no candidate meets the criteria once read against the words.

**Considered and rejected** (a reader flagged it; the next reading rejected it):

- 1.341 II ⟷ 1.342: Art. 1.342 is a special rule for one kind of useful work, additions to the common parts made 'a fim de lhes facilitar ou aumentar a utilização' (the words art. 96, § 2º uses to define 'úteis'), with its own two-thirds quorum, so it carves a narrower case out of the general majority of art. 1.341, II and the narrower governs.
- 206 p3/I ⟷ 206 p5/I: Art. 206, § 3º, I names a specific claim, rent of urban or rural buildings, while § 5º, I is the general rule for any liquid debt in a written instrument, so the narrower governs; the same holds for § 3º, II and VIII.
- 999 ⟷ 1.076 II: Art. 999 is a rule of the sociedade simples and art. 1.076, II one of the sociedade limitada, and art. 1.053 applies the sociedade simples rules to the limitada only 'nas omissões deste Capítulo', so the text itself makes the limitada's quorum govern.
- 1.336 p2 ⟷ 1.337: Different fines for different facts: art. 1.336, § 2º sets the quorum for charging the fine for a breach of incisos II to IV when the convention sets none, while art. 1.337 is a separate, added sanction for reiterated non-compliance ('reiteradamente', graded 'conforme a gravidade das faltas e a reiteração'), so both can be imposed and the two quorums do not govern the same decision.
- 1.909 pu ⟷ 1.859: Art. 1.909 is a special rule for annulling a testamentary disposition on named grounds (erro, dolo, coação), counted from knowledge of the vice, while art. 1.859 is the general period to impugn the validity of the testament, counted from its registration; they count from different events for different acts and the narrower governs.
- 2.027 pu ⟷ 2.027, 178 II: Art. 2.027 borrows from the general law only the grounds of annulment ('pelos vícios e defeitos') and sets its own one-year period for one specific act, the partilha, so its parágrafo único is a special rule beside the general four years of art. 178 and the narrower governs.
- 39 pu ⟷ 1.822: Different cases counting from different events: art. 39, parágrafo único governs the goods of an absent who does not return, counted from the opening of the definitive succession, while art. 1.822 governs a deceased's vacant inheritance, counted from the opening of that succession; art. 28, § 2º borrows from arts. 1.819 to 1.823 only the form of the arrecadação, and art. 39, parágrafo único is the specific rule for where the absent's arrecadated goods go.
- 1.560 III ⟷ 1.557: Not a conflict of figures but a reference to a revoked unit: art. 1.560, III (like art. 1.559) citing art. 1.557, IV, revoked by Lei 13.146/2015, is already recorded and proved as a reference fault in results/faults.json, so this finding duplicates it.
- 39 pu ⟷ 1.822, 28 p2, 39: third reading: Art. 28, § 2º takes from arts. 1.819 to 1.823 only 'a forma' of the 'arrecadação dos bens do ausente', that is, how the goods are collected and kept (a curator, editais). It does not take where the collected goods end up or when; art. 39, parágrafo único says that, in a rule written for the absent person's 'bens arrecadados'. That object and setting are ones art. 1.822 lacks: the absent person may still return (arts. 36 and 39 caput), and death is presumed only when the definitive succession can open (art. 6). Art. 1.822 is the general rule for a deceased person's vacant estate, counted from the opening of that succession. The specific rule governs the absent person's goods, so the same goods do not carry two periods with nothing deciding between them.

## Conflicting rules

*Two rules that cannot both be followed, nothing deciding which wins.*

### 2. CC art. 1.790

> quanto aos bens adquiridos onerosamente na vigência da união estável

Art. 1.790 confines the surviving companion's share to goods acquired for value during the union (caput), and gives the companion 'a totalidade da herança' when there are no relatives (IV). Read as the caput says, a companion who dies with no relatives leaves the other goods to no one, since art. 1.844 sends the estate to the Municipality only when no companion survives; read with IV over the caput, the companion takes all. Both rules are printed in force and the text does not say which wins. (The Supreme Federal Court held the article unconstitutional in RE 878.694, which the fault list records separately.)

- **kind:** `contradiction`, shape `never applies`; **severity:** high
- **evidence:** proved (proved by BrLaw.Logic.Succession.caput_reading_leaves_goods_to_no_one); Lean value `CC-L-1790` in `BrLaw/Faults.lean`
- **origin:** law: the unit's words are in the text as enacted in 2002 (DOU, Câmara transcription)
- **words written by:** Lei nº 10.406, de 2002 (original text)

## Circular definitions

*A definition that depends on itself, so its meaning cannot be settled.*

None: no candidate meets the criteria once read against the words.

## Vacuous conditions

*A rule, condition or exception that can never apply or never be met, or a restriction that every case meets.*

None: no candidate meets the criteria once read against the words.

## Gaps

*A case the rule plainly means to cover that none of its branches reaches.*

### 3. CC art. 599, parágrafo único, III ⟷ CC art. 599, parágrafo único, I; CC art. 599, parágrafo único, II

> de véspera, quando se tenha contratado por menos de sete dias.

Branches I and II key on the period by which the salary is fixed (a month or more; a week or a fortnight), III on having contracted 'por menos de sete dias'. A contract without stipulated term whose salary is fixed by a period of seven days or more that is neither a week, a fortnight nor a month or more (e.g. by ten days; or by the day, if III is read as the contract's duration) reaches no branch, though 'Dar-se-á o aviso' means every resolution under the caput to have a notice period.

- **kind:** `gap`; **severity:** high
- **evidence:** reading; Lean value `CC-R-958205ac` in `BrLaw/Faults.lean`
- **origin:** law: the unit's words are in the text as enacted in 2002 (DOU, Câmara transcription)
- **words written by:** Lei nº 10.406, de 2002 (original text)

### 4. CC art. 1.551

> Não se anulará, por motivo de idade, o casamento de que resultou gravidez.

Since Lei nº 13.811/2019, art. 1.520 forbids the marriage of anyone below the minimum age 'em qualquer caso'; the civil sanction for such a marriage is annulment (art. 1.550, I). Art. 1.551, left as it was, still bars that annulment when the marriage resulted in pregnancy, so in that case a marriage the Code forbids in any case has no sanction for the age: the pregnancy exception the 2019 law removed from art. 1.520 survives in art. 1.551.

- **kind:** `gap`; **severity:** medium
- **evidence:** proved (proved by BrLaw.Logic.Marriage.forbidden_yet_unannullable); Lean value `CC-L-1520` in `BrLaw/Faults.lean`
- **origin:** law: the unit's words are in the text as enacted in 2002 (DOU, Câmara transcription)
- **words written by:** Lei nº 13.811, de 2019 (rewrote art. 1.520 and left art. 1.551)

## Files

- `results/logical.csv`: the logic family, one row per fault (columns: `results/SCHEMA.md`).
- `results/faults.csv`, `results/faults.jsonl`: every fault of every family.
- `review/logic/`: the sweep: its specification (`SPEC.md`, `REVIEW.md`), the candidates (`input/`), the first reading (`out/`), the second (`review/`).
- `BrLaw/Faults.lean`: every fault as a Lean value; `faults_ok` proves each sits on the words it quotes and its evidence checks.
