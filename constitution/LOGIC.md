# Logical faults in the Federal Constitution of 1988, the ADCT and the amendments' own articles

Conflicting definitions, conflicting figures, conflicting rules, circular definitions and vacuous conditions: the five kinds of logical error Lexifina reported in US law ([blog](https://lexifina.com/blog/logical-errors-in-us-law), [lean-us-law](https://github.com/lexifina/lean-us-law)), looked for here with the same criteria and the same evidence standards. Every finding below quotes the official words, names the provisions in conflict, and says how it is known.

## How they were found

1. **Every unit read.** Each unit of the text was read by a first reader (Claude Haiku 5.5) into typed rules, flagging faults, and re-read by a second (Claude Opus 5.5) who confirmed or rejected each flag; a fault the second reader added went to a third, blind reading.
2. **A sweep for the five kinds.** A program (`tools/logic_sweep.py`) gathered every place one of them could be, from the typed rules: every definition grouped by the term it defines (and the ones whose term recurs in their own words), pairs of rules on the same subject that set different figures, pairs with opposite force, and every condition that sets a bound, an age, a period or a status; two bounds on one quantity joined by "ou" or "e" were checked mechanically, and so was every bracket table (sibling units that split one quantity into ranges). A first reader went through every candidate, a second reader confirmed or rejected each finding and read the candidates afresh, and a third reading settled every finding the two did not share.
3. **Proved where the words allow.** Where the conflict is arithmetic in the words themselves (bounds, brackets, shares, limits), a Lean model proves it, and the kernel reads every figure from the official words itself (`BrConst/Logic.lean`, `BrConst/Quantities.lean`).

As Lexifina put it, *a pattern is not an error*: most candidates were a rule and its exception, a special rule beside a general one, or rules for different cases, and were rejected. Not a conflict: one definition whose scope lies inside another's (the narrower governs); a rule and its stated exception; a transitional rule whose period has ended (spent by design). A conflict: two provisions printed in force that apply to the same case, with nothing in either deciding which wins, even where doctrine reads in an implicit revocation.

## The sweep in numbers

| candidates | count |
|---|---|
| definitions read (terms defined more than once / circular candidates) | 236 (34 / 68) |
| pairs of rules setting different figures for close subjects | 220 |
| pairs of rules with opposite force | 190 |
| rules whose conditions set a bound, an age, a period or a status, read | 682 |
| two bounds on one quantity in one phrase, checked mechanically (found vacuous) | 8 (0) |

First reading of the sweep: 5 findings; second reading: 0 confirmed, 5 rejected, 1 added; third reading (of findings the first two did not share): 1 confirmed, 3 rejected. Findings already found by the unit-by-unit reading are listed once.

## Summary

| kind | findings | proved | reading | the law's | the compilation's |
|---|---|---|---|---|---|
| Conflicting definitions (`conflictingDefinition`) | 0 | 0 | 0 | 0 | 0 |
| Conflicting figures (`conflictingFigures`) | 2 | 2 | 0 | 2 | 0 |
| Conflicting rules (`contradiction`) | 0 | 0 | 0 | 0 | 0 |
| Circular definitions (`circular`) | 0 | 0 | 0 | 0 | 0 |
| Vacuous conditions (`vacuousCondition`) | 2 | 2 | 0 | 2 | 0 |
| Gaps (`gap`) | 3 | 2 | 1 | 3 | 0 |

Evidence: **proved**, proved in Lean (the kernel checks every quoted phrase in the official words and proves the conflict over a model of them); **reading**, a reading, confirmed by a second reading (or added by the second and confirmed by a third); not proved; **mechanical**, found by a program check; the kernel proves the textual half.

## Conflicting definitions

*One term given two meanings in overlapping scopes, with no rule of priority.*

None: no candidate meets the criteria once read against the words.

## Conflicting figures

*Two figures for one thing that disagree (two periods, amounts, shares, ages or brackets for the same case), nothing deciding which wins.*

### 1. CF, art. 29, IV, o) ⟷ CF, art. 29, IV, n)

> de 1.350.000 (um milhão e trezentos e cinquenta mil)

a Município of exactly 1.350.000 inhabitants falls in 2 brackets (IV/n and IV/o); they set different figures, and nothing says which applies

- **kind:** `conflictingFigures`, shape `two figures`; **severity:** high
- **evidence:** proved (proved by BrConst.cf29_councillors_boundaries); Lean value `CF-L-29IVo-1350000` in `BrConst/Faults.lean`
- **origin:** law: the words are in Emenda Constitucional nº 58 (gave the unit its words) as published in the DOU (ec-dou/emc58.html)

### 2. CF, art. 29-A, II ⟷ CF, art. 29-A, I

> entre 100.000 (cem mil)

a Município of exactly 100.000 inhabitants falls in 2 brackets (I and II); they set different figures, and nothing says which applies

- **kind:** `conflictingFigures`, shape `two figures`; **severity:** high
- **evidence:** proved (proved by BrConst.cf29A_spending_boundaries); Lean value `CF-L-29AII-100000` in `BrConst/Faults.lean`
- **origin:** law: the words are in Emenda Constitucional nº 58 (gave the unit its words) as published in the DOU (ec-dou/emc58.html)

**Considered and rejected** (one reading reported it; the reading that settled it rejected it):

- EC20:14 ⟷ EC41:5: rejected by the second and the third readings. EC 41/2003, art. 5 re-fixes the RGPS ceiling at R$ 2.400,00 'a partir da data de publicação desta Emenda', exactly as EC 20/1998, art. 14 had fixed it at R$ 1.200,00 from its own publication. Each 'é fixado' gives the ceiling at its own amendment's date, and neither text prints its figure as the ceiling for the other's date; 'em caráter permanente' describes how the value is indexed (by the RGPS benefit indices), not a freeze of the 1998 base against a later fixing of equal rank. This is a later amendment updating an earlier figure from its own date, which the SPEC excludes.
- ADCT:116 p3/II ⟷ ADCT:116 p3/III, ADCT:116 p3/IV: rejected by the second and the third readings. the three conditions are nested minimums ('no mínimo' 20%, 10%, 5% within the same 18 months), so the municipalities meeting II are a subset of those meeting III, and those of III a subset of IV, with the rate falling as the threshold rises (0%, 1%, 2%, residual 4% in V). The narrower condition governs: reading a broader inciso as controlling would leave II and III with no case of their own, and every reading gives a municipality the rate of the highest threshold it reaches. These are nested conditions where the narrower governs, not overlapping sibling brackets like art. 29, IV.

## Conflicting rules

*Two rules that cannot both be followed, nothing deciding which wins.*

None: no candidate meets the criteria once read against the words.

**Considered and rejected** (one reading reported it; the reading that settled it rejected it):

- EC132:9 p2 ⟷ EC132:9 p3/II/a, EC132:9 p3/I: rejected by the second and the third readings. § 1º has the complementary law choose operations for the 60% cut 'entre as relativas' to the listed goods, and § 2º bars another percentage 'em relação às hipóteses nele previstas'; § 3º, enacted in the same article at the same time, names the § 1º items by citation ('bens de que trata o § 1º, III a VI', 'serviços de que trata o § 1º, VII') and orders separate 'hipóteses' of 100% reduction and of exemption (which is not a 'percentual de redução'). The law can follow both by keeping the § 3º operations out of the § 1º set, and on the broader reading § 3º is the special rule framed against § 1º by its express citation, which would be empty if § 2º overrode it. A rule beside the special rule that expressly targets its subset is not a contradiction.

## Circular definitions

*A definition that depends on itself, so its meaning cannot be settled.*

None: no candidate meets the criteria once read against the words.

## Vacuous conditions

*A rule, condition or exception that can never apply or never be met, or a restriction that every case meets.*

### 3. EC 52/2006, art. 2º

> aplicando-se às eleições que ocorrerão no ano de 2002

EC 52, promulgated on 8 March 2006, applies itself to 'the elections that will take place in 2002', four years before it existed: as written the rule can never apply. The Supreme Court (ADI 3.685, 22.3.2006) held it could not apply to the 2006 elections either (art. 16, electoral anteriority).

- **kind:** `vacuousCondition`, shape `past when written`; **severity:** high
- **evidence:** proved; Lean value `EC52-V-2` in `BrConst/Faults.lean`
- **origin:** law: the words are in the amendment as published in the DOU (the Chamber's transcription) (ec-dou/emc52.html)
- **words written by:** Emenda Constitucional nº 52, de 2006

### 4. ADCT, art. 99, I

> para o ano de 2015

ADCT art. 99 (EC 87/2015) splits the ICMS on sales to final consumers in other States year by year, its first row 'para o ano de 2015'; but EC 87 itself (art. 3º) takes effect only 'no ano subsequente e após 90 (noventa) dias desta', that is on 1 January 2016, so the 2015 row could never apply, even on the day it took effect

- **kind:** `vacuousCondition`, shape `past when written`; **severity:** low
- **evidence:** proved; Lean value `ADCT-V-99I` in `BrConst/Faults.lean`
- **origin:** law: the words are in Emenda Constitucional nº 87 (gave the unit its words) (ec/emc87.htm)
- **words written by:** Emenda Constitucional nº 87, de 2015

## Gaps

*A case the rule plainly means to cover that none of its branches reaches.*

### 5. CF, art. 14, § 8º

> O militar alistável é elegível, atendidas as seguintes condições:

inciso I covers a soldier with fewer than ten years of service and inciso II one with more than ten: one with exactly ten meets neither of the conditions on which the caput makes eligibility depend (proved: art14p8_gap, art14p8_only_gap)

- **kind:** `gap`, shape `value covered by no branch`; **severity:** high
- **evidence:** proved (proved by BrConst.Logic.art14p8_gap); Lean value `CF-X-f233fe99` in `BrConst/Faults.lean`
- **origin:** law: the words are in the Constitution of 1988 as published in the DOU of 5 October 1988 (cf1988-original.html)
- **words written by:** Constituição da República Federativa do Brasil de 1988 (original text)

### 6. CF, art. 29-A, VI

> acima de 8.000.001 (oito milhões e um)

a Município of exactly 8.000.001 inhabitants falls in no bracket: the one before ends below it and this one starts above it

- **kind:** `gap`, shape `value covered by no branch`; **severity:** high
- **evidence:** proved (proved by BrConst.cf29A_spending_boundaries); Lean value `CF-L-29AVI-8000001` in `BrConst/Faults.lean`
- **origin:** law: the words are in Emenda Constitucional nº 58 (gave the unit its words) as published in the DOU (ec-dou/emc58.html)

### 7. ADCT, art. 117 ⟷ ADCT, art. 115; ADCT, art. 116-A; CF, art. 159, I, b)

> A formalização dos parcelamentos de que tratam os arts. 115, 116 e 116-A deste Ato das Disposições Constitucionais Transitórias deverá ocorrer até 31 de agosto de 2026 e ficará condicionada à autorização de vinculação do Fundo de Participação dos Municípios

Since EC 136/2025, art. 115 also lets the States and the Federal District pay their pension-scheme debts in instalments, but art. 117 still makes every instalment plan of arts. 115, 116 and 116-A depend on authorising the Fundo de Participação dos Municípios to be tied up, a fund the States and the Federal District do not receive (CF, art. 159, I, a and b: the Federal District shares in the FPE). For them the condition cannot be met, and no rule says what guarantee takes its place. Desde a EC 136/2025, o art. 115 autoriza também o parcelamento dos Estados e do Distrito Federal com seus regimes próprios, mas o art. 117 continua a condicionar a formalização de todos os parcelamentos dos arts. 115, 116 e 116-A à vinculação do Fundo de Participação dos Municípios, que Estados e Distrito Federal não recebem (CF, art. 159, I, a e b: o DF participa do FPE). Para eles a condição não pode ser cumprida e nenhuma regra diz que garantia a substitui (o mesmo vale para os consórcios do art. 116-A, que não têm cota própria do FPM).

- **kind:** `gap`; **severity:** high
- **evidence:** reading; Lean value `ADCT-X-05c548a6` in `BrConst/Faults.lean`
- **origin:** law: the words are in Emenda Constitucional nº 136 (gave the unit its words) as published in the DOU (ec-dou/emc136.html)
- **words written by:** Emenda Constitucional nº 136, de 2025

## Files

- `results/logical.csv`: the logic family, one row per fault (columns: `results/SCHEMA.md`).
- `results/faults.csv`, `results/faults.jsonl`: every fault of every family.
- `review/logic/`: the sweep: its specification (`SPEC.md`, `REVIEW.md`), the candidates (`input/`), the first reading (`out/`), the second (`review/`), the third (`third.json`).
- `BrConst/Faults.lean`: every fault as a Lean value; `faults_ok` proves each sits on the words it quotes and its evidence checks.
