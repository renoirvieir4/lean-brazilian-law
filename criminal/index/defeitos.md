# Defeitos / Faults

Cada defeito com sua evidência e origem (a lei ou a compilação). Every fault, with its evidence and origin (the law or the compilation). Lean: `BrPenal.faults`.

## Decreto-Lei nº 2.848, de 7 de dezembro de 1940 (Código Penal)

- [CP:58](artigos/CP/58.md), parágrafo único: **danglingRef** (reference; origem/origin: law). “parágrafo único do art. 44”. cites CP:44, pu, which is absent
- [CP:147-A](artigos/CP/147-A.md), § 1, inciso II: **refToInactive** (reference; origem/origin: law). “§ 2º-A do art. 121”. cites CP:121, p2-A, which is revoked
- [CP:216-A](artigos/CP/216-A.md), § 2: **designationGap** (numbering; origem/origin: law). “A pena é aumentada em até um terço”. art. 216-A (assédio sexual) has a § 2º and no § 1º: its parágrafo único was vetoed in 2001, and Lei nº 12.015/2009 added a § 2º
- [CP:216-A](artigos/CP/216-A.md), § 2: **draftingRule** (numbering; origem/origin: law). “A pena é aumentada em até um terço”. a (vetoed) parágrafo único beside a § 2º: LC 95/1998, art. 10, III writes a sole paragraph as "parágrafo único", so the two cannot stand together
- [CP:272](artigos/CP/272.md), § 1-A: **designationGap** (numbering; origem/origin: law). “Incorre nas penas deste artigo”. art. 272 prints § 1º-A before § 1º: an added unit takes the number of the unit before it (LC 95/1998, art. 12, III, b), so § 1º-A comes after § 1º
- [CP:168](artigos/CP/168.md), § 1: **draftingRule** (numbering; origem/origin: law). “A pena é aumentada de um terço, quando o agente recebeu a coisa:”. art. 168 (apropriação indébita) has a § 1º and no § 2º. The text is of 1940, before LC 95/1998, but the Code itself writes a sole paragraph "Parágrafo único" in 88 articles
- [CP:121](artigos/CP/121.md), § 2, pena (2ª linha): **duplicateDesignation** (numbering; origem/origin: compilation). “reclusão, de doze a trinta anos.”. the penalty of qualified homicide (§ 2º) is printed twice, after inciso V and again after inciso X
- [CP:43](artigos/CP/43.md), inciso III: **extraWord** (wording; origem/origin: compilation). “limitação de fim de semana.”. art. 43 lists "limitação de fim de semana" twice, as inciso III and as inciso VI. Lei nº 9.714/1998 rewrote the list with inciso III vetoed and the penalty moved to inciso VI; the compilation still prints the inciso III of 1984
- [CP:121](artigos/CP/121.md), § 2-D, pena: **punctuation** (wording; origem/origin: law). “40 (quarenta anos)”. "de 20 (vinte) a 40 (quarenta anos)": the parenthesis that spells out the figure closes after the unit, so it reads "40 (forty years)" where the law writes "40 (quarenta) anos" everywhere else
- [CP:129](artigos/CP/129.md), § 5: **staleName** (outdated; origem/origin: compilation). “de duzentos mil réis a dois contos de réis”. a fine in réis and contos de réis, the currency of 1940. Lei nº 7.209/1984, art. 2º cancelled every fine amount in the Code's Special Part ("substituindo-se a expressão multa de por multa"); fines are now set in dias-multa (art. 49)
- [CP:153](artigos/CP/153.md), pena: **staleName** (outdated; origem/origin: compilation). “de trezentos mil réis a dois contos de réis”. a fine in réis, cancelled by Lei nº 7.209/1984, art. 2º and still printed
- [CP:154](artigos/CP/154.md), pena: **staleName** (outdated; origem/origin: compilation). “de um conto a dez contos de réis”. a fine in contos de réis, cancelled by Lei nº 7.209/1984, art. 2º and still printed
- [CP:299](artigos/CP/299.md), pena: **staleName** (outdated; origem/origin: compilation). “de quinhentos mil réis a cinco contos de réis”. art. 299 (falsidade ideológica) prints the fine for a private document in réis while the fine for a public document has lost its amount: the compilation applied Lei nº 7.209/1984, art. 2º to one half of the line only
- [CP:11](artigos/CP/11.md), caput: **staleName** (outdated; origem/origin: law). “as frações de cruzeiro”. fractions of the cruzeiro, the currency of 1984; Brazil's currency has been the real since 1994
- [CP:158](artigos/CP/158.md), § 4: **missingWord** (wording; origem/origin: law). “no contexto da atuação ou para a consecução das condutas previstas, aplica-se em triplo a respectiva pena.”. added by the second reading, confirmed by a third
- [CP:159](artigos/CP/159.md), § 1: **staleName** (outdated; origem/origin: law). “se o crime é cometido por bando ou quadrilha”. flagged by the first reading, confirmed by the second
- [CP:163](artigos/CP/163.md), parágrafo único, inciso II: **punctuation** (wording; origem/origin: compilation). “com emprego de substância inflamável ou explosiva, se o fato não constitui crime mais grave”. flagged by the first reading, confirmed by the second
- [CP:175](artigos/CP/175.md), § 1: **extraWord** (wording; origem/origin: compilation). “vender, como precioso, metal de ou outra qualidade:”. flagged by the first reading, confirmed by the second
- [CP:182](artigos/CP/182.md), inciso I: **staleName** (outdated; origem/origin: law). “do cônjuge desquitado ou judicialmente separado;”. flagged by the first reading, confirmed by the second
- [CP:186](artigos/CP/186.md), inciso III: **contradiction** (logic; origem/origin: law). “ação penal pública incondicionada, nos crimes cometidos em desfavor de entidades de direito público”. flagged by the first reading, confirmed by the second
- [CP:213](artigos/CP/213.md), § 1: **vacuousCondition** (logic; origem/origin: law). “menor de 18 (dezoito) ou maior de 14 (catorze) anos”. Rape (art. 213) carries 8 to 12 years instead of 6 to 10 'se a vítima é menor de 18 (dezoito) ou maior de 14 (catorze) anos'. Joined by 'ou', the two bounds cover every age, so as written the qualified penalty reaches every victim and the restriction restricts nothing; the Code means 'e' (between 14 and 18), as arts. 218-B, § 2º, I, 227, § 1º and 230, § 1º write the same band. Proved: every age meets the condition as written (asWritten_always), and a victim of 30 meets it as written and not as meant (readings_differ).
- [CP:226](artigos/CP/226.md), inciso IV, alínea a: **conflictingFigures** (logic; origem/origin: law). “mediante concurso de 2 (dois) ou mais agentes”. Art. 226 raises the penalty of the crimes against sexual dignity 'de quarta parte, se o crime é cometido com o concurso de 2 (duas) ou mais pessoas' (I) and 'de 1/3 (um terço) a 2/3 (dois terços)' if committed 'mediante concurso de 2 (dois) ou mais agentes' (IV, a, Lei nº 13.718/2018). Every such crime meets both, the fractions do not overlap, and nothing says which applies. Proved: no increase is both a quarter and between a third and two thirds (art226_disjoint).
- [CP:228](artigos/CP/228.md), § 2: **punctuation** (wording; origem/origin: compilation). “Se o crime, é cometido com emprego de violência, grave ameaça ou fraude:”. flagged by the first reading, confirmed by the second
- [CP:249](artigos/CP/249.md), § 1: **staleName** (outdated; origem/origin: law). “pátrio poder”. flagged by the first reading, confirmed by the second
- [CP:272](artigos/CP/272.md), caput: **wrongWord** (wording; origem/origin: compilation). “tornando-o nociva à saúde”. added by the second reading, confirmed by a third
- [CP:318](artigos/CP/318.md), caput: **wrongReference** (reference; origem/origin: law). “contrabando ou descaminho (art. 334)”. flagged by the first reading, confirmed by the second
- [CP:326](artigos/CP/326.md), caput: **conflictingFigures** (logic; origem/origin: law). “Devassar o sigilo de proposta de concorrência pública”. flagged by the first reading, confirmed by the second
- [CP:335](artigos/CP/335.md), caput: **conflictingFigures** (logic; origem/origin: law). “Impedir, perturbar ou fraudar concorrência pública ou venda em hasta pública”. flagged by the first reading, confirmed by the second
- [CP:335](artigos/CP/335.md), caput: **conflictingFigures** (logic; origem/origin: law). “afastar ou procurar afastar concorrente ou licitante, por meio de violência, grave ameaça, fraude ou oferecimento de vantagem”. flagged by the first reading, confirmed by the second
- [CP:335](artigos/CP/335.md), parágrafo único: **conflictingFigures** (logic; origem/origin: law). “se abstém de concorrer ou licitar, em razão da vantagem oferecida”. added by the second reading, confirmed by a third
- [CP:337-P](artigos/CP/337-P.md), caput: **contradiction** (logic; origem/origin: law). “não poderá ser inferior a 2% (dois por cento) do valor do contrato”. Art. 337-P orders the procurement crimes' fine to follow the Code's dias-multa method and never to fall below 2% of the contract. The method caps a fine at 360 dias-multa (art. 49) of at most five minimum wages (art. 49, § 1º), tripled at most (art. 60, § 1º): 5,400 minimum wages. For a contract above 270,000 minimum wages the 2% floor is above that cap, and no fine can meet both rules; nothing says which wins. Proved: art337P_floor_above_cap.
- [CP:54](artigos/CP/54.md), caput: **conflictingFigures** (logic; origem/origin: law). “fixada em quantidade inferior a 1 (um) ano”. Restrictive penalties replace a custodial penalty 'fixada em quantidade inferior a 1 (um) ano' under art. 54, and one 'não superior a quatro anos' under art. 44, I. Lei nº 9.714/1998 raised the limit in art. 44 and left art. 54 as the 1984 reform wrote it, when the two agreed; both are printed in force and neither says which governs. Proved: for every penalty from one to four years, art. 44, I allows the substitution and art. 54 does not (art54_vs_art44).
- [CP:60](artigos/CP/60.md), § 2: **conflictingFigures** (logic; origem/origin: law). “não superior a 6 (seis) meses, pode ser substituída pela de multa”. A custodial penalty may be replaced by a fine when 'não superior a 6 (seis) meses' under art. 60, § 2º, and 'igual ou inferior a um ano' under art. 44, § 2º. Lei nº 9.714/1998 wrote the second and left the first; both are printed in force. Proved: for every penalty above six months up to a year the two rules part (art60p2_vs_art44p2).
- [CP:83](artigos/CP/83.md), inciso I: **gap** (logic; origem/origin: law). “cumprida mais de um terço da pena se o condenado não for reincidente em crime doloso e tiver bons antecedentes”. added by the second reading, confirmed by a third
- [CP:92](artigos/CP/92.md), inciso IV: **wrongWord** (wording; origem/origin: law). “do estabelecimento que, no exercício de atividade comercial ou industrial, for constituída ou utilizada”. added by the second reading, confirmed by a third
- [CP:92](artigos/CP/92.md), § 2, inciso II: **wrongWord** (wording; origem/origin: law). “entre o trânsito em julgado da condenação até o efetivo cumprimento da pena”. added by the second reading, confirmed by a third
- [CP:129](artigos/CP/129.md), § 13, pena: **conflictingFigures** (logic; origem/origin: law). “reclusão, de 2 (dois) a 5 (cinco) anos”. Art. 129, § 13 punishes 'a lesão' committed against a woman for reasons of her sex with reclusão de 2 a 5 anos, and its words reach the grave forms: in the same article § 8º-A had to except § 3º-A from the same 'a lesão'. A lesão against a woman for those reasons that causes permanent incapacity (§ 2º, 2 to 8 years) or death (§ 3º, 4 to 12 years) falls under both, and the later paragraph carries the lower range. § 10 settles this overlap for the domestic-violence paragraph § 9 (same framing, same 2 to 5) by keeping §§ 1º to 3º and adding a third, but nothing settles it for § 13. As written, § 13 could cut a lesão seguida de morte to 2 to 5 years; doctrine reads § 13 as the qualified form of the lesão leve only, which the words do not say.

