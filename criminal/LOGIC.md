# Logical faults in the Criminal Code (Decreto-Lei nº 2.848/1940) and the white-collar, financial and money-laundering crime laws

Conflicting definitions, conflicting figures, conflicting rules, circular definitions and vacuous conditions: the five kinds of logical error Lexifina reported in US law ([blog](https://lexifina.com/blog/logical-errors-in-us-law), [lean-us-law](https://github.com/lexifina/lean-us-law)), looked for here with the same criteria and the same evidence standards. Every finding below quotes the official words, names the provisions in conflict, and says how it is known.

## How they were found

1. **Every unit read.** Each unit of the text was read by a first reader (Claude Haiku 5.5) into typed rules, flagging faults, and re-read by a second (Claude Opus 5.5) who confirmed or rejected each flag; a fault the second reader added went to a third, blind reading.
2. **A sweep for the five kinds.** A program (`tools/logic_sweep.py`) gathered every place one of them could be, from the typed rules: every definition grouped by the term it defines (and the ones whose term recurs in their own words), pairs of rules on the same subject that set different figures, pairs with opposite force, crimes described alike with different penalties, and every condition that sets a bound, an age, a period or a status; two bounds on one quantity joined by "ou" or "e" were checked mechanically. A first reader went through every candidate, a second reader confirmed or rejected each finding and read the candidates afresh, and a third reading settled every finding the two did not share.
3. **Proved where the words allow.** Where the conflict is arithmetic in the words themselves (bounds, fractions, limits), a Lean model proves it, and the kernel checks every phrase the model reads in the official text (`BrPenal/Logic*`).

As Lexifina put it, *a pattern is not an error*: most candidates were a rule and its exception, a special rule beside a general one, or rules for different cases, and were rejected. Not a conflict: one definition whose scope lies inside another's (the narrower governs); a rule and its stated exception; a crime with an element another lacks. A conflict: two provisions printed in force that apply to the same case, with nothing in either deciding which wins, even where doctrine reads in an implicit revocation.

## The sweep in numbers

| candidates | count |
|---|---|
| definitions read (terms defined more than once / circular candidates) | 136 (18 / 42) |
| pairs of rules setting different figures for close subjects | 160 |
| pairs of crimes described alike with different penalties | 160 |
| pairs of rules with opposite force | 28 |
| conditions checked (bounds checked mechanically) | 417 (1) |

First reading of the sweep: 17 findings; second reading: 2 confirmed, 15 rejected, 0 added; third reading (of findings the first two did not share): 0 confirmed, 0 rejected. Findings already found by the unit-by-unit reading are listed once.

## Summary

| kind | findings | proved | reading | the law's | the compilation's |
|---|---|---|---|---|---|
| Conflicting definitions (`conflictingDefinition`) | 0 | 0 | 0 | 0 | 0 |
| Conflicting figures (`conflictingFigures`) | 12 | 3 | 9 | 12 | 0 |
| Conflicting rules (`contradiction`) | 2 | 1 | 1 | 2 | 0 |
| Circular definitions (`circular`) | 0 | 0 | 0 | 0 | 0 |
| Vacuous conditions (`vacuousCondition`) | 1 | 1 | 0 | 1 | 0 |
| Gaps (`gap`) | 2 | 0 | 2 | 2 | 0 |

Evidence: **proved**, proved in Lean (the kernel checks every quoted phrase in the official words and proves the conflict over a model of them); **reading**, a reading, confirmed by a second reading (or added by the second and confirmed by a third); not proved; **mechanical**, found by a program check; the kernel proves the textual half.

## Conflicting definitions

*One term given two meanings in overlapping scopes, with no rule of priority.*

None: no candidate meets the criteria once read against the words.

## Conflicting figures

*Two figures for one thing that disagree (two periods, amounts, fractions or penalties for the same act), nothing deciding which wins.*

### 1. CP, art. 226, IV, a)

> mediante concurso de 2 (dois) ou mais agentes

Art. 226 raises the penalty of the crimes against sexual dignity 'de quarta parte, se o crime é cometido com o concurso de 2 (duas) ou mais pessoas' (I) and 'de 1/3 (um terço) a 2/3 (dois terços)' if committed 'mediante concurso de 2 (dois) ou mais agentes' (IV, a, Lei nº 13.718/2018). Every such crime meets both, the fractions do not overlap, and nothing says which applies. Proved: no increase is both a quarter and between a third and two thirds (art226_disjoint).

- **kind:** `conflictingFigures`, shape `two figures`; **severity:** high
- **evidence:** proved (proved by BrPenal.Logic.art226_disjoint); Lean value `CP-X-82e99b96` in `BrPenal/Faults.lean`
- **origin:** law: the words are in Lei nº 13.718, de 2018 (gave the unit its words) (l13718.htm)
- **words written by:** Lei nº 13.718, de 2018

### 2. CP, art. 326 ⟷ CP, art. 337-J

> Devassar o sigilo de proposta de concorrência pública

Art. 337-J (Lei 14.133/2021) repeats this conduct word for word ("Devassar o sigilo de proposta ... ou proporcionar a terceiro o ensejo de devassá-lo") for a proposta apresentada em processo licitatório, and a concorrência pública is a processo licitatório. So every act under art. 326 is also an act under art. 337-J: here detenção de três meses a um ano e multa, there detenção de dois a três anos e multa. Art. 326 adds no agent, purpose or object that sets the case apart ("concorrência pública" is the 1940 name for the bidding that 337-J calls processo licitatório). Neither unit yields to the other, and both are printed in force.

- **kind:** `conflictingFigures`, shape `two figures`; **severity:** high
- **evidence:** reading; Lean value `CP-X-d5bb5a36` in `BrPenal/Faults.lean`
- **origin:** law: the words are in Decreto-Lei nº 2.848/1940 as published in the DOU (cp1940-original.html)
- **words written by:** Decreto-Lei nº 2.848, de 7 de dezembro de 1940 (original text)

### 3. CP, art. 335 ⟷ CP, art. 337-I

> Impedir, perturbar ou fraudar concorrência pública ou venda em hasta pública

Art. 337-I punishes "Impedir, perturbar ou fraudar a realização de qualquer ato de processo licitatório" with detenção de seis meses a três anos e multa. This caput punishes "Impedir, perturbar ou fraudar concorrência pública ... promovida pela administração" with detenção de seis meses a dois anos ou multa. The verbs are the same, and a concorrência pública held by the administration is a processo licitatório, so one act carries two penalties. Art. 335's extra "venda em hasta pública" makes it reach further; it does not set the bidding case apart. Both units are printed in force.

- **kind:** `conflictingFigures`, shape `two figures`; **severity:** high
- **evidence:** reading; Lean value `CP-X-160f6412` in `BrPenal/Faults.lean`
- **origin:** law: the words are in Decreto-Lei nº 2.848/1940 as published in the DOU (cp1940-original.html)
- **words written by:** Decreto-Lei nº 2.848, de 7 de dezembro de 1940 (original text)

### 4. CP, art. 335 ⟷ CP, art. 337-K

> afastar ou procurar afastar concorrente ou licitante, por meio de violência, grave ameaça, fraude ou oferecimento de vantagem

Art. 337-K repeats this conduct almost word for word ("Afastar ou tentar afastar licitante por meio de violência, grave ameaça, fraude ou oferecimento de vantagem de qualquer tipo") and punishes it with reclusão de três a cinco anos e multa, além da pena correspondente à violência. This caput punishes "afastar ou procurar afastar concorrente ou licitante" by the same means with detenção de seis meses a dois anos ou multa, além da pena correspondente à violência. Same act, two penalties, both printed in force.

- **kind:** `conflictingFigures`, shape `two figures`; **severity:** high
- **evidence:** reading; Lean value `CP-X-f1b29e08` in `BrPenal/Faults.lean`
- **origin:** law: the words are in Decreto-Lei nº 2.848/1940 as published in the DOU (cp1940-original.html)
- **words written by:** Decreto-Lei nº 2.848, de 7 de dezembro de 1940 (original text)

### 5. CP, art. 335, parágrafo único ⟷ CP, art. 337-K, parágrafo único

> se abstém de concorrer ou licitar, em razão da vantagem oferecida

Art. 337-K, parágrafo único ("Incorre na mesma pena quem se abstém ou desiste de licitar em razão de vantagem oferecida") describes the same conduct as this paragraph ("se abstém de concorrer ou licitar, em razão da vantagem oferecida"). There it takes reclusão de três a cinco anos e multa; here it takes art. 335's detenção de seis meses a dois anos ou multa. One act carries two penalties, and both units are printed in force.

- **kind:** `conflictingFigures`, shape `two figures`; **severity:** high
- **evidence:** reading; Lean value `CP-X-6f1e9c67` in `BrPenal/Faults.lean`
- **origin:** law: the words are in Decreto-Lei nº 2.848/1940 as published in the DOU (cp1940-original.html)
- **words written by:** Decreto-Lei nº 2.848, de 7 de dezembro de 1940 (original text)

### 6. Lei 1.521/1951, art. 2º, II ⟷ Lei 8.137/1990, art. 7º, I

> favorecer ou preferir comprador ou freguês em detrimento de outro

Mesma conduta que a Lei 8.137/1990, art. 7º, I: favorecer ou preferir comprador ou freguês, com a mesma ressalva dos sistemas de entrega ao consumo por intermédio de distribuidores ou revendedores; 'em detrimento de outro' (aqui) e 'sem justa causa' (lá) só explicitam o efeito e a ilicitude de toda preferência. Penas: aqui detenção de 6 meses a 2 anos e multa; lá detenção de 2 a 5 anos ou multa. Nenhuma cláusula decide qual se aplica.

- **kind:** `conflictingFigures`, shape `two figures`; **severity:** high
- **evidence:** reading; Lean value `L1521-X-bad5630b` in `BrPenal/Faults.lean`
- **origin:** law: the words are in Lei nº 1.521/1951 as published in the DOU (l1521-original.html)
- **words written by:** Lei nº 1.521, de 26 de dezembro de 1951 (original text)

### 7. Lei 1.521/1951, art. 2º, III ⟷ Lei 8.137/1990, art. 7º, II

> expor à venda ou vender mercadoria ou produto alimentício, cujo fabrico haja desatendido a determinações oficiais, quanto ao peso e composição;

Mesma conduta que a Lei 8.137/1990, art. 7º, II, na parte do peso e da composição: vender ou expor à venda mercadoria cujo peso ou composição desatende as regras oficiais ('cujo fabrico haja desatendido' diz como ficou irregular, não é objeto distinto; a Lei 8.137 só acrescenta outras hipóteses). Penas: aqui detenção de 6 meses a 2 anos e multa; lá detenção de 2 a 5 anos ou multa. Nenhuma cláusula decide qual se aplica.

- **kind:** `conflictingFigures`, shape `two figures`; **severity:** high
- **evidence:** reading; Lean value `L1521-X-0d287325` in `BrPenal/Faults.lean`
- **origin:** law: the words are in Lei nº 1.521/1951 as published in the DOU (l1521-original.html)
- **words written by:** Lei nº 1.521, de 26 de dezembro de 1951 (original text)

### 8. Lei 1.521/1951, art. 2º, V ⟷ Lei 8.137/1990, art. 7º, III

> misturar gêneros e mercadorias de espécies diferentes, expô-los à venda ou vendê-los, como puros;

A Lei 8.137/1990, art. 7º, III, tem as mesmas duas condutas quase com as mesmas palavras: misturar gêneros e mercadorias de espécies diferentes e vendê-los ou expô-los à venda como puros, e misturar os de qualidades desiguais para vendê-los pelo preço dos de mais alto custo. Penas: aqui detenção de 6 meses a 2 anos e multa; lá detenção de 2 a 5 anos ou multa. Nenhuma cláusula decide qual se aplica.

- **kind:** `conflictingFigures`, shape `two figures`; **severity:** high
- **evidence:** reading; Lean value `L1521-X-296362ad` in `BrPenal/Faults.lean`
- **origin:** law: the DOU text of 1951 (data/source2/l1521-original.html) reads "ministrar gêneros e mercadorias de espécies diferentes, expô-los à venda ou vendê-los como puros; misturar gêneros e mercadorias de qualidade desiguais para expô-los à venda ou vendê-los por preço marcado para os de mais alto custo", where the compilation prints "misturar" for the first verb; the second clause, which Lei nº 8.137/1990, art. 7º, III repeats, is in both, so the conflict is the law's
- **words written by:** Lei nº 1.521, de 26 de dezembro de 1951 (original text)

### 9. Lei 4.729/1965, art. 1º, I ⟷ Lei 8.137/1990, art. 2º, I

> prestar declaração falsa ou omitir, total ou parcialmente, informação que deva ser produzida a agentes das pessoas jurídicas de direito público interno

Mesma conduta que a Lei 8.137/1990, art. 2º, I: prestar declaração falsa ou omitir informação devida ao fisco, com a intenção de eximir-se, total ou parcialmente, do pagamento de tributo, sem exigir resultado. As penas diferem: aqui detenção de 6 meses a 2 anos e multa de 2 a 5 vezes o valor do tributo, e só multa de 10 vezes o tributo para o criminoso primário (§ 1º); lá detenção de 6 meses a 2 anos e multa em dias-multa (art. 8º da Lei 8.137: 10 a 360). Nenhuma das leis diz qual se aplica. (O art. 1º, I, da Lei 8.137 não entra: exige o resultado, suprimir ou reduzir tributo, e é especial.)

- **kind:** `conflictingFigures`, shape `two figures`; **severity:** high
- **evidence:** reading; Lean value `L4729-X-8db7e688` in `BrPenal/Faults.lean`
- **origin:** law: the words are in the compilation; the law's own page (no other source for this unit)
- **words written by:** Lei nº 4.729, de 14 de julho de 1965 (original text)

### 10. CP, art. 54

> fixada em quantidade inferior a 1 (um) ano

Restrictive penalties replace a custodial penalty 'fixada em quantidade inferior a 1 (um) ano' under art. 54, and one 'não superior a quatro anos' under art. 44, I. Lei nº 9.714/1998 raised the limit in art. 44 and left art. 54 as the 1984 reform wrote it, when the two agreed; both are printed in force and neither says which governs. Proved: for every penalty from one to four years, art. 44, I allows the substitution and art. 54 does not (art54_vs_art44).

- **kind:** `conflictingFigures`, shape `two figures`; **severity:** medium
- **evidence:** proved (proved by BrPenal.Logic.art54_vs_art44); Lean value `CP-X-7918c093` in `BrPenal/Faults.lean`
- **origin:** law: Lei nº 7.209/1984 (data/source2/l7209.htm) writes art. 54 with "fixada em quantidade inferior a um ano", which the compilation prints "inferior a 1 (um) ano"; Lei nº 9.714/1998 (data/source2/l9714.htm) raised art. 44, I to "não superior a quatro anos" and left art. 54 as it was: the two figures are the law's
- **words written by:** Lei nº 7.209, de 11.7.1984

### 11. CP, art. 60, § 2º

> não superior a 6 (seis) meses, pode ser substituída pela de multa

A custodial penalty may be replaced by a fine when 'não superior a 6 (seis) meses' under art. 60, § 2º, and 'igual ou inferior a um ano' under art. 44, § 2º. Lei nº 9.714/1998 wrote the second and left the first; both are printed in force. Proved: for every penalty above six months up to a year the two rules part (art60p2_vs_art44p2).

- **kind:** `conflictingFigures`, shape `two figures`; **severity:** medium
- **evidence:** proved (proved by BrPenal.Logic.art60p2_vs_art44p2); Lean value `CP-X-7c3a8fe6` in `BrPenal/Faults.lean`
- **origin:** law: Lei nº 7.209/1984 (data/source2/l7209.htm) writes art. 60, § 2º with "não superior a seis meses", which the compilation prints "6 (seis) meses"; Lei nº 9.714/1998 (data/source2/l9714.htm) wrote art. 44, § 2º ("igual ou inferior a um ano") and left art. 60, § 2º: the two figures are the law's
- **words written by:** Lei nº 7.209, de 11.7.1984

### 12. CP, art. 129, § 13, pena ⟷ CP, art. 129, § 2º, pena; CP, art. 129, § 3º, pena; CP, art. 129, § 10

> reclusão, de 2 (dois) a 5 (cinco) anos

Art. 129, § 13 punishes 'a lesão' committed against a woman for reasons of her sex with reclusão de 2 a 5 anos, and its words reach the grave forms: in the same article § 8º-A had to except § 3º-A from the same 'a lesão'. A lesão against a woman for those reasons that causes permanent incapacity (§ 2º, 2 to 8 years) or death (§ 3º, 4 to 12 years) falls under both, and the later paragraph carries the lower range. § 10 settles this overlap for the domestic-violence paragraph § 9 (same framing, same 2 to 5) by keeping §§ 1º to 3º and adding a third, but nothing settles it for § 13. As written, § 13 could cut a lesão seguida de morte to 2 to 5 years; doctrine reads § 13 as the qualified form of the lesão leve only, which the words do not say.

- **kind:** `conflictingFigures`, shape `two penalties`; **severity:** medium
- **evidence:** reading; Lean value `CP-G-e3393c18` in `BrPenal/Faults.lean`
- **origin:** law: the words are in Lei nº 14.994, de 2024 (gave the unit its words) (l14994.htm)
- **words written by:** Lei nº 14.994, de 2024

**Considered and rejected** (a reader flagged it; the next reading rejected it):

- CP:213 ⟷ CP:217-A: Violence or grave threat is an element art. 217-A does not require (a consented act with a 13-year-old is 217-A and not 213), so 217-A is not strictly special to 213 and the two only overlap; but one act meeting two crimes that each have an element the other lacks is concurso formal, and art. 70 applies 'a mais grave das penas cabíveis' (217-A's 10 to 18 years and fine, raised by 1/6 to 1/2, or cumulated for autonomous designs), so the text decides and the 6-to-10 range never governs the violent rape of a child. The Code's own structure points the same way: 213 § 1º stops its age band at 'maior de 14', and 217-A § 5º applies its penalties 'independentemente do consentimento da vítima', which is why doctrine reads 217-A as the special type and weighs the violence under art. 59.
- CP:213 p1 ⟷ CP:217-A p3: As for the caput: 213 § 1º (injury limb) and 217-A § 3º meet only in a violent rape of a child under 14 that causes serious injury, where each crime has an element the other lacks (violence; age), so art. 70 applies the graver penalty, 217-A § 3º's 12 to 24 years and fine. The age limb of 213 § 1º is meant for victims over 14; its 'ou' slip is already recorded (CP-X-6f0970a7).
- CP:213 p2 ⟷ CP:217-A p4: As for the caput: 213 § 2º and 217-A § 4º meet only in a violent rape of a child under 14 that causes death, where each crime has an element the other lacks (violence; age), so art. 70 applies the graver penalty, 217-A § 4º's 20 to 40 years and fine; the text decides.
- CP:215 ⟷ CP:217-A: Fraud or another means that impairs free will (215) and age under 14 (217-A) are each elements the other lacks, so deceiving a child into a sexual act is concurso formal and art. 70 applies the graver 217-A penalty; besides, 217-A § 5º ('independentemente do consentimento da vítima') and § 4º-A (absolute presumption of vulnerability) make a consent obtained by fraud irrelevant, which is why 217-A is read as the special type. Either way the 2-to-6 range never governs.
- CP:200 ⟷ CP:201: Violence against persons or things (200) and interruption of public works or a collective-interest service (201) are each elements the other lacks, so a violent stoppage that interrupts such a service is concurso formal: art. 70 applies the graver penalty (201's six months to two years and fine, raised by 1/6 to 1/2), and art. 200's 'além da pena correspondente à violência' adds the penalty for the violence itself. The text decides.
- CP:334 p1/III ⟷ CP:334-A p1/IV: The inciso's words do reach prohibited goods (334 § 1º III says only 'mercadoria de procedência estrangeira'; only the rubric and the caput's duty evasion confine art. 334 to permitted goods), so the objects are not disjoint by definition; but each inciso has an element the other lacks (foreign origin with clandestine or fraudulent entry; prohibition by Brazilian law, which 334-A § 1º IV requires of any goods, foreign or domestic), so selling smuggled prohibited goods is concurso formal and art. 70 applies the graver 334-A range of two to five years, the same result as reading 334-A as the special type for prohibited goods, as the mirrored incisos of Lei 13.008/2014 suggest.
- CP:334 p1/IV ⟷ CP:334-A p1/V: As for the previous finding: 334 § 1º IV ('mercadoria de procedência estrangeira, desacompanhada de documentação legal') literally reaches prohibited goods too, but foreign origin without papers and prohibition by Brazilian law are each elements the other lacks, so receiving prohibited foreign goods without papers is concurso formal and art. 70 applies the graver 334-A penalty of two to five years.
- CP:293 p1/III/b ⟷ CP:334 p1/III: A missing required tax stamp (293 § 1º III b) and foreign origin with clandestine entry (334 § 1º III) are each elements the other lacks, and the crimes guard different interests (fé pública; customs revenue), so selling smuggled goods without a required stamp is concurso formal and art. 70 applies the graver penalty, 293's two to eight years and fine. The equiparation clauses (293 § 5º, 334 § 2º) only widen each crime's commercial element and change nothing.
- CP:121 p2/pena ⟷ CP:121 p2-D/pena: Lei 15.358/2026 wrote no express word of priority over § 2º, but § 2º-D is a later special paragraph introduced by 'Se' and framed for every 'homicídio doloso' by a member (a term that takes in the qualified forms of § 2º, as 'Sendo doloso o homicídio' does in § 4º), and its range (20 to 40) lies above § 2º's (12 to 30) at both ends; it is the qualified form for its own case, a leftover § 2º motive aggravates under arts. 61-62 ('quando não constituem ou qualificam o crime'), and applying § 2º would let a second qualifier lower the member's range.
- CP:121-A pena ⟷ CP:121 p2/pena, CP:121 p2/I: Art. 121-A is a separate special type ('Matar mulher por razões da condição do sexo feminino' is 'matar alguém' plus a specialising element), written by the law that revoked the feminicide qualifier of art. 121 (§ 2º, VI and § 2º-A); its range (20 to 40) lies above § 2º's at both ends, and its § 2º, V brings art. 121, § 2º circumstances into the feminicide as increases, which shows the text puts a killing of a woman for reasons of her sex under 121-A with art. 121's qualifiers working inside it. Leaving inciso I out of § 2º, V means paga is not an increase of feminicide, not that it sends the case back to art. 121, § 2º.
- CP:148 p3/pena ⟷ CP:148 p1, CP:148 p1/IV, CP:148 p2/pena: No express word of priority from Lei 15.358/2026, but § 3º ('Se cometido por integrante...') is a later special paragraph framed for every sequestro by a member, and its range (12 to 20) lies wholly above §§ 1º (2 to 5) and 2º (2 to 8): the frame and the dominating range are the sign of a qualified form that displaces the older ones for its case, as with art. 121, § 2º-D.
- CP:155 p9 ⟷ CP:155 p4, CP:155 p4/IV, CP:155 p8: § 9º ('A pena é de ... se a subtração, para si ou para outrem, de coisa alheia móvel é cometida por integrante...') restates the caput's whole conduct, so it is framed for every furto by a member, and its 4 to 10 is at or above every other range in the article (§§ 4º and 8º: 2 to 8; §§ 4º-A to 7º and 10: the same 4 to 10). Lei 15.358/2026 wrote no express priority, but the later special paragraph with the dominating range is the sign; the older §§ 4º/5º-7º overlap the first reader mentions is of the same kind.
- CP:157 p4 ⟷ CP:157 p3/I: The waiver 'desprezadas as demais causas de aumento' does not name § 3º, I, but § 4º is the later special paragraph framed for every robbery whose violence or threat comes from a member, its range (triple the caput, 18 to 30) is at or above § 3º, I's (7 to 18) at every point, and the law gave a separate rule (§ 5º) only for death, the one § 3º case where § 4º's range starts below (§ 3º, II: 24 to 30). Read together, the text gives § 4º priority over § 3º, I; applying § 3º, I would let the grave injury lower the member's range.
- CP:114 I ⟷ CP:114 II: Read with arts. 109 and 110, which tie prescription to the penalty cominada before final judgment and to the penalty aplicada after it, the two incisos split by phase. Before sentence, a fine alternative to detention is only 'alternativa ... cominada' (II). After a sentence that applies the fine alone, II's only 'aplicada' branch ('cumulativamente aplicada') excludes it, and II's measure, the custodial penalty's period, has no applied custodial penalty to run from (art. 110), so I ('única ... aplicada') governs.

## Conflicting rules

*Two rules that cannot both be followed, nothing deciding which wins.*

### 13. CP, art. 337-P

> não poderá ser inferior a 2% (dois por cento) do valor do contrato

Art. 337-P orders the procurement crimes' fine to follow the Code's dias-multa method and never to fall below 2% of the contract. The method caps a fine at 360 dias-multa (art. 49) of at most five minimum wages (art. 49, § 1º), tripled at most (art. 60, § 1º): 5,400 minimum wages. For a contract above 270,000 minimum wages the 2% floor is above that cap, and no fine can meet both rules; nothing says which wins. Proved: art337P_floor_above_cap.

- **kind:** `contradiction`; **severity:** high
- **evidence:** proved (proved by BrPenal.Logic.art337P_floor_above_cap); Lean value `CP-X-6820b8e5` in `BrPenal/Faults.lean`
- **origin:** law: the words are in Lei nº 14.133, de 2021 (gave the unit its words) (l14133.htm)
- **words written by:** Lei nº 14.133, de 2021

### 14. CP, art. 186, III ⟷ CP, art. 186, I; CP, art. 186, IV

> ação penal pública incondicionada, nos crimes cometidos em desfavor de entidades de direito público

A crime of art. 184 caput (inciso I: queixa) or § 3º (inciso IV: representação) committed against a public-law entity, autarquia, empresa pública, sociedade de economia mista or public foundation also falls under this inciso (ação pública incondicionada). The incisos carry no saving clause and neither criterion contains the other (I and IV go by paragraph, III by victim), so the words give the same crime two incompatible modes of action and leave the priority of III to interpretation.

- **kind:** `contradiction`; **severity:** high
- **evidence:** reading; Lean value `CP-X-8fe23e79` in `BrPenal/Faults.lean`
- **origin:** law: the words are in Lei nº 10.695, de 2003 (gave the unit its words) (l10695.htm)
- **words written by:** Lei nº 10.695, de 1º.7.2003

## Circular definitions

*A definition that depends on itself, so its meaning cannot be settled.*

None: no candidate meets the criteria once read against the words.

## Vacuous conditions

*A rule, condition or exception that can never apply or never be met, or a restriction that every case meets.*

### 15. CP, art. 213, § 1º

> menor de 18 (dezoito) ou maior de 14 (catorze) anos

Rape (art. 213) carries 8 to 12 years instead of 6 to 10 'se a vítima é menor de 18 (dezoito) ou maior de 14 (catorze) anos'. Joined by 'ou', the two bounds cover every age, so as written the qualified penalty reaches every victim and the restriction restricts nothing; the Code means 'e' (between 14 and 18), as arts. 218-B, § 2º, I, 227, § 1º and 230, § 1º write the same band. Proved: every age meets the condition as written (asWritten_always), and a victim of 30 meets it as written and not as meant (readings_differ).

- **kind:** `vacuousCondition`, shape `always true`; **severity:** high
- **evidence:** proved (proved by BrPenal.Logic.asWritten_always); Lean value `CP-X-6f0970a7` in `BrPenal/Faults.lean`
- **origin:** law: the words are in Lei nº 12.015, de 2009 (gave the unit its words) (l12015.htm)
- **words written by:** Lei nº 12.015, de 2009

**Considered and rejected** (a reader flagged it; the next reading rejected it):

- L1521:2 IV: Possible after all: an outdated currency (already recorded as staleName L1521-C-2IV), not a vacuous condition, since in 1951 a bill could fall above or below Cr$ 15 and whether a bill today 'exceda de quinze cruzeiros' depends on the monetary-reform laws, facts outside the text that the SPEC excludes.

## Gaps

*A case the rule plainly means to cover that none of its branches reaches.*

### 16. CP, art. 83, I ⟷ CP, art. 83, II

> cumprida mais de um terço da pena se o condenado não for reincidente em crime doloso e tiver bons antecedentes

Inciso I sets the minimum time (more than 1/3) only for a convict who is not a recidivist in a crime doloso AND has good antecedents; inciso II (more than 1/2) only for a recidivist in a crime doloso. A non-recidivist with bad antecedents falls under neither, so the words set no minimum time for him, though art. 83 plainly means every convict to serve a fraction before parole (courts fill the gap, some with 1/3, some with 1/2).

- **kind:** `gap`; **severity:** high
- **evidence:** reading; Lean value `CP-X-ad420ba4` in `BrPenal/Faults.lean`
- **origin:** law: the words are in Lei nº 7.209, de 1984 (gave the unit its words) (l7209.htm)
- **words written by:** Lei nº 7.209, de 11.7.1984

### 17. Lei 9.613/1998, art. 4º-A, § 5º ⟷ Lei 9.613/1998, art. 4º-A, § 5º, I; Lei 9.613/1998, art. 4º-A, § 5º, II

> o valor do depósito, após o trânsito em julgado da sentença proferida na ação penal, será:

O § 5º destina o depósito após o trânsito em julgado de qualquer sentença da ação penal, mas os incisos só cobrem a condenatória (I) e a 'sentença absolutória extintiva de punibilidade' (II). A absolvição comum, sem extinção da punibilidade (p. ex. por falta de prova), não cai em nenhum dos dois, embora o parágrafo claramente queira devolver o valor ao réu absolvido; provável falta de 'ou' em 'absolutória [ou] extintiva de punibilidade'.

- **kind:** `gap`; **severity:** high
- **evidence:** reading; Lean value `L9613-X-d1a89917` in `BrPenal/Faults.lean`
- **origin:** law: the words are in Lei nº 12.683, de 2012 (gave the unit its words) (l12683.htm)
- **words written by:** Lei nº 12.683, de 2012

## Files

- `results/logical.csv`: the logic family, one row per fault (columns: `results/SCHEMA.md`).
- `results/faults.csv`, `results/faults.jsonl`: every fault of every family.
- `review/logic/`: the sweep: its specification (`SPEC.md`, `REVIEW.md`), the candidates (`input/`), the first reading (`out/`), the second (`review/`).
- `BrPenal/Faults.lean`: every fault as a Lean value; `faults_ok` proves each sits on the words it quotes and its evidence checks.
