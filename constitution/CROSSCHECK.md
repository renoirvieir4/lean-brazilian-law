# The Civil Code and the criminal laws, checked against the Constitution

Every unit in force of the Civil Code (Lei 10.406/2002) and of the criminal laws of [lean-brazilian-criminal-code](https://github.com/renoirvieir4/lean-brazilian-criminal-code) (the Criminal Code and ten laws on white-collar, financial and organized crime) read against the Federal Constitution of 1988, the ADCT and the amendments' own articles, for the faults Lexifina reported in US law ([blog](https://lexifina.com/blog/logical-errors-in-us-law), [lean-us-law](https://github.com/lexifina/lean-us-law)), with the same criteria and the same evidence standards. Vague wording is reported only where it is one of Lexifina's kinds (a circular or conflicting definition, a gap, a vacuous condition); a vague term alone is not a fault here.

## Constitutional priority in Lean

The Constitution builds independently. Each code checks the [constitutional requirements](BrConst/Guarantees.lean) during its own build. The separate [audit](audit/lake-manifest.json) checks both against this Constitution. To reproduce it run `sh tools/build-cross.sh`.

- The [civil proofs](https://github.com/renoirvieir4/lean-brazilian-civil-code/blob/e6421e32e1db0cc4ecd44eb7c2e8c9341d66b617/BrLaw/Compatibility.lean) cover the public property bar and the urban and rural possession routes.
- The [criminal proofs](https://github.com/renoirvieir4/lean-brazilian-criminal-code/blob/85b0afb6f126ca15de6232cb313bffa805129300/BrPenal/Compatibility.lean) cover selected limits on punishment, the age bar and ordinary prescription.
- The [priority proof](BrConst/Compatibility.lean) keeps only constitutional forces when resolved rules on the same issue conflict. [Examples and limits](CASES.md) explain how to select a comparison.

[Lean checks](BrCross/Review.lean) that every one of the 24 entries below reaches its code's `review` and `compatibility` queries. A matching finding prevents automatic approval. The findings preserve the distinction between a reading and a recorded court decision. Confirming that the words are printed does not settle their interpretation.

## How it was done

1. **Every unit read.** 2,622 code articles with a unit in force, in 26 batches, each read against the whole Constitution by a first reader (Claude Haiku 5.5), with the constitutional units that share the most words with each article printed beside it as hints and tools to read and search any other; a second reader (Claude Opus 5.5) judged every finding and read the batch again; a third, blind reading settled every finding the two did not share. A program checks every quote is copied from the unit it names.
2. **The criteria.** A conflict is two rules that cannot both be followed, nothing in either text deciding which wins. The Constitution prevails over the codes, and a provision of a law older than 5 October 1988 that conflicts with it was not received: that is doctrine's answer, not something either text says, so a conflict printed in force is a fault, as Lexifina counts a conflict that doctrine resolves by implicit repeal. A rule that carries out what the Constitution leaves to the law, a restriction the Constitution allows, and a question of the weight of principles (a balancing for a court) are not conflicts.
3. **Court decisions** on the codes were researched with sources: words the Supreme Court struck, or held not received, that the compilation still prints in force are faults (family outdated); decisions that impose a reading (interpretação conforme) or uphold the words are listed below and not counted.
4. **What the kernel settles.** Every citation of the Constitution in the codes lands on a unit in force, and every figure the codes share with the Constitution is the same number, read by the kernel from both texts (below). For each fault the kernel proves its words are printed in force where it says (`crossFaults_ok`).
5. **Origin.** Each fault's code words were looked up in the text as enacted, with each code's own check (law or compilation).

## Summary

| kind | Civil Code | criminal laws | proved | mechanical | reading | the law's | the compilation's |
|---|---|---|---|---|---|---|---|
| Conflicting rules (`contradiction`) | 6 | 4 | 0 | 0 | 10 | 10 | 0 |
| Conflicting figures (`conflictingFigures`) | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Conflicting definitions (`conflictingDefinition`) | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Circular definitions (`circular`) | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Vacuous conditions (`vacuousCondition`) | 0 | 1 | 0 | 0 | 1 | 1 | 0 |
| Gaps (`gap`) | 3 | 0 | 0 | 0 | 3 | 3 | 0 |
| Stale names (outdated) (`staleName`) | 0 | 2 | 0 | 0 | 2 | 2 | 0 |
| Held unconstitutional or not received (outdated) (`heldUnconstitutional`) | 3 | 5 | 0 | 8 | 0 | 8 | 0 |

**24** faults: 12 in the Civil Code, 12 in the criminal laws.

The readings: 2,622 articles read; the first reading reported 31 findings, of which the second confirmed 11 and rejected 20; the second added 5; the third reading, of every finding the two did not share, confirmed 6 and rejected 20.

## Conflicting rules

*Two rules that cannot both be followed, nothing in either text deciding which wins.*

### 1. CC, art. 1.249 ⟷ CF, art. 26, III; CF, art. 20, IV

> As ilhas que se formarem em correntes comuns ou particulares pertencem aos proprietários ribeirinhos fronteiros

> CF, art. 26, III: as ilhas fluviais e lacustres não pertencentes à União

> CF, art. 20, IV: as ilhas fluviais e lacustres nas zonas limítrofes com outros países

Art. 1.249 gives the islands that form in 'correntes comuns ou particulares' (the non-public watercourses of the 1934 Water Code) to the riparian owners in front of them. The Constitution includes among the States' property every fluvial and lake island not belonging to the União (art. 26, III, with no reservation for private owners, unlike art. 26, II) and gives the União the fluvial islands in border zones (art. 20, IV), while art. 26, I makes all surface flowing waters State property. The same island cannot belong both to a riparian owner and to a State or the União; the Constitution prevails, and the Civil Code of 2002 (newer law) is unconstitutional as to those islands.

- **kind:** `contradiction`, shape `two rules`; **severity:** high
- **evidence:** reading; cross reading, batch cc-09 (found by the first reading, confirmed by the second); Lean value `X-CC-1f1447e4` in `BrReview/Data.lean`
- **origin:** law: the unit's words are in the text as enacted in 2002 (DOU, Câmara transcription)

### 2. CC, art. 1.611 ⟷ CF, art. 227, § 6º

> não poderá residir no lar conjugal sem o consentimento do outro

> CF, art. 227, § 6º: Os filhos, havidos ou não da relação do casamento, ou por adoção, terão os mesmos direitos e qualificações

The code says a child born outside marriage whom one spouse has recognized may not live in the conjugal home without the other spouse's consent, while the same spouse's child born of an earlier marriage needs no such consent. Article 227, § 6 says children, whether or not born of the marriage relationship, have the same rights and qualifications, so where the other spouse refuses, the code and the Constitution cannot both be followed. The Constitution prevails, and as the Civil Code of 2002 is newer law, the provision is unconstitutional.

- **kind:** `contradiction`, shape `two rules`; **severity:** high
- **evidence:** reading; cross reading, batch cc-13 (found by the first reading, confirmed by the second); Lean value `X-CC-f95c721e` in `BrReview/Data.lean`
- **origin:** law: the unit's words are in the text as enacted in 2002 (DOU, Câmara transcription)

### 3. CC, art. 1.736, I ⟷ CF, art. 5º, I

> mulheres casadas

> CF, art. 5º, I: homens e mulheres são iguais em direitos e obrigações

Article 1.736, I of the Civil Code lets married women excuse themselves from tutela, a legal duty that married men cannot escape on that ground. Article 5, I of the Constitution says men and women are equal in rights and obligations 'nos termos desta Constituição', and the only sex-based exemption the Constitution makes from a public duty (art. 143, § 2, military service in peacetime) does not reach tutela. Both cannot be followed: the code exempts women, by sex, from an obligation the Constitution makes equal. The Constitution prevails, and since the Code of 2002 is newer than it, the provision is unconstitutional.

- **kind:** `contradiction`, shape `two rules`; **severity:** high
- **evidence:** reading; cross reading, batch cc-14 (found by the first reading, confirmed by the second); Lean value `X-CC-fe9698d2` in `BrReview/Data.lean`
- **origin:** law: the unit's words are in the text as enacted in 2002 (DOU, Câmara transcription)

### 4. CP, art. 201 ⟷ CF, art. 9º; CF, art. 9º, § 1º

> Participar de suspensão ou abandono coletivo de trabalho, provocando a interrupção de obra pública ou serviço de interesse coletivo

> CF, art. 9º: É assegurado o direito de greve, competindo aos trabalhadores decidir sobre a oportunidade de exercê-lo

> CF, art. 9º, § 1º: A lei definirá os serviços ou atividades essenciais

CP 201 punishes taking part in a collective stoppage of work that interrupts a public work or a service of collective interest with detenção of six months to two years. It requires no violence or abuse, so it reaches an ordinary strike. CF 9 guarantees the right to strike and leaves its timing and aims to the workers. It lets the law only define essential services and provide for the community's urgent needs (§ 1) and punish abuses (§ 2). A peaceful strike by, say, a contractor's employees on a public work is therefore guaranteed by the Constitution and a crime under the code, and the separate limits for public servants and the military (CF 37 VII, 142 § 3 IV) do not reach those workers. The Constitution prevails, and since the Penal Code of 1940 is older law, CP 201 was not received as to strikes that are not abusive.

- **kind:** `contradiction`, shape `two rules`; **severity:** high
- **evidence:** reading; cross reading, batch penal-04 (found by the first reading, confirmed by the second); Lean value `X-P-dabd2dcb` in `BrReview/Data.lean`
- **origin:** law: the words are in Decreto-Lei nº 2.848/1940 as published in the DOU (cp1940-original.html)

### 5. CC, art. 1.580, § 2º ⟷ CF, art. 226, § 6º

> no caso de comprovada separação de fato por mais de dois anos

> CF, art. 226, § 6º: O casamento civil pode ser dissolvido pelo divórcio

Article 1.580, § 2 of the Civil Code lets divorce be requested in the case of proven de facto separation for more than two years, and its caput lets a judicial separation be converted into divorce only a year after it; the code has no other route to divorce. Article 226, § 6 of the Constitution, as worded by EC 66/2010, says civil marriage can be dissolved by divorce, having struck out the prior separation and the periods it used to require, and leaves no condition to the law, so a spouse without two years of de facto separation cannot follow both. The Constitution prevails: the code's period copied the earlier text of § 6 and was not received by the amendment, which is later than the Code of 2002, and divorce is granted without it in practice.

- **kind:** `contradiction`, shape `two rules`; **severity:** medium
- **evidence:** reading; cross reading, batch cc-12 (found by the first reading, confirmed by the second); Lean value `X-CC-cbb5e3a9` in `BrReview/Data.lean`
- **origin:** law: the unit's words are in the text as enacted in 2002 (DOU, Câmara transcription)

### 6. CC, art. 108 ⟷ CF, art. 7º, IV

> trinta vezes o maior salário mínimo vigente no País

> CF, art. 7º, IV: sendo vedada sua vinculação para qualquer fim

CC 108 makes a public deed essential to transactions on real rights over immovables worth more than thirty times the minimum wage, so the reach of a legal requirement is pegged to the minimum wage and moves with every increase in it. CF 7, IV forbids linking the minimum wage to any purpose ('sendo vedada sua vinculação para qualquer fim'), and a threshold of validity is such a purpose, so the two cannot both be followed. The Constitution prevails and, the Code being of 2002, the link is unconstitutional; severity is medium because practice has applied the threshold since 2003 and the courts read the bar as one against indexing pay and obligations.

- **kind:** `contradiction`, shape `two rules`; **severity:** medium
- **evidence:** reading; cross reading, batch cc-01 (found by the first reading, confirmed by the second); Lean value `X-CC-e5fdb713` in `BrReview/Data.lean`
- **origin:** law: the unit's words are in the text as enacted in 2002 (DOU, Câmara transcription)

### 7. CC, art. 732 ⟷ CF, art. 178

> desde que não contrariem as disposições deste Código, os preceitos constantes da legislação especial e de tratados e convenções internacionais

> CF, art. 178: devendo, quanto à ordenação do transporte internacional, observar os acordos firmados pela União, atendido o princípio da reciprocidade

CC 732 applies treaties and conventions to transport contracts only so far as they do not contradict the Civil Code, while CF 178 requires the law ordering transport to observe, for international transport, the agreements the Union has signed. Where an international convention departs from the Code (for example, the Montreal Convention's limits on the carrier's liability), the two cannot both be followed. The Constitution prevails, and the Code's priority clause (a 2002 law) is unconstitutional as applied to international transport; medium, because the Supreme Court has read art. 178 to give the conventions priority (RE 636.331, Tema 210) and practice follows.

- **kind:** `contradiction`, shape `two rules`; **severity:** medium
- **evidence:** reading; cross reading, batch cc-05 (added by the second reading, confirmed by a third); Lean value `X-CC-975271e4` in `BrReview/Data.lean`
- **origin:** law: the unit's words are in the text as enacted in 2002 (DOU, Câmara transcription)

### 8. CP, art. 248 ⟷ CF, art. 5º, I; CF, art. 229; CF, art. 226, § 5º

> confiar a outrem sem ordem do pai, do tutor ou do curador

> CF, art. 5º, I: homens e mulheres são iguais em direitos e obrigações

> CF, art. 229: Os pais têm o dever de assistir, criar e educar os filhos menores

> CF, art. 226, § 5º: exercidos igualmente pelo homem e pela mulher

Article 248 punishes whoever entrusts a minor to another person 'sem ordem do pai, do tutor ou do curador', so the father's order takes the act outside the crime but the mother's does not. A mother who entrusts her own child, or anyone acting on her order, commits the crime as written. The Constitution makes men and women equal in rights and obligations (art. 5, I), gives the duty to raise and educate children to both parents (art. 229) and gives the rights and duties of a marriage equally to husband and wife (art. 226, § 5). It makes no exception for parental authority. The Constitution prevails, and this 1940 wording is not received insofar as it gives effect to the father's order alone. Doctrine reads 'pai' as either parent, so the conflict is settled in practice.

- **kind:** `contradiction`, shape `two rules`; **severity:** medium
- **evidence:** reading; cross reading, batch penal-05 (found by the first reading, confirmed by the second); Lean value `X-P-cefbb0c4` in `BrReview/Data.lean`
- **origin:** law: the words are in Decreto-Lei nº 2.848/1940 as published in the DOU (cp1940-original.html)

### 9. CP, art. 45, § 1º ⟷ CF, art. 7º, IV

> não inferior a 1 (um) salário mínimo nem superior a 360 (trezentos e sessenta) salários mínimos

> CF, art. 7º, IV: sendo vedada sua vinculação para qualquer fim

CP 45 § 1º, in the wording of Lei 9.714 of 25 November 1998, fixes the prestação pecuniária at no less than one and no more than 360 minimum wages, so the penalty's range is tied to the minimum wage. CF 7, IV forbids the minimum wage's 'vinculação para qualquer fim', and the Constitution itself calls values that follow the minimum wage 'vinculados ao salário-mínimo' (EC 103, art. 11 § 3º), so both cannot be followed. The Constitution prevails, and since the provision is newer than 5 October 1988 it is unconstitutional on this point. Severity is medium because courts read the ban as aimed only at the minimum wage's use as an economic indexer (SV 4), and practice applies the range.

- **kind:** `contradiction`, shape `two rules`; **severity:** medium
- **evidence:** reading; cross reading, batch penal-01 (found by the first reading, confirmed by the second); Lean value `X-P-2bf3d21a` in `BrReview/Data.lean`
- **origin:** law: the words are in Lei nº 9.714, de 1998 (gave the unit its words) (l9714.htm)

### 10. CP, art. 49, § 1º ⟷ CF, art. 7º, IV

> não podendo ser inferior a um trigésimo do maior salário mínimo mensal vigente ao tempo do fato

> CF, art. 7º, IV: sendo vedada sua vinculação para qualquer fim

CP 49 § 1º, from the 1984 reform, fixes the dia-multa at no less than one thirtieth and no more than five times the highest monthly minimum wage in force when the fact was committed, so the scale of penal fines is pegged to the minimum wage. CF 7, IV forbids the minimum wage's 'vinculação para qualquer fim', and the Constitution itself calls values that follow the minimum wage 'vinculados ao salário-mínimo' (EC 103, art. 11 § 3º), so both cannot be followed. The Constitution prevails, and the provision, older than 5 October 1988, is not received on this point. Severity is medium because courts read the ban as aimed only at indexation (SV 4) and practice applies the provision.

- **kind:** `contradiction`, shape `two rules`; **severity:** medium
- **evidence:** reading; cross reading, batch penal-01 (found by the first reading, confirmed by the second); Lean value `X-P-355920b3` in `BrReview/Data.lean`
- **origin:** law: the words are in Lei nº 7.209, de 1984 (gave the unit its words) (l7209.htm)

**Considered and rejected** (one reading reported it; the reading that settled it rejected it):

- CC, art. 883, parágrafo único ⟷ CF, art. 243, parágrafo único: rejected by the second and the third readings. Different cases, and a constitutional exception to a general code rule at most. CF 243, pu reaches only goods 'apreendido em decorrência do tráfico ilícito' (or of slave labour), that is, goods the State has seized and confiscates 'na forma da lei'. CC 883, pu decides, in the civil suit for repetition between giver and receiver, where 'o que se deu' for any illicit, immoral or forbidden end goes. A thing seized and confiscated under CF 243 is not what the civil judge disposes of. In the contrived overlap, the special constitutional destination for seized drug proceeds displaces the code's general one, which SPEC treats as a rule and its exception, not a fault. The same treatment is given to CC 1.422 against CF 5, XXVI.
- CC, art. 1.313 ⟷ CF, art. 5º, XI: rejected by the second and the third readings. CC 1.313 puts a duty on the owner or occupant ('é obrigado a tolerar') to let the neighbour in after prior notice. It does not authorize the neighbour to enter over the resident's refusal, and § 2 even lets the occupant bar entry once the things are handed back. CF 5, XI forbids entry 'sem consentimento do morador' save, among others, 'durante o dia, por determinação judicial'. Both can be followed: the resident consents as the code obliges him to, and if he refuses he breaches a civil duty and the neighbour's remedy is a court order, which is the Constitution's own exception. A duty to consent is not an entry without consent, and 'prédio'/'imóvel' is not necessarily a dwelling. Judged the same way as CC 1.470 (cc-11).
- CC, art. 1.470 ⟷ CF, art. 5º, XI: rejected by the second and the third readings. CC 1.470 lets the creditors of art. 1.467 'fazer efetivo o penhor, antes de recorrerem à autoridade judiciária', taking possession of the goods against a receipt. Its words say nothing about entering a dwelling. CF 5, XI forbids entering a house without the resident's consent; it does not forbid taking possession of goods. The permission has uses that involve no entry: luggage at the inn's own premises (art. 1.467, I, 'nas respectivas casas ou estabelecimentos' of the innkeeper), furniture as it is being carried out, and goods handed over. Where taking the goods would require entering a dwelling against the occupant's will, the creditor simply cannot use the permission in that way and must go to court. A permission that the Constitution limits in some of its uses is not two rules that cannot both be followed. Judged the same way as CC 1.313.
- CC, art. 1.422 ⟷ CF, art. 5º, XXVI: rejected by the second and the third readings. A general rule and a special constitutional exception. CC 1.422 gives every mortgage or pledge creditor the right to 'excutir a coisa hipotecada ou empenhada', with no mention of any class of asset. CF 5, XXVI carves out one class of property ('a pequena propriedade rural, assim definida em lei, desde que trabalhada pela família') and one class of debt ('débitos decorrentes de sua atividade produtiva'), and for those it bars penhora. The exception applies alongside the general right without the code having to repeat it, which SPEC lists as not a fault. Otherwise every general rule of execution (CC 391, 1.419, 1.473) would conflict with every constitutional immunity from penhora. Whether the immunity survives a mortgage the owner gave himself is a matter for holdings. Judged the same way as CC 883 against CF 243 and CP 138-140 against CF 53.
- CC, art. 1.523, II ⟷ CF, art. 5º, I, CF, art. 226, § 5º: rejected by the second and the third readings. Different cases, not a difference of treatment between equal persons. CC 1.523, II is keyed to a possible pregnancy by the former husband: it reaches the widow and the woman whose marriage was void or annulled, for ten months, the span tied to the 300-day presumption of art. 1.597, II and the conflict rule of art. 1.598. The pu lifts it as soon as she proves 'nascimento de filho, ou inexistência de gravidez'. A widower cannot carry the former spouse's child, so he is outside the case the rule governs. CF 5, I says men and women are equal 'nos termos desta Constituição', and the Constitution itself treats pregnancy as a case of its own (art. 7, XVIII; art. 201, II). CF 226, § 5 speaks of rights within the conjugal society, not of a marriage not yet contracted. Whether a ten-month wait is still proportionate now that paternity can be tested is a balancing for a court. Moreover, a causa suspensiva does not bar the marriage, which if contracted is valid under the separation regime (art. 1.641, I).
- CC, art. 1.867 ⟷ CF, art. 5º: rejected by the second and the third readings. No constitutional rule's words speak to the forms of testament open to a blind testator. The only target, CF 5 caput ('sem distinção de qualquer natureza'), is the general equality clause. Read as a rule it would condemn every legal classification, so whether this one is justified is a weighing of the equality principle. The claim itself argues necessity and proportionality: it grants that the double reading aloud is a real safeguard and says the exclusion 'is not needed'. The disability units it cites (CF 37, VIII; 203, V; 208, III) grant job quotas, a benefit and special education and say nothing about testaments. The rule sets a form for a different factual case, a testator who cannot read what he would sign, and CC 1.872 applies the same test to everyone who cannot read.
- CP, art. 22 ⟷ CF, art. 5º, XLIII: rejected by the second and the third readings. CF 5, XLIII names who answers for torture, drug trafficking, terrorism and heinous crimes ('os mandantes, os executores e os que, podendo evitá-los, se omitirem'): it says who can be liable, not that the general conditions of culpability are withdrawn. CP 22 is such a condition. The executor under irresistible coercion, or in strict obedience to an order that is not manifestly illegal, is not culpable, and the one who coerced or ordered, himself a 'mandante', is punished. The Constitution's own words show that 'respondendo ... os executores' does not override culpability: CF 228 makes executors under eighteen 'penalmente inimputáveis', and the omitter answers only 'podendo evitá-los'. Both texts can be followed. On the claim's reading, CP 21, 26 and 28, § 1 would fall too, for the same crimes.
- CP, art. 92, § 2º, III ⟷ CF, art. 55, § 2º, CF, art. 55, VI: rejected by the second and the third readings. Judged together with L12850:2, § 6 (penal-09), and the same way. CF 55, § 2 is a special procedure the Constitution lays over one class of mandates (Deputados and Senadores, and through CF 27, § 1 and 32, § 3 state and district deputies). The code's rule ('automáticos os efeitos dos incisos I e II do caput') covers every 'mandato eletivo' (mayors, councillors, governors) and every office, and it governs all of them in full. For the members of a House, the Constitution's own special rule applies in its place. That is a constitutional exception to a general code rule, the same structure as CF 53 against CP 138-140 and CF 5, XXVI against CC 1.422, which SPEC lists as not a fault. Apart from that, the Constitution's own words give the same conviction a second route in which the loss follows without a vote: CF 15, III suspends political rights on every final conviction, and CF 55, IV with § 3 has the Mesa only declare the loss. Whether VI/§ 2 or IV/§ 3 governs a convicted member is a question inside the Constitution, which the Supreme Court has answered both ways (AP 470; AP 565). It is not two rules that cannot both be followed. Facts checked: CP 92, I is the wording of Lei 9.268/1996 and § 2, III of Lei 14.994/2024, so the first reading's 'not received' for a 1940 text is wrong in any case.
- CP, art. 138 ⟷ CF, art. 53, CF, art. 29, VIII, CF, art. 27, § 1º: rejected by the second and the third readings. CP 138 caput is the general rule ('Caluniar alguém'). CF 53 caput is a personal immunity that the Constitution itself carves out of civil and penal liability ('são invioláveis, civil e penalmente, por quaisquer de suas opiniões, palavras e votos'), extended to state deputies by CF 27, § 1 and given to councillors, within limits, by CF 29, VIII. That is a constitutional exception to a general code rule, which SPEC lists as not a fault. The constitutional words themselves say which wins for the protected speaker, and the crime stands in full for everyone else and for words outside the immunity. CF 53 shields the speaker from liability; it does not guarantee false imputation as conduct, so this is not a crime for conduct the Constitution guarantees. Whether a given speech is covered is a question of fact and holdings. Judged the same way as CP 139, CP 140, CC 1.422 and CP 92/L12850.
- CP, art. 139 ⟷ CF, art. 53, CF, art. 29, VIII, CF, art. 27, § 1º: rejected by the second and the third readings. Same as CP 138. CP 139 caput ('Difamar alguém') is the general rule. The parliamentary inviolability of CF 53 (with CF 27, § 1 and CF 29, VIII) is a constitutional exception to it that applies alongside, without the code having to repeat it. It shields the speaker from liability; it does not guarantee defamation as conduct. A rule and its exception is not a fault under SPEC.
- CP, art. 140 ⟷ CF, art. 53, CF, art. 29, VIII, CF, art. 27, § 1º: rejected by the second and the third readings. Same as CP 138. CP 140 caput ('Injuriar alguém') is the general rule. The parliamentary inviolability of CF 53 (with CF 27, § 1 and CF 29, VIII) is a constitutional exception to it that applies alongside, without the code having to repeat it. It shields the speaker from liability; it does not guarantee insult as conduct. A rule and its exception is not a fault under SPEC.
- CP, art. 244, pena ⟷ CF, art. 7º, IV: rejected by the second and the third readings. The objection's facts check out against the sources. The corpus notes the pena line as 'Redação dada pela Lei nº 5.478, de 1968'. Lei 10.741/2003 (data/source2/l10741.htm) rewrote only the caput of art. 244 and printed dots for the rest. Lei 7.209/1984, art. 2 (data/source2/l7209.htm) says: 'São canceladas, na Parte Especial do Código Penal [...] quaisquer referências a valores de multas, substituindo-se a expressão multa de por multa'. So the amount 'de uma a dez vezes o maior salário mínimo' was cancelled four years before the Constitution, and the fine is set in dias-multa. The compilation's printing it is the code's own slip, which the penal project already curates for the cancelled réis amounts (e.g. CP-C-129p5, CP-C-153). The clash with CF 7, IV is with a leftover of the code's text, not with law in force, and the claim's 'not received in 1988' is false history.
- CP, art. 284, II ⟷ CF, art. 5º, VI: rejected by the second and the third readings. CP 284 punishes 'Exercer o curandeirismo', and II only names its means ('usando gestos, palavras ou qualquer outro meio'). Neither text puts religious worship inside curandeirismo. CF 5, VI guarantees 'o livre exercício dos cultos religiosos', not healing by gestures or words. A clash appears only once a particular rite is characterised as curandeirismo and religious freedom is weighed against public health. That characterisation of facts and that balancing are for a court, not two rules whose words cannot both be followed. A crime of general application that may touch conduct done during a cult is not a crime for conduct the Constitution expressly guarantees.
- CP, art. 359-L ⟷ CF, art. 5º, XLIV: rejected by the second and the third readings. The site's words ('Tentar, com emprego de violência ou grave ameaça, abolir o Estado Democrático de Direito', with reclusão de 4 a 8 anos) say nothing about prescription or bail. They carry out CF 5, XLIV's command that armed action against the constitutional order be a crime. The only rule that could clash with 'imprescritível' is the general prescription regime of CP 109, another unit, which the claim itself concedes. Even there, CF 5, XLIV carves one class of conduct (the action of armed groups) out of the general rule that crimes prescribe. That is a constitutional exception to a general code rule, which applies directly and is not a fault under SPEC.
- CP, art. 359-M ⟷ CF, art. 5º, XLIV: rejected by the second and the third readings. Same as CP 359-L. The site defines a crime and its penalty ('Tentar depor, por meio de violência ou grave ameaça, o governo legitimamente constituído', reclusão de 4 a 12 anos) and says nothing about prescription. The sixteen-year term relied on is CP 109, II, another unit. CF 5, XLIV's imprescriptibility of the action of armed groups is a constitutional exception laid over that general rule, not a conflict with the site's words.
- Lei 9.613/1998, art. 4º, § 3º ⟷ CF, art. 5º, LV: rejected by the second and the third readings. CF 5, LV assures 'o contraditório e ampla defesa, com os meios e recursos a ela inerentes'. Its words say nothing about requests to release restrained property or about personal appearance, and they leave open which means are inherent to the defence. Lei 9.613, art. 4, § 3 sets a procedural condition on one incidental request, a condition within the accused's power to meet, and it keeps the conservation of the assets. It does not touch the defence against the accusation. That the condition takes away a means 'inherent' to the defence is a judgment of weight (proportionality), not two rules that cannot both be followed. Nor do the words break CF 5, XXXV (no exclusion from judicial review) or LIV (deprivation of goods with due process, which the law supplies).
- Lei 12.850/2013, art. 2º, § 6º ⟷ CF, art. 55, VI, CF, art. 55, § 2º, CF, art. 27, § 1º: confirmed by the first two readings; rejected by a third reading held to the same question as another batch. Judged together with CP 92, § 2, III (penal-02), and the same way. CF 55, § 2 is a special procedure the Constitution lays over one class of mandates (Deputados and Senadores, and through CF 27, § 1 and 32, § 3 state and district deputies). The code's rule ('acarretará ao funcionário público a perda do cargo, função, emprego ou mandato eletivo') covers every 'mandato eletivo' (mayors, councillors, governors) and every office, and it governs all of them in full. For the members of a House, the Constitution's own special rule applies in its place. That is a constitutional exception to a general code rule, the same structure as CF 53 against CP 138-140 and CF 5, XXVI against CC 1.422, which SPEC lists as not a fault. Apart from that, the Constitution's own words give the same conviction a second route in which the loss follows without a vote: CF 15, III suspends political rights on every final conviction, and CF 55, IV with § 3 has the Mesa only declare the loss. Whether VI/§ 2 or IV/§ 3 governs a convicted member is a question inside the Constitution, which the Supreme Court has answered both ways (AP 470; AP 565). It is not two rules that cannot both be followed. The interdiction in the same paragraph covers only 'função ou cargo público' and raises no separate question.
- Lei 1.521/1951, art. 30 ⟷ CF, art. 5º, LVII: rejected by the second and the third readings. CF 5, LVII says when a person may be 'considerado culpado'. Its words say nothing about the effect of an appeal or about provisional execution. L1521:30 sets the effect of an appeal from the jury 'em qualquer caso', acquittals included, where it favours the accused. Whether an appeal without suspensive effect against a conviction treats the defendant as guilty is a question of how far the principle reaches, and it is weighed against the Constitution's own 'soberania dos veredictos' (CF 5, XXXVIII, c) and the arrest by judicial order of CF 5, LXI. The Supreme Court has answered it both ways (HC 126.292; ADCs 43, 44, 54; RE 1.235.340, Tema 1068). That is balancing and holdings, not words that cannot both be followed.
- Lei 12.846/2013, art. 4º, § 1º ⟷ CF, art. 5º, XLV, CF, art. 5º, XLVI, c): rejected by the second and the third readings. CF 5, XLV ('nenhuma pena passará da pessoa do condenado') and XLVI ('a lei regulará a individualização da pena ... c) multa') sit among the criminal guarantees and speak of the criminal penalty. Lei 12.846 governs 'responsabilização objetiva administrativa e civil' (arts. 1 and 2). The multa that art. 4, § 1 passes to the successor is the art. 6, I sanction, imposed 'Na esfera administrativa'. The Constitution keeps the spheres apart (CF 5, XLVI-A, f; 37, § 4; 225, § 3). Carrying XLV's intranscendence over to administrative sanctions is a doctrine of weight, not the words, and the claim itself left that point open. In a merger or incorporation the sanctioned company ceases to exist and the successor takes its obligations, capped at the patrimony transferred.

## Conflicting figures

*The code and the Constitution set different figures for the same thing.*

None: no candidate meets the criteria once read against the words.

## Conflicting definitions

*One term given two meanings in overlapping scopes, with no rule of priority.*

None: no candidate meets the criteria once read against the words.

## Circular definitions

*A definition that depends on itself, so its meaning cannot be settled.*

None: no candidate meets the criteria once read against the words.

## Vacuous conditions

*A condition or exception the Constitution makes impossible to meet, or always true.*

### 11. Lei 1.521/1951, art. 10, § 1º ⟷ CF, art. 129, I

> processo iniciado por portaria

> CF, art. 129, I: promover, privativamente, a ação penal pública

Lei 1.521, art. 10, § 1 sets a ten-day limit for police acts, 'inquérito ou processo iniciado por portaria', assuming that a criminal process for contravenções and crimes against the economia popular can begin with a police portaria (the old procedimento judicialiforme). CF 129, I gives the Ministério Público the private power to bring the public criminal action, so no such process can begin by portaria and that branch never applies. The Constitution prevails and, Lei 1.521 being older than 1988, the branch was not received; the inquérito branch still applies, so the severity is low.

- **kind:** `vacuousCondition`, shape `never applies`; **severity:** low
- **evidence:** reading; cross reading, batch penal-10 (added by the second reading, confirmed by a third); Lean value `X-P-7e68232d` in `BrReview/Data.lean`
- **origin:** law: the words are in Lei nº 1.521/1951 as published in the DOU (l1521-original.html)

## Gaps

*A case the code rule plainly means to cover that none of its branches reaches, read with the Constitution.*

### 12. CC, art. 1.237 ⟷ CF, art. 32

> pertencerá o remanescente ao Município em cuja circunscrição se deparou o objeto perdido

> CF, art. 32: O Distrito Federal, vedada sua divisão em Municípios

CC 1.237 gives what remains of the auction price of an unclaimed lost thing to the Município where it was found, but CF 32 forbids dividing the Distrito Federal into Municípios. A thing found in the DF therefore falls under no branch, although the rule plainly means to cover every lost thing (the code names the DF beside the Município in arts. 1.276 and 1.822). The Constitution's structure stands, and the rule has to be read to give the remnant to the DF, which holds the municipal competences under CF 32, § 1; low, because analogy fills it.

- **kind:** `gap`, shape `case covered by no branch`; **severity:** low
- **evidence:** reading; cross reading, batch cc-09 (added by the second reading, confirmed by a third); Lean value `X-CC-e8d697fb` in `BrReview/Data.lean`
- **origin:** law: the unit's words are in the text as enacted in 2002 (DOU, Câmara transcription)

### 13. CC, art. 1.597, II ⟷ CF, art. 226, § 6º

> por morte, separação judicial, nulidade e anulação do casamento

> CF, art. 226, § 6º: O casamento civil pode ser dissolvido pelo divórcio

CC 1.597, II presumes that children born within 300 days after the end of the conjugal society were conceived in the marriage, but lists only death, judicial separation, nullity and annulment as the ways it ends. When the code was written, divorce required a prior judicial separation or two years apart; since EC 66/2010, CF 226, § 6 lets a marriage be dissolved by divorce with no prior separation. A child conceived in the marriage and born within 300 days after such a divorce therefore falls under no branch, although the presumption plainly exists for that case. The Constitution's divorce rule stands, and the presumption has to be read to reach divorce; low, because analogy fills it.

- **kind:** `gap`, shape `case covered by no branch`; **severity:** low
- **evidence:** reading; cross reading, batch cc-12 (found by the first reading, rejected by the second, confirmed by a third); Lean value `X-CC-070f5a52` in `BrReview/Data.lean`
- **origin:** law: the unit's words are in the text as enacted in 2002 (DOU, Câmara transcription)

### 14. CC, art. 198, II ⟷ CF, art. 18; CF, art. 32

> em serviço público da União, dos Estados ou dos Municípios

> CF, art. 18: compreende a União, os Estados, o Distrito Federal e os Municípios

> CF, art. 32: O Distrito Federal, vedada sua divisão em Municípios

CC 198, II stops prescription from running against those absent from the country on public service of the União, the Estados or the Municípios. CF 18 makes the Distrito Federal a fourth autonomous entity of the federation, and CF 32 forbids dividing it into Municípios, so it is neither a State nor a Município, and a DF servant abroad on DF service falls outside every term of the list, although the rule's purpose plainly reaches him. The Constitution does not itself require the suspension, so this is a gap rather than a contradiction. It is filled by analogy, and the code itself names the DF separately in CC 41, II, so the severity is low.

- **kind:** `gap`, shape `case covered by no branch`; **severity:** low
- **evidence:** reading; cross reading, batch cc-02 (found by the first reading, confirmed by the second); Lean value `X-CC-e7147dd5` in `BrReview/Data.lean`
- **origin:** law: the unit's words are in the text as enacted in 2002 (DOU, Câmara transcription)

**Considered and rejected** (one reading reported it; the reading that settled it rejected it):

- CP, art. 348, § 2º ⟷ CF, art. 226, § 3º: rejected by the second and the third readings. CF 226, § 3 recognises the união estável as an entidade familiar 'para efeito da proteção do Estado' and asks the law to facilitate 'sua conversão em casamento'. It does not make the companheiro a cônjuge, and CF 201, V, by naming 'cônjuge ou companheiro' separately, shows that the Constitution's words keep them distinct. CP 348, § 2 picks a closed list of exempt relatives (it leaves out in-laws, uncles and step-relatives too), so the companheiro is outside the rule's terms rather than a case it plainly means to cover. The Constitution has not changed what 'cônjuge' means. Extending the exemption is an analogy drawn from the weight of family protection, for courts. This differs from CC 1.597, II, whose own frame ('dissolução da sociedade conjugal') covers divorce and whose list a constitutional amendment outran.

## Stale names (outdated)

*The code names a body or institution the Constitution abolished or renamed.*

### 15. CP, art. 181, II ⟷ CF, art. 227, § 6º

> seja o parentesco legítimo ou ilegítimo

> CF, art. 227, § 6º: terão os mesmos direitos e qualificações, proibidas quaisquer designações discriminatórias relativas à filiação

CP 181, II still describes kinship as 'legítimo ou ilegítimo', a classification of filiation by legitimacy. CF 227, § 6 gives all children the same rights and qualifications and forbids any discriminatory designation relating to filiation, which abolished that category in 1988. The Constitution prevails and the 1940 designation was not received. The rule's meaning is unaffected, since it reaches every ascendant and descendant, so the severity is low.

- **kind:** `staleName`, shape `abolished name`; **severity:** low
- **evidence:** reading; cross reading, batch penal-04 (added by the second reading, confirmed by a third); Lean value `X-P-60dcd0cc` in `BrReview/Data.lean`
- **origin:** law: the words are in Decreto-Lei nº 2.848/1940 as published in the DOU (cp1940-original.html)

### 16. CP, art. 182, II ⟷ CF, art. 227, § 6º

> de irmão, legítimo ou ilegítimo

> CF, art. 227, § 6º: terão os mesmos direitos e qualificações, proibidas quaisquer designações discriminatórias relativas à filiação

CP 182, II still qualifies the sibling as 'legítimo ou ilegítimo', a designation of filiation by legitimacy. CF 227, § 6 gives all children the same rights and qualifications and forbids any discriminatory designation relating to filiation, so the Constitution prevails and the 1940 designation was not received. The rule still reaches every sibling, so its meaning is clear and the severity is low.

- **kind:** `staleName`, shape `abolished name`; **severity:** low
- **evidence:** reading; cross reading, batch penal-04 (added by the second reading, confirmed by a third); Lean value `X-P-9aba0874` in `BrReview/Data.lean`
- **origin:** law: the words are in Decreto-Lei nº 2.848/1940 as published in the DOU (cp1940-original.html)

## Held unconstitutional or not received (outdated)

*The Supreme Court struck the words, or held them not received by the Constitution, and the compilation still prints them in force.*

### 17. CC, art. 1.572 ⟷ RE 1.167.478 (Tema 1053)

> Qualquer dos cônjuges poderá propor a ação de separação judicial

The thesis says separação judicial no longer exists as an autonomous institution after EC 66/2010, so the action this caput creates is gone. The thesis names the institution, not this article number.

- **kind:** `heldUnconstitutional`, shape `notReceived`; **severity:** high
- **evidence:** mechanical; court holdings (RE 1.167.478 (Tema 1053); https://juris.damasio.com.br/temas/stf/1053, https://www.migalhas.com.br/quentes/396622/stf-separacao-judicial-nao-e-requisito-para-o-divorcio-veja-tese); Lean value `X-CC-H-b96e11` in `BrReview/Data.lean`
- **origin:** law: the unit's words are in the text as enacted in 2002 (DOU, Câmara transcription)

### 18. CC, art. 1.574 ⟷ RE 1.167.478 (Tema 1053)

> Dar-se-á a separação judicial por mútuo consentimento dos cônjuges se forem casados por mais de um ano

The thesis says separação judicial no longer exists as an autonomous institution after EC 66/2010, so separation by mutual consent after one year of marriage is gone. The thesis names the institution, not this article number.

- **kind:** `heldUnconstitutional`, shape `notReceived`; **severity:** high
- **evidence:** mechanical; court holdings (RE 1.167.478 (Tema 1053); https://juris.damasio.com.br/temas/stf/1053, https://www.migalhas.com.br/quentes/396622/stf-separacao-judicial-nao-e-requisito-para-o-divorcio-veja-tese); Lean value `X-CC-H-070220` in `BrReview/Data.lean`
- **origin:** law: the unit's words are in the text as enacted in 2002 (DOU, Câmara transcription)

### 19. CC, art. 1.790 ⟷ RE 878.694 (Tema 809) and RE 646.721 (Tema 498)

> A companheira ou o companheiro participará da sucessão do outro, quanto aos bens adquiridos onerosamente na vigência da união estável, nas condições seguintes:

The separate succession rules for a companion in art. 1.790 were declared unconstitutional; companions inherit under art. 1.829 like spouses. Planalto prints only a "Vide" note and keeps the caput and incisos I to IV in force.

- **kind:** `heldUnconstitutional`, shape `struck`; **severity:** high
- **evidence:** mechanical; court holdings (RE 878.694 (Tema 809) and RE 646.721 (Tema 498); https://juris.damasio.com.br/temas/stf/809, https://juris.damasio.com.br/temas/stf/498); Lean value `X-CC-H-206400` in `BrReview/Data.lean`
- **origin:** law: the unit's words are in the text as enacted in 2002 (DOU, Câmara transcription)

### 20. CP, art. 112, I ⟷ ARE 848.107 (Tema 788)

> para a acusação

The Court held the words "para a acusação" in art. 112, I not received by the Constitution: the time limit for enforcing the sentence runs only from the final judgment for both parties. Planalto still prints the words without a note.

- **kind:** `heldUnconstitutional`, shape `notReceived`; **severity:** high
- **evidence:** mechanical; court holdings (ARE 848.107 (Tema 788); https://informativos.trilhante.com.br/principais-julgados/direito-penal-2023/stf-are-848107-df, https://juris.damasio.com.br/temas/stf/788); Lean value `X-P-H-d12e19` in `BrReview/Data.lean`
- **origin:** law: the words are in Lei nº 7.209, de 1984 (gave the unit its words) (l7209.htm)

### 21. CP, art. 181 ⟷ ADPF 1.185 and ADPF 1.241

> É isento de pena quem comete qualquer dos crimes previstos neste título, em prejuízo:

The whole of art. 181 (exemption from punishment for property crimes against a spouse or relative) was held not received, with effect only from the end of the judgment (merits 12 Nov 2026, modulation concluded 18 Nov 2026, DOU 24 Nov 2026). Planalto still prints the article in force; incisos I and II fall with the caput.

- **kind:** `heldUnconstitutional`, shape `notReceived`; **severity:** high
- **evidence:** mechanical; court holdings (ADPF 1.185 and ADPF 1.241; https://legis.senado.leg.br/norma/44460170, https://legis.senado.leg.br/norma/44460132); Lean value `X-P-H-e5476d` in `BrReview/Data.lean`
- **origin:** law: the words are in Decreto-Lei nº 2.848/1940 as published in the DOU (cp1940-original.html)

### 22. CP, art. 182 ⟷ ADPF 1.185 and ADPF 1.241

> Somente se procede mediante representação, se o crime previsto neste título é cometido em prejuízo:

Art. 182 (prosecution only on the victim's request for property crimes against a separated spouse, sibling, uncle or nephew) was held not received by extension (arrastamento) of the ruling on art. 181, with effect only from the end of the judgment. Planalto still prints it in force; incisos I to III fall with the caput.

- **kind:** `heldUnconstitutional`, shape `notReceived`; **severity:** high
- **evidence:** mechanical; court holdings (ADPF 1.185 and ADPF 1.241; https://legis.senado.leg.br/norma/44460170, https://legis.senado.leg.br/norma/44460132); Lean value `X-P-H-89bafc` in `BrReview/Data.lean`
- **origin:** law: the words are in Decreto-Lei nº 2.848/1940 as published in the DOU (cp1940-original.html)

### 23. CP, art. 273, § 1º-B, I ⟷ RE 979.962 (Tema 1003)

> sem registro, quando exigível, no órgão de vigilância sanitária competente

Struck without reduction of text: the penalty of 10 to 15 years may not be applied to the case in § 1º-B, I (product without registration); the original penalty of 1 to 3 years applies instead. The thesis was widened to all the verbs of § 1º-B, I on embargos de declaração (virtual session 2 to 12 June 2023).

- **kind:** `heldUnconstitutional`, shape `struck`; **severity:** high
- **evidence:** mechanical; court holdings (RE 979.962 (Tema 1003); https://informativos.trilhante.com.br/temas-stf/tema-1003-stf, https://informativos.trilhante.com.br/principais-julgados/direito-penal-2021/stf-re-979962-rs); Lean value `X-P-H-6e98bb` in `BrReview/Data.lean`
- **origin:** law: the words are in Lei nº 9.677, de 1998 (gave the unit its words) (l9677.htm)

### 24. Lei 9.613/1998, art. 17-D ⟷ ADI 4.911

> Em caso de indiciamento de servidor público, este será afastado, sem prejuízo de remuneração e demais direitos previstos em lei, até que o juiz competente autorize, em decisão fundamentada, o seu retorno.

The automatic removal from office of a public servant who is formally accused of money laundering was declared unconstitutional in full. Planalto prints only a "Vide ADIN 4911" note beside a text shown in force.

- **kind:** `heldUnconstitutional`, shape `struck`; **severity:** high
- **evidence:** mechanical; court holdings (ADI 4.911; https://legis.senado.leg.br/norma/32953490, https://www.migalhas.com.br/quentes/336732/stf-julga-inconstitucional-afastamento-automatico-de-servidor-investigado-na-lei-de-lavagem); Lean value `X-P-H-91bb6b` in `BrReview/Data.lean`
- **origin:** law: the words are in Lei nº 12.683, de 2012 (gave the unit its words) (l12683.htm)

## What the kernel proves agrees

Figures the codes share with the Constitution, each read by the kernel from both texts (`BrCross/Figures.lean`):

| theorem | the code | the Constitution | figure |
|---|---|---|---|
| `usucapiao_urbana_area`, `usucapiao_urbana_prazo` | CC, art. 1.240 | CF, art. 183 | 250 m², 5 years |
| `usucapiao_rural_area`, `usucapiao_rural_prazo` | CC, art. 1.239 | CF, art. 191 | 50 hectares, 5 years |
| `inimputabilidade_idade` | CP, art. 27 | CF, art. 228 | 18 years |
| `emancipacao_emprego_idade` | CC, art. 5º, parágrafo único, V | CF, art. 7º, XXXIII | 16 years |

The codes cite the Constitution five times, all in the criminal laws (the Civil Code cites it nowhere): CP, art. 121, § 2º, VII, a and b, and art. 129, § 12, I, a and b (arts. 142, 144, 131 and 132), and Lei 8.137/1990, art. 12, IV (art. 150, VI). Every unit cited exists and is in force (`constCitations_ok`, `BrCross/Refs.lean`).

## Court decisions on the codes, not counted

These decisions concern superseded wording, require a specific reading (interpretação conforme), uphold a provision or remain pending or unconfirmed. Each row records why it is outside the findings on the current text.

| provision | case | effect | note |
|---|---|---|---|
| CC, art. 1.580 | RE 1.167.478 (Tema 1053) | notReceived (unconfirmed) | Unconfirmed: the thesis preserves existing separations and does not say whether the one-year wait before converting them into divorce survives. EC 66/2010 removed the time limits from CF art. 226, § 6º. |
| CC, art. 1.580, § 2º | RE 1.167.478 (Tema 1053) | notReceived (unconfirmed) | Unconfirmed: the thesis speaks of separação judicial, not of the two years of de facto separation this paragraph requires (EC 66/2010 removed that requirement from CF art. 226, § 6º). The reading already flags this unit. |
| CC, art. 1.571, III | RE 1.167.478 (Tema 1053) | notReceived (unconfirmed) | Unconfirmed: separação judicial is no longer available, but the thesis preserves the status of people already separated, so this inciso may still describe how their conjugal society ended. |
| CC, art. 66, § 1º | ADI 2.794 | struck | Superseded: the struck words gave the federal Ministério Público charge of foundations in the Federal District; Lei 13.151/2015 rewrote § 1º, and Planalto prints only the new text, so there is nothing left to flag. |
| CC, art. 20 | ADI 4.815 | conforme | Biographies need no consent from the person portrayed. The text stays; Planalto has a "Vide ADIN 4815" note. |
| CC, art. 21 | ADI 4.815 | conforme | Same ruling as for art. 20; the text stays. |
| CC, art. 186 | ADI 7.055 and ADI 6.792 | conforme | A journalist is liable for news on public persons or matters of social interest only for intent or gross negligence. The text stays. |
| CC, art. 927 | ADI 7.055 and ADI 6.792 | conforme | A journalist is liable for news on public persons or matters of social interest only for intent or gross negligence. The text stays. |
| CC, art. 1.829 | RE 878.694 (Tema 809) and RE 646.721 (Tema 498) | conforme | The order of succession, written for the spouse (cônjuge), applies also to the companion. The text stays. |
| CC, art. 1.641, II | ARE 1.309.642 (Tema 1236) | conforme | Not struck: the separation of property for people over 70 stays but becomes a default the parties may set aside by public deed. |
| CC, art. 1.723 | ADI 4.277 and ADPF 132 | conforme | The words "entre o homem e a mulher" stay, but may not be read to exclude same-sex unions. |
| CC, art. 652 | RE 466.343 (Tema 60) | conforme | Judgment call: the prison of an unfaithful depositary can no longer be ordered, but the ground was the supralegal rank of the American Convention, not unconstitutionality, so it is not recorded as struck (see also Súmula Vinculante 25). |
| CP, art. 23, II | ADPF 779 | conforme | "Legítima defesa da honra" is excluded from self-defence. The text stays. |
| CP, art. 25 | ADPF 779 | conforme | "Legítima defesa da honra" is excluded from self-defence. The text stays. |
| CP, art. 25, parágrafo único | ADPF 779 | conforme | "Legítima defesa da honra" is excluded from self-defence. The text stays. |
| CP, art. 51 | ADI 3.150 | conforme | Concerned the earlier wording of art. 51 (before Lei 13.964/2019); the Ministério Público collects the fine first. |
| CP, art. 51 | ADI 7.032 | conforme | An unpaid fine blocks extinction of punishment unless the convict proves he cannot pay. The text stays. |
| CP, art. 59 | ADPF 1.107 | conforme | In sentencing for sexual crimes the judge may not weigh the victim's sexual history. The text stays. |
| CP, art. 91, II, b) | ADPF 569 | conforme | Forfeited proceeds go to the Union (or the injured party) and not to funds chosen by prosecutors. The text stays. |
| Lei 12.850/2013, art. 4º, IV | ADPF 569 | conforme | Forfeited proceeds go to the Union (or the injured party) and not to funds chosen by prosecutors. The text stays. |
| Lei 9.613/1998, art. 7º, I | ADPF 569 | conforme | Forfeited proceeds go to the Union (or the injured party) and not to funds chosen by prosecutors. The text stays. |
| Lei 9.613/1998, art. 7º, § 1º | ADPF 569 | conforme | Forfeited proceeds go to the Union (or the injured party) and not to funds chosen by prosecutors. The text stays. |
| CP, art. 124 | ADPF 54 | conforme | Ending the pregnancy of an anencephalic foetus is not abortion under these articles. The text stays. |
| CP, art. 126 | ADPF 54 | conforme | Ending the pregnancy of an anencephalic foetus is not abortion under these articles. The text stays. |
| CP, art. 128 | ADPF 54 | conforme | Ending the pregnancy of an anencephalic foetus is not abortion under these articles. The text stays. |
| CP, art. 287 | ADPF 187 | conforme | Public marches for decriminalising drugs are not apologia of crime. The text stays. |
| CP, art. 64, I | RE 593.818 (Tema 150) | conforme | A reading of scope: the five-year limit of art. 64, I applies to recidivism, not to bad record. The text stays. |
| CP, art. 91 | RE 795.567 (Tema 187) | conforme | A reading of scope: forfeiture follows only from a conviction, not from a plea under art. 76 of Lei 9.099. The text stays. |
| Lei 12.850/2013, art. 4º, § 14 | ADI 5.567 | conforme | The collaborator's "renúncia" to silence is read as a free use of the right, which itself cannot be waived. Declared constitutional with that reading. |
| CP, art. 331 | ADPF 496 | upheld | Contempt of a public official (desacato) was held received. |
| CP, art. 141, II | ADPF 338 | upheld | The one-third increase for crimes against the honour of a public servant was upheld by majority (Dino's divergence); the operative words are quoted from STF news, not from the acórdão. |
| CP, art. 61, I | RE 453.000 (Tema 114) | upheld | Recidivism as an aggravating circumstance is constitutional. |
| CP, art. 268 | ARE 1.418.846 (Tema 1246) | upheld | The blank criminal rule may be filled by state and municipal health acts. |
| CP, art. 307 | RE 640.139 (Tema 478) | upheld | False identity before the police is a crime; self-defence does not cover it. |
| CC, art. 927, parágrafo único | RE 828.040 (Tema 932) | upheld | Strict liability of employers for work accidents in risky activities is constitutional; the date is the merits session given by the source. |
| Lei 8.137/1990, art. 2º, II | ARE 999.425 (Tema 937) | upheld | The tax crimes, including failure to pay over collected tax, are not imprisonment for debt. |
| CC, art. 1.361, § 1º | RE 611.639 (Tema 349); ADI 4.333 and ADI 4.227 | upheld | Registration of vehicle fiduciary ownership with the licensing office is valid. |
| Lei 9.613/1998, art. 7º, I | ADI 7.171 | upheld | Challenge to the forfeiture rule dismissed. |
| Lei 9.613/1998, art. 17-B | ADI 4.906 | upheld | Access to basic registration data without a court order is valid, limited to name, parents and address. |
| Lei 12.850/2013, art. 4º, § 2º | ADI 5.508 | upheld | The police may negotiate collaboration agreements; both paragraphs declared constitutional. |
| Lei 12.850/2013, art. 4º, § 6º | ADI 5.508 | upheld | The police may negotiate collaboration agreements; both paragraphs declared constitutional. |
| Lei 12.850/2013, art. 2º, § 1º | ADI 5.567 | upheld | Declared constitutional. |
| Lei 12.850/2013, art. 2º, § 6º | ADI 5.567 | upheld | Declared constitutional. |
| Lei 12.850/2013, art. 2º, § 7º | ADI 5.567 | upheld | Declared constitutional. |
| CPP, art. 28-A, III | ADI 6.298, 6.299, 6.300 and 6.305 | upheld | The non-prosecution agreement rules were declared constitutional. |
| CPP, art. 28-A, IV | ADI 6.298, 6.299, 6.300 and 6.305 | upheld | The non-prosecution agreement rules were declared constitutional. |
| CPP, art. 28-A, § 5º | ADI 6.298, 6.299, 6.300 and 6.305 | upheld | The non-prosecution agreement rules were declared constitutional. |
| CPP, art. 28-A, § 7º | ADI 6.298, 6.299, 6.300 and 6.305 | upheld | The non-prosecution agreement rules were declared constitutional. |
| CPP, art. 28-A, § 8º | ADI 6.298, 6.299, 6.300 and 6.305 | upheld | The non-prosecution agreement rules were declared constitutional. |
| CPP, art. 28-A | ADI 6.298, 6.299, 6.300 and 6.305 | upheld | Caput declared constitutional. |
| CP, art. 319 | ADPF 881 | pending (unconfirmed) | Unconfirmed: a single-judge injunction of February 2022 (never referended) shields the functional acts of judges and prosecutors from art. 319; the merits were on the virtual plenary until 30 Nov 2026 and no result was found. |
| CP, art. 128 | ADPF 1.207 (with ADPF 989) | pending | The injunction letting nurses perform legal abortions was refused referendum; the merits are pending, so nothing is suspended. |
| CP, art. 124 | ADPF 442 | pending | Decriminalising abortion up to 12 weeks: two votes for (Rosa Weber 2023, Barroso Oct 2025), then moved to the physical plenary; pending. |
| CP, art. 126 | ADPF 442 | pending | Decriminalising abortion up to 12 weeks: two votes for (Rosa Weber 2023, Barroso Oct 2025), then moved to the physical plenary; pending. |
| CP, art. 233 | RE 1.093.553 (Tema 989) | pending | The constitutionality of the crime of obscene act awaits judgment. |
| CP, art. 359-M-A | ADI 7.966, 7.967, 7.968 and 7.969 | pending | Lei 15.402/2026 (Lei da Dosimetria): the virtual session runs to 15 Dec 2026 with a majority to dismiss and no dissent so far. |
| CP, art. 359-M-B | ADI 7.966, 7.967, 7.968 and 7.969 | pending | Lei 15.402/2026 (Lei da Dosimetria): the virtual session runs to 15 Dec 2026 with a majority to dismiss and no dissent so far. |

## Files

- `results/cross/faults.csv`, `faults.jsonl`, `logical.csv`: the faults in Lexifina's columns (`results/SCHEMA.md`), with `code` (cc or penal); `target_citation` is the constitutional unit in conflict, or the court decision.
- `BrReview/Data.lean`: every fault as a Lean value. `BrCross/Faults.lean` checks the sources. `BrCross/Figures.lean`, `BrCross/Refs.lean`: the agreements proved.
- `review/cross/`: the specification (`SPEC.md`, `REVIEW.md`), the batches (`input/`), the first reading (`out/`), the second (`review/`), the third (`third.json`), the findings rejected (`rejected.json`).
- `data/cross-holdings.json`: the court decisions researched, with sources.