## Lei nº 7.492, de 16 de junho de 1986 (crimes contra o sistema financeiro nacional)

- [L7492:15](artigos/L7492/15.md), caput: **wrongWord** (wording; origem/origin: law). “à respeito de assunto”. flagged by the first reading, confirmed by the second
- [L7492:23](artigos/L7492/23.md), caput: **wrongWord** (wording; origem/origin: law). “bem como a preservação dos interesses”. added by the second reading, confirmed by a third
- [L7492:25](artigos/L7492/25.md), § 2: **staleName** (outdated; origem/origin: law). “cometidos em quadrilha ou co-autoria”. flagged by the first reading, confirmed by the second
- [L7492:33](artigos/L7492/33.md), caput: **punctuation** (wording; origem/origin: law). “de dezembro de.1940”. flagged by the first reading, confirmed by the second

## Lei nº 9.613, de 3 de março de 1998 (lavagem de dinheiro)

- [L9613:10-A](artigos/L9613/10-A.md), caput: **draftingRule** (numbering; origem/origin: law). “Art. 10A.”. "Art. 10A.", where every other article added to Lei nº 9.613/1998 is printed with a hyphen ("Art. 4º-A", "Art. 11-A", "Art. 17-A"): an inconsistency in the law's own numbering, not a breach of LC 95/1998, which does not prescribe the hyphen
- [L9613:17-D](artigos/L9613/17-D.md), caput: **heldUnconstitutional** (outdated; origem/origin: law). “Em caso de indiciamento de servidor público, este será afastado”. the automatic removal of an indicted public servant, held unconstitutional in 2020, is still printed in force (with a bare "Vide ADIN 4911")
- [L9613:2](artigos/L9613/2.md), inciso II: **wrongWord** (wording; origem/origin: law). “ainda que praticados em outro país”. added by the second reading, confirmed by a third
- [L9613:4-A](artigos/L9613/4-A.md), § 5: **gap** (logic; origem/origin: law). “o valor do depósito, após o trânsito em julgado da sentença proferida na ação penal, será:”. added by the second reading, confirmed by a third
- [L9613:4-A](artigos/L9613/4-A.md), § 12: **wrongReference** (reference; origem/origin: law). “das entidades a que se refere o caput deste artigo”. added by the second reading, confirmed by a third

## Lei nº 8.137, de 27 de dezembro de 1990 (crimes contra a ordem tributária, econômica e as relações de consumo)

- [L8137:9](artigos/L8137/9.md), inciso II: **refToInactive** (reference; origem/origin: law). “arts. 5° e 6°”. cites L8137:5, caput, which is revoked
- [L8137:9](artigos/L8137/9.md), inciso II: **refToInactive** (reference; origem/origin: law). “arts. 5° e 6°”. cites L8137:6, caput, which is revoked
- [L8137:9](artigos/L8137/9.md), inciso III: **punctuation** (wording; origem/origin: compilation). “1.000.000 (um milhão de BTN)”. "1.000.000 (um milhão de BTN)": the parenthesis closes after the unit
- [L8137:8](artigos/L8137/8.md), parágrafo único: **staleName** (outdated; origem/origin: law). “Bônus do Tesouro Nacional”. the dia-multa is fixed in BTN, an index abolished five weeks after the law was enacted
- [L8137:9](artigos/L8137/9.md), inciso I: **staleName** (outdated; origem/origin: law). “de BTN”. the fine that replaces custody is set in BTN, abolished in 1991
- [L8137:9](artigos/L8137/9.md), inciso II: **staleName** (outdated; origem/origin: law). “BTN”. the fine that replaces custody is set in BTN, abolished in 1991
- [L8137:9](artigos/L8137/9.md), inciso III: **staleName** (outdated; origem/origin: law). “BTN”. the fine that replaces custody is set in BTN, abolished in 1991
- [L8137:16](artigos/L8137/16.md), parágrafo único: **staleName** (outdated; origem/origin: law). “cometidos em quadrilha ou co-autoria”. flagged by the first reading, confirmed by the second
- [L8137:17](artigos/L8137/17.md), caput: **staleName** (outdated; origem/origin: law). “Compete ao Departamento Nacional de Abastecimento e Preços”. flagged by the first reading, confirmed by the second
- [L8137:20](artigos/L8137/20.md), caput: **punctuation** (wording; origem/origin: compilation). “Decreto-Lei n° 2 848, de 7 de dezembro de 1940 Código Penal”. added by the second reading, confirmed by a third
- [L8137:21](artigos/L8137/21.md), caput: **punctuation** (wording; origem/origin: law). “de 7 de dezembro de 1940 Código Penal, quanto à fixação da pena”. added by the second reading, confirmed by a third
- [L8137:7](artigos/L8137/7.md), inciso III: **wrongWord** (wording; origem/origin: compilation). “por preço estabelecido para os demais mais alto custo”. added by the second reading, confirmed by a third
- [L8137:7](artigos/L8137/7.md), parágrafo único: **wrongWord** (wording; origem/origin: law). “reduzindo-se a pena e a detenção de 1/3 (um terço) ou a de multa à quinta parte”. added by the second reading, confirmed by a third

## Lei nº 12.850, de 2 de agosto de 2013 (organizações criminosas)

- [L12850:4](artigos/L12850/4.md), § 7-A: **wrongWord** (wording; origem/origin: law). “exceto quando o acordo prever o não oferecimento da denúncia”. added by the second reading, confirmed by a third

## Lei nº 8.176, de 8 de fevereiro de 1991 (crimes contra a ordem econômica)

- [L8176:2](artigos/L8176/2.md), § 3: **staleName** (outdated; origem/origin: law). “Bônus do Tesouro Nacional (BTN)”. Lei nº 8.176 of 8 February 1991 fixes the dia-multa in BTN, abolished from 1 February 1991: stale on the day it was enacted
- [L8176:1](artigos/L8176/1.md), inciso I: **punctuation** (wording; origem/origin: law). “álcool etílico, hidratado carburante”. flagged by the first reading, confirmed by the second
- [L8176:2](artigos/L8176/2.md), caput: **wrongWord** (wording; origem/origin: law). “na modalidade de usurpacão”. flagged by the first reading, confirmed by the second
- [L8176:4](artigos/L8176/4.md), § 2: **expired** (outdated; origem/origin: law). “no prazo de sessenta dias”. flagged by the first reading, confirmed by the second
- [L8176:4](artigos/L8176/4.md), § 2: **punctuation** (wording; origem/origin: law). “estabelecerá, no prazo de sessenta dias as normas”. added by the second reading, confirmed by a third
- [L8176:6](artigos/L8176/6.md), caput: **punctuation** (wording; origem/origin: law). “de 7 de dezembro de 1940 Código Penal Brasileiro”. added by the second reading, confirmed by a third

## Lei nº 1.521, de 26 de dezembro de 1951 (crimes contra a economia popular)

- [L1521:6](artigos/L1521/6.md), caput: **danglingRef** (reference; origem/origin: law). “art. 69, IV”. cites CP:69, IV, which is absent
- [L1521:2](artigos/L1521/2.md), pena: **staleName** (outdated; origem/origin: compilation). “de dois mil a cinqüenta mil cruzeiros”. a fine in cruzeiros of 1951; Lei nº 7.209/1984, art. 2º cancelled fine amounts in the special laws too
- [L1521:3](artigos/L1521/3.md), pena: **staleName** (outdated; origem/origin: compilation). “de vinte mil a cem mil cruzeiros”. a fine in cruzeiros of 1951, cancelled by Lei nº 7.209/1984, art. 2º
- [L1521:4](artigos/L1521/4.md), pena: **staleName** (outdated; origem/origin: compilation). “de cinco mil a vinte mil cruzeiros”. a fine in cruzeiros of 1951, cancelled by Lei nº 7.209/1984, art. 2º
- [L1521:2](artigos/L1521/2.md), inciso IV: **staleName** (outdated; origem/origin: law). “exceda de quinze cruzeiros”. an element of the crime set in cruzeiros of 1951 (a bill above fifteen cruzeiros): no amount in today's currency answers to it
- [L1521:2](artigos/L1521/2.md), inciso VII: **staleName** (outdated; origem/origin: law). “exceda de dez cruzeiros”. an element of the crime set in cruzeiros of 1951 (a sale above ten cruzeiros)
- [L1521:3](artigos/L1521/3.md), inciso X: **staleName** (outdated; origem/origin: law). “igual ou inferior a um mil cruzeiros”. an element of the crime set in cruzeiros of 1951 (shares or quotas of nominal value up to one thousand cruzeiros)
- [L1521:32](artigos/L1521/32.md), caput: **expired** (outdated; origem/origin: law). “dois milhões de cruzeiros”. authorises a special credit of two million cruzeiros to set up the law in 1951: spent or lapsed long ago, still printed as a live provision
- [L1521:1](artigos/L1521/1.md), caput: **punctuation** (wording; origem/origin: compilation). “contravenções contra a economia popular, Esta Lei regulará o seu julgamento.”. flagged by the first reading, confirmed by the second
- [L1521:13](artigos/L1521/13.md), caput: **missingWord** (wording; origem/origin: law). “O Júri compõe de um juiz”. flagged by the first reading, confirmed by the second
- [L1521:16](artigos/L1521/16.md), caput: **punctuation** (wording; origem/origin: law). “o Júri funcionará quando estiverem presentes, pelo menos quinze jurados.”. added by the second reading, confirmed by a third
- [L1521:2](artigos/L1521/2.md), inciso II: **conflictingFigures** (logic; origem/origin: law). “favorecer ou preferir comprador ou freguês em detrimento de outro”. flagged by the first reading, confirmed by the second
- [L1521:2](artigos/L1521/2.md), inciso III: **conflictingFigures** (logic; origem/origin: law). “expor à venda ou vender mercadoria ou produto alimentício, cujo fabrico haja desatendido a determinações oficiais, quanto ao peso e composição;”. flagged by the first reading, confirmed by the second
- [L1521:2](artigos/L1521/2.md), inciso V: **conflictingFigures** (logic; origem/origin: law). “misturar gêneros e mercadorias de espécies diferentes, expô-los à venda ou vendê-los, como puros;”. flagged by the first reading, confirmed by the second
- [L1521:21](artigos/L1521/21.md), caput: **wrongWord** (wording; origem/origin: compilation). “de w28 de dezembro de 1950”. flagged by the first reading, confirmed by the second
- [L1521:23](artigos/L1521/23.md), caput: **wrongWord** (wording; origem/origin: law). “com às seguintes modificações:”. flagged by the first reading, confirmed by the second
- [L1521:23](artigos/L1521/23.md), inciso IV: **wrongWord** (wording; origem/origin: law). “realizada qualquer diligência porventura requeda”. flagged by the first reading, confirmed by the second
- [L1521:24](artigos/L1521/24.md), caput: **punctuation** (wording; origem/origin: law). “O órgão do Ministério Público, o réu e o seu defensor, serão intimados”. added by the second reading, confirmed by a third
- [L1521:27](artigos/L1521/27.md), caput: **wrongWord** (wording; origem/origin: law). “Qualificado a réu”. flagged by the first reading, confirmed by the second
- [L1521:27](artigos/L1521/27.md), caput: **wrongWord** (wording; origem/origin: law). “do livro Il, tit. I do Código de Processo Penal”. flagged by the first reading, confirmed by the second
- [L1521:27](artigos/L1521/27.md), caput: **wrongWord** (wording; origem/origin: law). “observada as formalidades processuais”. added by the second reading, confirmed by a third
- [L1521:27](artigos/L1521/27.md), caput: **wrongReference** (reference; origem/origin: law). “constantes da seção IV do cap. II do livro Il, tit. I do Código de Processo Penal”. added by the second reading, confirmed by a third
- [L1521:28](artigos/L1521/28.md), caput: **punctuation** (wording; origem/origin: law). “O tempo, destinado à acusação e à defesa será de uma hora para cada uma.”. added by the second reading, confirmed by a third
- [L1521:29](artigos/L1521/29.md), parágrafo único: **wrongReference** (reference; origem/origin: law). “levando em conta na aplicação da pena o disposto nos arts. 42 e 43 do Código Penal”. added by the second reading, confirmed by a third
- [L1521:5](artigos/L1521/5.md), caput: **staleName** (outdated; origem/origin: law). “Cr$ 5.000,00 (cinco mil cruzeiros) a Cr$ 50.000,00 (cinqüenta mil cruzeiros)”. flagged by the first reading, confirmed by the second
- [L1521:8](artigos/L1521/8.md), caput: **staleName** (outdated; origem/origin: compilation). “pelas repartições da Secretaria-Geral da Saúde e Assistência e da Secretaria da Agricultura, Indústria e Comércio da Prefeitura ou pelo Gabinete de Exames Periciais do Departamento de Segurança Pública”. added by the second reading, confirmed by a third

## Lei nº 4.729, de 14 de julho de 1965 (crime de sonegação fiscal)

- [L4729:1](artigos/L4729/1.md), inciso I: **conflictingFigures** (logic; origem/origin: law). “prestar declaração falsa ou omitir, total ou parcialmente, informação que deva ser produzida a agentes das pessoas jurídicas de direito público interno”. flagged by the first reading, confirmed by the second
- [L4729:1](artigos/L4729/1.md), inciso II: **punctuation** (wording; origem/origin: law). “inserir elementos inexatos ou omitir, rendimentos ou operações”. added by the second reading, confirmed by a third

## Lei nº 9.099, de 26 de setembro de 1995, arts. 61 e 89 (infração de menor potencial ofensivo; suspensão condicional do processo)

- [L9099:89](artigos/L9099/89.md), caput: **wrongWord** (wording; origem/origin: law). “abrangidas ou não por esta Lei”. added by the second reading, confirmed by a third

## Decreto-Lei nº 3.689, de 3 de outubro de 1941 (Código de Processo Penal), arts. 28-A (acordo de não persecução penal) e 313 (prisão preventiva)

- [CPP:313](artigos/CPP/313.md), inciso V: **punctuation** (wording; origem/origin: law). “combate ao crime organizado no Brasil.”. added by the second reading, confirmed by a third

