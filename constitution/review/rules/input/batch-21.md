# Batch 21: Emendas Constitucionais: artigos próprios
Articles EC1:3 to EC79:3: 284 articles, 200 units to encode. Focus batch: read review/rules/FOCUS.md too, and use review/rules/input/figures-table.md.

## EC1:3
Instrument: Emenda Constitucional nº 1, de 31 de março de 1992
Context: -

- path `` [inForce] Art. 3º
  words: Esta Emenda Constitucional entra em vigor na data de sua publicação.

## EC2:único
Instrument: Emenda Constitucional nº 2, de 25 de agosto de 1992
Context: -

- path `` [inForce] Artigo único
  words: O plebiscito de que trata o art. 2º do Ato das Disposições Constitucionais Transitórias realizar-se-á no dia 21 de abril de 1993.
  citation `art. 2º` → ADCT:2 caput (explicit)
- path `p1` [inForce] § 1º
  words: A forma e o sistema de governo definidos pelo plebiscito terão vigência em 1º de janeiro de 1995.
- path `p2` [inForce] § 2º
  words: A lei poderá dispor sobre a realização do plebiscito, inclusive sobre a gratuidade da livre divulgação das formas e sistemas de governo, através dos meios de comunicação de massa concessionários ou permissionários de serviço público, assegurada igualdade de tempo e paridade de horários.
- path `p3` [inForce] § 3º
  words: A norma constante do parágrafo anterior não exclui a competência do Tribunal Superior Eleitoral para expedir instruções necessárias à realização da consulta plebiscitária.
  citation `parágrafo anterior` → EC2:único p2 (previousParagraph)

## EC3:1
Instrument: Emenda Constitucional nº 3, de 17 de março de 1993
Context: -

- path `` [inForce] Art. 1º AMENDING (writes text into the Constitution; do not encode)
  words: Os dispositivos da Constituição Federal abaixo enumerados passam a vigorar com as seguintes alterações:

## EC3:2
Instrument: Emenda Constitucional nº 3, de 17 de março de 1993
Context: -

- path `` [inForce] Art. 2º
  words: (*) A União poderá instituir, nos termos de lei complementar, com vigência até 31 de dezembro de 1994, imposto sobre movimentação ou transmissão de valores e de créditos e direitos de natureza financeira.
- path `p1` [inForce] § 1º
  words: A alíquota do imposto de que trata este artigo não excederá a vinte e cinco centésimos por cento, facultado ao Poder Executivo reduzi-la ou restabelecê-la, total ou parcialmente, nas condições e limites fixados em lei.
- path `p2` [inForce] § 2º
  words: Ao imposto de que trata este artigo não se aplica o art. 150, III, b, e VI, nem o disposto no § 5.º do art. 153 da Constituição.
  citation `art. 150, III, b, e VI` → CF:150 III/b, CF:150 VI (explicit)
  citation `§ 5.º do art. 153` → CF:153 p5 (explicit)
- path `p3` [inForce] § 3º
  words: O produto da arrecadação do imposto de que trata este artigo não se encontra sujeito a qualquer modalidade de repartição com outra entidade federada.
- path `p4` [revoked] § 4.
  words: 
  notes: Revogado pela ECR nº 1, de 01/03/94

## EC3:3
Instrument: Emenda Constitucional nº 3, de 17 de março de 1993
Context: -

- path `` [inForce] Art. 3º
  words: A eliminação do adicional ao imposto de renda, de competência dos Estados, decorrente desta Emenda Constitucional, somente produzirá efeitos a partir de 1.º de janeiro de 1996, reduzindo-se a correspondente alíquota, pelo menos, a dois e meio por cento no exercício financeiro de 1995.

## EC3:4
Instrument: Emenda Constitucional nº 3, de 17 de março de 1993
Context: -

- path `` [inForce] Art. 4º
  words: A eliminação do imposto sobre vendas a varejo de combustíveis líquidos e gasosos, de competência dos Municípios, decorrente desta Emenda Constitucional, somente produzirá efeitos a partir de 1.º de janeiro de 1996, reduzindo-se a correspondente alíquota, pelo menos, a um e meio por cento no exercício financeiro de 1995.

## EC3:5
Instrument: Emenda Constitucional nº 3, de 17 de março de 1993
Context: -

- path `` [inForce] Art. 5º
  words: Até 31 de dezembro de 1999, os Estados, o Distrito Federal e os Municípios somente poderão emitir títulos da dívida pública no montante necessário ao refinanciamento do principal devidamente atualizado de suas obrigações, representadas por essa espécie de títulos, ressalvado o disposto no art. 33, parágrafo único, do Ato das Disposições Constitucionais Transitórias.
  citation `art. 33, parágrafo único` → ADCT:33 pu (explicit)

## EC3:6
Instrument: Emenda Constitucional nº 3, de 17 de março de 1993
Context: -

- path `` [inForce] Art. 6º
  words: Revogam-se o inciso IV e o § 4.º do art. 156 da Constituição Federal.
  citation `§ 4.º do art. 156`: revocation (Constituição Federal)
  citation `inciso IV`: revocation (a revoking clause cites what it revokes)

## EC4:único
Instrument: Emenda Constitucional nº 4, de 14 de setembro de 1993
Context: -

- path `` [inForce] Artigo único AMENDING (writes text into the Constitution; do not encode)
  words: O art. 16 da Constituição Federal passa a vigorar com a seguinte redação:
  citation `art. 16`: revocation (Constituição Federal passa a vigorar com a seguinte redação:)

## EC5:único
Instrument: Emenda Constitucional nº 5, de 15 de agosto de 1995
Context: -

- path `` [inForce] Artigo único AMENDING (writes text into the Constitution; do not encode)
  words: O parágrafo 2º do art. 25 da Constituição Federal passa a vigorar com a seguinte redação:
  citation `parágrafo 2º do art. 25`: revocation (Constituição Federal passa a vigorar com a seguinte redação:)

## EC6:1
Instrument: Emenda Constitucional nº 6, de 15 de agosto de 1995
Context: -

- path `` [inForce] Art.1º AMENDING (writes text into the Constitution; do not encode)
  words: O inciso IX do art. 170 e o § 1º do art. 176 da Constituição Federal passam a vigorar com a seguinte redação:
  citation `inciso IX do art. 170`: revocation (an amending clause cites what it rewrites (executed; its text is in the Constitution))
  citation `§ 1º do art. 176`: revocation (Constituição Federal passam a vigorar com a seguinte redação:)

## EC6:2
Instrument: Emenda Constitucional nº 6, de 15 de agosto de 1995
Context: -

- path `` [inForce] Art.2º
  words: Fica incluído o seguinte art. 246 no Título IX - "Das Disposições Constitucionais Gerais": "Art.246. É vedada a adoção de medida provisória na regulamentação de artigo da Constituição cuja redação tenha sido alterada por meio de emenda promulgada a partir de 1995."
  citation `art. 246` → CF:246 caput (explicit)
  citation `Art.246` → CF:246 caput (explicit)

## EC6:3
Instrument: Emenda Constitucional nº 6, de 15 de agosto de 1995
Context: -

- path `` [inForce] Art. 3º
  words: Fica revogado o art. 171 da Constituição Federal.
  citation `art. 171`: revocation (Constituição Federal)

## EC7:1
Instrument: Emenda Constitucional nº 7, de 15 de agosto de 1995
Context: -

- path `` [inForce] Art. 1º AMENDING (writes text into the Constitution; do not encode)
  words: O art. 178 da Constituição Federal passa a vigorar com a seguinte redação:
  citation `art. 178`: revocation (Constituição Federal passa a vigorar com a seguinte redação:)

## EC7:2
Instrument: Emenda Constitucional nº 7, de 15 de agosto de 1995
Context: -

- path `` [inForce] Art. 2º
  words: Fica incluído o seguinte art. 246 no Título IX - "Das Disposições Constitucionais Gerais": "Art. 246. É vedada a adoção de medida provisória na regulamentação de artigo da Constituição cuja redação tenha sido alterada por meio de emenda promulgada a partir de 1995."
  citation `art. 246` → CF:246 caput (explicit)
  citation `Art. 246` → CF:246 caput (explicit)

## EC8:1
Instrument: Emenda Constitucional nº 8, de 15 de agosto de 1995
Context: -

- path `` [inForce] Art.1º AMENDING (writes text into the Constitution; do not encode)
  words: O inciso XI e a alínea "a" do inciso XII do art. 21 da Constituição Federal passam a vigorar com a seguinte redação:
  citation `inciso XI`: revocation (an amending clause cites what it rewrites (executed; its text is in the Constitution))

## EC8:2
Instrument: Emenda Constitucional nº 8, de 15 de agosto de 1995
Context: -

- path `` [inForce] Art. 2º
  words: É vedada a adoção de medida provisória para regulamentar o disposto no inciso XI do art. 21 com a redação dada por esta emenda constitucional.
  citation `inciso XI do art. 21` → CF:21 XI (explicit)

## EC9:1
Instrument: Emenda Constitucional nº 9, de 09 de novembro de 1995
Context: -

- path `` [inForce] Art.1º AMENDING (writes text into the Constitution; do not encode)
  words: O § 1º do art. 177 da Constituição Federal passa a vigorar com a seguinte redação:
  citation `§ 1º do art. 177`: revocation (Constituição Federal passa a vigorar com a seguinte redação:)

## EC9:2
Instrument: Emenda Constitucional nº 9, de 09 de novembro de 1995
Context: -

- path `` [inForce] Art. 2º AMENDING (writes text into the Constitution; do not encode)
  words: Inclua-se um parágrafo, a ser enumerado como § 2º com a redação seguinte, passando o atual § 2º para § 3º, no art. 177 da Constituição Federal:
  citation `art. 177`: revocation (Constituição Federal:)
  citation `§ 2º`: revocation (an amending clause cites what it rewrites (executed; its text is in the Constitution))
  citation `§ 2º`: revocation (an amending clause cites what it rewrites (executed; its text is in the Constitution))
  citation `§ 3º`: revocation (an amending clause cites what it rewrites (executed; its text is in the Constitution))

## EC9:3
Instrument: Emenda Constitucional nº 9, de 09 de novembro de 1995
Context: -

- path `` [inForce] Art. 3º
  words: É vedada a adoção de medida provisória para a regulamentação da matéria prevista nos incisos I a IV e dos §§ 1º e 2º do art. 177 da Constituição Federal.
  citation `§§ 1º e 2º do art. 177` → CF:177 p1, CF:177 p2 (explicit)
  citation `incisos I a IV` → CF:177 I, CF:177 II, CF:177 III, CF:177 IV (contextual)

## EC10:1
Instrument: Emenda Constitucional nº 10, de 04 de março de 1996
Context: -

- path `` [inForce] Art. 1º AMENDING (writes text into the Constitution; do not encode)
  words: O art. 71 do Ato das Disposições Constitucionais Transitórias passa a vigorar com a seguinte redação:
  citation `art. 71`: revocation (Ato das Disposições Constitucionais Transitórias passa a vigorar com a seguinte)

## EC10:2
Instrument: Emenda Constitucional nº 10, de 04 de março de 1996
Context: -

- path `` [inForce] Art. 2º AMENDING (writes text into the Constitution; do not encode)
  words: O art. 72 do Ato das Disposições Constitucionais Transitórias passa a vigorar com a seguinte redação:
  citation `art. 72`: revocation (Ato das Disposições Constitucionais Transitórias passa a vigorar com a seguinte)

## EC10:3
Instrument: Emenda Constitucional nº 10, de 04 de março de 1996
Context: -

- path `` [inForce] Art. 3º
  words: Esta Emenda Constitucional entra em vigor na data de sua publicação.

## EC11:1
Instrument: Emenda Constitucional nº 11, de 30 de abril de 1996
Context: -

- path `` [inForce] Art. 1º AMENDING (writes text into the Constitution; do not encode)
  words: São acrescentados ao art. 207 da Constituição Federal dois parágrafos com a seguinte redação:
  citation `art. 207`: revocation (Constituição Federal dois parágrafos com a seguinte redação:)

## EC11:2
Instrument: Emenda Constitucional nº 11, de 30 de abril de 1996
Context: -

- path `` [inForce] Art. 2º
  words: Esta Emenda entra em vigor na data de sua publicação.

## EC12:único
Instrument: Emenda Constitucional nº 12, de 15 de agosto de 1996
Context: -

- path `` [inForce] Artigo único AMENDING (writes text into the Constitution; do not encode)
  words: Inclui o art. 74 no ADCT.
  citation `art. 74`: revocation (an amending clause cites what it rewrites (executed; its text is in the Constitution))

## EC13:único
Instrument: Emenda Constitucional nº 13, de 21 de agosto de 1996
Context: -

- path `` [inForce] Artigo único AMENDING (writes text into the Constitution; do not encode)
  words: O inciso II do art. 192 da Constituição Federal passa a vigorar com a seguinte redação:
  citation `inciso II do art. 192`: revocation (Constituição Federal passa a vigorar com a seguinte redação:)

## EC14:1
Instrument: Emenda Constitucional nº 14, de 12 de setembro de 1996
Context: -

- path `` [inForce] Art. 1º AMENDING (writes text into the Constitution; do not encode)
  words: É acrescentada no inciso VII do art. 34, da Constituição Federal, a alínea "e":
  citation `inciso VII do art. 34`: revocation (Constituição Federal, a alínea)

## EC14:2
Instrument: Emenda Constitucional nº 14, de 12 de setembro de 1996
Context: -

- path `` [inForce] Art. 2º AMENDING (writes text into the Constitution; do not encode)
  words: É dada nova redação aos incisos I e II do art. 208 da Constituição Federal:
  citation `incisos I e II do art. 208`: revocation (Constituição Federal:)

## EC14:3
Instrument: Emenda Constitucional nº 14, de 12 de setembro de 1996
Context: -

- path `` [inForce] Art. 3º AMENDING (writes text into the Constitution; do not encode)
  words: É dada nova redação aos §§ 1º e 2º do art. 211 da Constituição Federal e nele são inseridos mais dois parágrafos:
  citation `§§ 1º e 2º do art. 211`: revocation (Constituição Federal e nele são inseridos mais dois parágrafos:)

## EC14:4
Instrument: Emenda Constitucional nº 14, de 12 de setembro de 1996
Context: -

- path `` [inForce] Art. 4º AMENDING (writes text into the Constitution; do not encode)
  words: É dada nova redação ao § 5º do art. 212 da Constituição Federal:
  citation `§ 5º do art. 212`: revocation (Constituição Federal:)

## EC14:5
Instrument: Emenda Constitucional nº 14, de 12 de setembro de 1996
Context: -

- path `` [inForce] Art. 5º
  words: É alterado o art. 60 do ADCT e nele são inseridos novos parágrafos, passando o artigo a ter a seguinte redação: "Art 60. Nos dez primeiros anos da promulgação desta emenda, os Estados, o Distrito Federal e os Municípios destinarão não menos de sessenta por cento dos recursos a que se refere o caput do art. 212 da Constituição Federal, a manutenção e ao desenvolvimento do ensino fundamental, com o objetivo de assegurar a universalização de seu atendimento e a remuneração condigna do magistério. § 1º A distribuição de responsabilidades e recursos entre os estados e seus municípios a ser concretizada com parte dos recursos definidos neste artigo, na forma do disposto no art. 211 da Constituição Federal, e assegurada mediante a criação, no âmbito de cada Estado e do Distrito Federal, de um fundo de manutenção e desenvolvimento do ensino fundamental e de valorização do magistério, de natureza contábil. § 2º O Fundo referido no parágrafo anterior será constituído por, pelo menos, quinze por cento dos recursos a que se referem os arts. 155, inciso II; 158, inciso IV; e 159, inciso I, alíneas "a" e "b"; e inciso II, da Constituição Federal, e será distribuído entre cada Estado e seus Municípios, proporcionalmente ao número de alunos nas respectivas redes de ensino fundamental. § 3º A União complementará os recursos dos Fundos a que se refere o § 1º, sempre que, em cada Estado e no Distrito Federal, seu valor por aluno não alcançar o mínimo definido nacionalmente. § 4º A União, os Estados, o Distrito Federal e os Municípios ajustarão progressivamente, em um prazo de cinco anos, suas contribuições ao Fundo, de forma a garantir um valor por aluno correspondente a um padrão mínimo de qualidade de ensino, definido nacionalmente. § 5º Uma proporção não inferior a sessenta por cento dos recursos de cada Fundo referido no § 1º será destinada ao pagamento dos professores do ensino fundamental em efetivo exercício no magistério. § 6º A União aplicará na erradicação do analfabetismo e na manutenção e no desenvolvimento do ensino fundamental, inclusive na complementação a que se refere o § 3º, nunca menos que o equivalente a trinta por cento dos recursos a que se refere o caput do art. 212 da Constituição Federal. § 7º A lei disporá sobre a organização dos Fundos, a distribuição proporcional de seus recursos, sua fiscalização e controle, bem como sobre a forma de cálculo do valor mínimo nacional por aluno.'
  citation `art. 60` → CF:60 caput (explicit)

## EC14:6
Instrument: Emenda Constitucional nº 14, de 12 de setembro de 1996
Context: -

- path `` [inForce] Art. 6º
  words: Esta emenda entra em vigor a primeiro de janeiro do ano subseqüente ao de sua promulgação.

## EC15:único
Instrument: Emenda Constitucional nº 15, de 12 de setembro de 1996
Context: -

- path `` [inForce] Artigo único AMENDING (writes text into the Constitution; do not encode)
  words: O § 4º do art. 18 da Constituição Federal passa a vigorar com a seguinte redação:
  citation `§ 4º do art. 18`: revocation (Constituição Federal passa a vigorar com a seguinte redação:)

## EC16:1
Instrument: Emenda Constitucional nº 16, de 04 de junho de 1997
Context: -

- path `` [inForce] Art. 1º AMENDING (writes text into the Constitution; do not encode)
  words: O § 5º do art. 14, ao caput do art. 28, o inciso II do art. 29, o caput do art. 77 e o art. 82 da Constituição Federal passam a vigorar com a seginte redação:.
  citation `§ 5º do art. 14`: revocation (an amending clause cites what it rewrites (executed; its text is in the Constitution))
  citation `caput do art. 28`: revocation (an amending clause cites what it rewrites (executed; its text is in the Constitution))
  citation `inciso II do art. 29`: revocation (an amending clause cites what it rewrites (executed; its text is in the Constitution))
  citation `caput do art. 77`: revocation (an amending clause cites what it rewrites (executed; its text is in the Constitution))
  citation `art. 82`: revocation (Constituição Federal passam a vigorar com a seginte redação:)

## EC16:2
Instrument: Emenda Constitucional nº 16, de 04 de junho de 1997
Context: -

- path `` [inForce] Art. 2º
  words: Esta emenda constitucional entra em vigor na data de sua publicação.

## EC17:1
Instrument: Emenda Constitucional nº 17, de 22 de novembro de 1997
Context: -

- path `` [inForce] Art. 1º AMENDING (writes text into the Constitution; do not encode)
  words: O caput do art. 71 do Ato das Disposições Constitucionais Transitórias passa a vigorar com a seguinte redação:
  citation `caput do art. 71`: revocation (Ato das Disposições Constitucionais Transitórias passa a vigorar com a seguinte)

## EC17:2
Instrument: Emenda Constitucional nº 17, de 22 de novembro de 1997
Context: -

- path `` [inForce] Art. 2º AMENDING (writes text into the Constitution; do not encode)
  words: O inciso V do art. 72 do Ato das Disposições Constitucionais Transitórias passa a vigorar com a seguinte redação
  citation `inciso V do art. 72`: revocation (Ato das Disposições Constitucionais Transitórias passa a vigorar com a seguinte)

## EC17:3
Instrument: Emenda Constitucional nº 17, de 22 de novembro de 1997
Context: -

- path `` [inForce] Art. 3º
  words: A União repassará aos Municípios, do produto da arrecadação do Imposto sobre a Renda e Proventos de qualquer natureza, tal como considerado na constituição dos fundos de que trata o art. 159, I, da Constituição, excluída a parcela referida no art. 72, I, do Ato das Disposições Constitucionais Transitórias, os seguintes percentuais:
  citation `art. 159, I` → CF:159 I (explicit)
  citation `art. 72, I` → ADCT:72 I (explicit)
- path `I` [inForce] I -
  words: um inteiro e cinqüenta e seis centésimos por cento, no período de 01/07/1997 a 31/12/1997;
- path `II` [inForce] II -
  words: um inteiro e oitocentos e setenta e cinco milésimos por cento, no período de 01/01/1998 a 31/12/1998;
- path `III` [inForce] III -
  words: dois inteiros e cinco décimos por cento, no período de 01/01/1999 a 31/12/1999.
- path `pu` [inForce] Parágrafo único
  words: O repasse dos recursos de que trata este artigo obedecerá a mesma periodicidade e aos mesmos critérios de repartição e normas adotadas no Fundo de Participação dos Municípios, observado o disposto no art. 160 da Constituição.
  citation `art. 160` → CF:160 caput (explicit)

## EC17:4
Instrument: Emenda Constitucional nº 17, de 22 de novembro de 1997
Context: -

- path `` [inForce] Art. 4º
  words: Os efeitos do disposto nos arts. 71 e 72 do Ato das Disposições Constitucionais Transitórias, com a redação dada pelos arts. 1º e 2º desta emenda, são retroativos a 01/07/1997.
  citation `arts. 71 e 72` → ADCT:71 caput, ADCT:72 caput (explicit)
  citation `arts. 1º e 2º` → EC17:1 caput, EC17:2 caput (explicit)
- path `pu` [inForce] Parágrafo único
  words: As parcelas de recursos destinados ao Fundo de Estabilização Fiscal e entregues na forma do art. 159, I, da Constituição, no período compreendido entre 01/07/1997 e a data de promulgação desta emenda, serão deduzidas das cotas subseqüentes, limitada a dedução a um décimo do valor total entregue em cada mês.
  citation `art. 159, I` → CF:159 I (explicit)

## EC17:5
Instrument: Emenda Constitucional nº 17, de 22 de novembro de 1997
Context: -

- path `` [inForce] Art. 5º
  words: Observado o disposto no artigo anterior, a União aplicará as disposições do art. 3º desta emenda retroativamente a 01/07/1997.
  citation `art. 3º` → EC17:3 caput (explicit)
  citation `artigo anterior` → EC17:4 caput (previousArticle)

## EC17:6
Instrument: Emenda Constitucional nº 17, de 22 de novembro de 1997
Context: -

- path `` [inForce] Art. 6º
  words: Esta Emenda Constitucional entra em vigor na data de sua publicação.

## EC18:1
Instrument: Emenda Constitucional nº 18, de 5 de fevereiro de 1998
Context: -

- path `` [inForce] Art. 1º AMENDING (writes text into the Constitution; do not encode)
  words: O art. 37, inciso XV, da Constituição passa a vigorar com a seguinte redação:
  citation `art. 37, inciso XV`: revocation (Constituição passa a vigorar com a seguinte redação:)

## EC18:2
Instrument: Emenda Constitucional nº 18, de 5 de fevereiro de 1998
Context: -

- path `` [inForce] Art. 2º.
  words: A seção II do Capítulo VII do Título III da Constituição passa a denominar-se "DOS SERVIDORES PÚBLICOS" e a Seção III do Capítulo VII do Título III da Constituição Federal passa a denominar-se "DOS MILITARES DOS ESTADOS, DO DISTRITO FEDERAL E DOS TERRITÓRIOS", dando-se ao art. 42 a seguinte redação: "Art. 42 Os membros das Policias Militares e Corpos de Bombeiros Militares, instituições organizadas com base na hierarquia e disciplina, são militares dos Estados, do Distrito Federal e dos Territórios. § 1º. Aplicam-se aos militares dos Estados, do Distrito Federal e dos Territórios, além do que vier a ser fixado em lei, as disposições do art. 14, §. 8º; do art. 40, §. 3º; e do art. 142, §§ 2º. e 3º., cabendo a lei estadual específica dispor sobre as matérias do art. 142, 3º, inciso X, sendo as patentes dos oficiais conferidas pelos respectivos Governadores. § 2º. Aos militares dos Estados, do Distrito Federal e dos Territórios e a seus pensionistas, aplica-se o disposto no art. 40, §§ 4º. e 5º; e aos militares do Distrito Federal e dos Territórios, o disposto no art. 40, § 6º ".

## EC18:3
Instrument: Emenda Constitucional nº 18, de 5 de fevereiro de 1998
Context: -

- path `` [inForce] Art. 3º. AMENDING (writes text into the Constitution; do not encode)
  words: O inciso II do § 1º. do art. 61 da Constituição passa a vigorar com as seguintes alterações:
  citation `art. 61`: revocation (Constituição passa a vigorar com as seguintes alterações:)
  citation `inciso II do § 1º`: revocation (an amending clause cites what it rewrites (executed; its text is in the Constitution))

## EC18:4
Instrument: Emenda Constitucional nº 18, de 5 de fevereiro de 1998
Context: -

- path `` [inForce] Art. 4º. AMENDING (writes text into the Constitution; do not encode)
  words: Acrescente-se o § 3º. ao art. 142 da Constituição:
  citation `art. 142`: revocation (Constituição:)
  citation `§ 3º`: revocation (an amending clause cites what it rewrites (executed; its text is in the Constitution))

## EC18:5
Instrument: Emenda Constitucional nº 18, de 5 de fevereiro de 1998
Context: -

- path `` [inForce] Art. 5º
  words: Esta Emenda Constitucional entra em vigor na data de sua publicação.

## EC19:1
Instrument: Emenda Constitucional nº 19, de 04 de junho de 1998
Context: -

- path `` [inForce] Art. 1º AMENDING (writes text into the Constitution; do not encode)
  words: Os incisos XIV e XXII do art. 21 e XXVII do art. 22 da Constituição Federal passam a vigorar com a seguinte redação:
  citation `incisos XIV e XXII do art. 21`: revocation (an amending clause cites what it rewrites (executed; its text is in the Constitution))
  citation `art. 22`: revocation (Constituição Federal passam a vigorar com a seguinte redação:)

## EC19:2
Instrument: Emenda Constitucional nº 19, de 04 de junho de 1998
Context: -

- path `` [inForce] Art. 2º AMENDING (writes text into the Constitution; do not encode)
  words: O § 2º do art. 27 e os incisos V e VI do art. 29 da Constituição Federal passam a vigorar com a seguinte redação, inserindo-se § 2º no art. 28 e renumerando-se para § 1º o atual parágrafo único:
  citation `§ 2º do art. 27`: revocation (an amending clause cites what it rewrites (executed; its text is in the Constitution))
  citation `incisos V e VI do art. 29`: revocation (Constituição Federal passam a vigorar com a seguinte redação, inserindo-)
  citation `§ 2º no art. 28`: revocation (an amending clause cites what it rewrites (executed; its text is in the Constitution))
  citation `§ 1º`: revocation (an amending clause cites what it rewrites (executed; its text is in the Constitution))
  citation `parágrafo único`: revocation (an amending clause cites what it rewrites (executed; its text is in the Constitution))

## EC19:3
Instrument: Emenda Constitucional nº 19, de 04 de junho de 1998
Context: -

- path `` [inForce] Art. 3º AMENDING (writes text into the Constitution; do not encode)
  words: O caput, os incisos I, II, V, VII, X, XI, XIII, XIV, XV, XVI, XVII e XIX e o § 3º do art. 37 da Constituição Federal passam a vigorar com a seguinte redação, acrescendo-se ao artigo os §§ 7º a 9º:
  citation `§ 3º do art. 37`: revocation (Constituição Federal passam a vigorar com a seguinte redação, acrescendo)
  citation `caput`: revocation (an amending clause cites what it rewrites (executed; its text is in the Constitution))
  citation `incisos I, II, V, VII, X, XI, XIII, XIV, XV, XVI, XVII e XIX`: revocation (an amending clause cites what it rewrites (executed; its text is in the Constitution))
  citation `§§ 7º a 9º`: revocation (an amending clause cites what it rewrites (executed; its text is in the Constitution))

## EC19:4
Instrument: Emenda Constitucional nº 19, de 04 de junho de 1998
Context: -

- path `` [inForce] Art. 4º AMENDING (writes text into the Constitution; do not encode)
  words: O caput do art. 38 da Constituição Federal passa a vigorar com a seguinte redação:
  citation `caput do art. 38`: revocation (Constituição Federal passa a vigorar com a seguinte redação:)

## EC19:5
Instrument: Emenda Constitucional nº 19, de 04 de junho de 1998
Context: -

- path `` [inForce] Art. 5º AMENDING (writes text into the Constitution; do not encode)
  words: O art. 39 da Constituição Federal passa a vigorar com a seguinte redação:
  citation `art. 39`: revocation (Constituição Federal passa a vigorar com a seguinte redação:)

## EC19:6
Instrument: Emenda Constitucional nº 19, de 04 de junho de 1998
Context: -

- path `` [inForce] Art. 6º AMENDING (writes text into the Constitution; do not encode)
  words: O art. 41 da Constituição Federal passa a vigorar com a seguinte redação:
  citation `art. 41`: revocation (Constituição Federal passa a vigorar com a seguinte redação:)

## EC19:7
Instrument: Emenda Constitucional nº 19, de 04 de junho de 1998
Context: -

- path `` [inForce] Art. 7º AMENDING (writes text into the Constitution; do not encode)
  words: O art. 48 da Constituição Federal passa a vigorar acrescido do seguinte inciso XV:
  citation `art. 48`: revocation (Constituição Federal passa a vigorar acrescido do seguinte inciso XV:)
  citation `inciso XV`: revocation (an amending clause cites what it rewrites (executed; its text is in the Constitution))

## EC19:8
Instrument: Emenda Constitucional nº 19, de 04 de junho de 1998
Context: -

- path `` [inForce] Art. 8º AMENDING (writes text into the Constitution; do not encode)
  words: Os incisos VII e VIII do art. 49 da Constituição Federal passam a vigorar com a seguinte redação:
  citation `incisos VII e VIII do art. 49`: revocation (Constituição Federal passam a vigorar com a seguinte redação:)

## EC19:9
Instrument: Emenda Constitucional nº 19, de 04 de junho de 1998
Context: -

- path `` [inForce] Art. 9º AMENDING (writes text into the Constitution; do not encode)
  words: O inciso IV do art. 51 da Constituição Federal passa a vigorar com a seguinte redação:
  citation `inciso IV do art. 51`: revocation (Constituição Federal passa a vigorar com a seguinte redação:)

## EC19:10
Instrument: Emenda Constitucional nº 19, de 04 de junho de 1998
Context: -

- path `` [inForce] Art. 10. AMENDING (writes text into the Constitution; do not encode)
  words: O inciso XIII do art. 52 da Constituição Federal passa a vigorar com a seguinte redação:
  citation `inciso XIII do art. 52`: revocation (Constituição Federal passa a vigorar com a seguinte redação:)

## EC19:11
Instrument: Emenda Constitucional nº 19, de 04 de junho de 1998
Context: -

- path `` [inForce] Art. 11. AMENDING (writes text into the Constitution; do not encode)
  words: O § 7º do art. 57 da Constituição Federal passa a vigorar com a seguinte redação:
  citation `§ 7º do art. 57`: revocation (Constituição Federal passa a vigorar com a seguinte redação:)

## EC19:12
Instrument: Emenda Constitucional nº 19, de 04 de junho de 1998
Context: -

- path `` [inForce] Art. 12. AMENDING (writes text into the Constitution; do not encode)
  words: O parágrafo único do art. 70 da Constituição Federal passa a vigorar com a seguinte redação:
  citation `parágrafo único do art. 70`: revocation (Constituição Federal passa a vigorar com a seguinte redação:)

## EC19:13
Instrument: Emenda Constitucional nº 19, de 04 de junho de 1998
Context: -

- path `` [inForce] Art. 13. AMENDING (writes text into the Constitution; do not encode)
  words: O inciso V do art. 93, o inciso III do art. 95 e a alínea b do inciso II do art. 96 da Constituição Federal passam a vigorar com a seguinte redação:
  citation `inciso V do art. 93`: revocation (an amending clause cites what it rewrites (executed; its text is in the Constitution))
  citation `inciso III do art. 95`: revocation (an amending clause cites what it rewrites (executed; its text is in the Constitution))
  citation `alínea b do inciso II do art. 96`: revocation (Constituição Federal passam a vigorar com a seguinte redação:)

## EC19:14
Instrument: Emenda Constitucional nº 19, de 04 de junho de 1998
Context: -

- path `` [inForce] Art. 14. AMENDING (writes text into the Constitution; do not encode)
  words: O § 2º do art. 127 da Constituição Federal passa a vigorar com a seguinte redação:
  citation `§ 2º do art. 127`: revocation (Constituição Federal passa a vigorar com a seguinte redação:)

## EC19:15
Instrument: Emenda Constitucional nº 19, de 04 de junho de 1998
Context: -

- path `` [inForce] Art. 15. AMENDING (writes text into the Constitution; do not encode)
  words: A alínea c do inciso I do § 5º do art. 128 da Constituição Federal passa a vigorar com a seguinte redação:
  citation `alínea c do inciso I do § 5º do art. 128`: revocation (Constituição Federal passa a vigorar com a seguinte redação:)

## EC19:16
Instrument: Emenda Constitucional nº 19, de 04 de junho de 1998
Context: -

- path `` [inForce] Art. 16.
  words: A Seção II do Capítulo IV do Título IV da Constituição Federal passa a denominar-se "DA ADVOCACIA PÚBLICA".

## EC19:17
Instrument: Emenda Constitucional nº 19, de 04 de junho de 1998
Context: -

- path `` [inForce] Art. 17. AMENDING (writes text into the Constitution; do not encode)
  words: O art. 132 da Constituição Federal passa a vigorar com a seguinte redação:
  citation `art. 132`: revocation (Constituição Federal passa a vigorar com a seguinte redação:)

## EC19:18
Instrument: Emenda Constitucional nº 19, de 04 de junho de 1998
Context: -

- path `` [inForce] Art. 18. AMENDING (writes text into the Constitution; do not encode)
  words: O art. 135 da Constituição Federal passa a vigorar com a seguinte redação:
  citation `art. 135`: revocation (Constituição Federal passa a vigorar com a seguinte redação:)

## EC19:19
Instrument: Emenda Constitucional nº 19, de 04 de junho de 1998
Context: -

- path `` [inForce] Art. 19. AMENDING (writes text into the Constitution; do not encode)
  words: O § 1º e seu inciso III e os §§ 2º e 3º do art. 144 da Constituição Federal passam a vigorar com a seguinte redação, inserindo-se no artigo § 9º:
  citation `§§ 2º e 3º do art. 144`: revocation (Constituição Federal passam a vigorar com a seguinte redação, inserindo-)
  citation `§ 1º`: revocation (an amending clause cites what it rewrites (executed; its text is in the Constitution))
  citation `inciso III`: revocation (an amending clause cites what it rewrites (executed; its text is in the Constitution))
  citation `§ 9º`: revocation (an amending clause cites what it rewrites (executed; its text is in the Constitution))

## EC19:20
Instrument: Emenda Constitucional nº 19, de 04 de junho de 1998
Context: -

- path `` [inForce] Art. 20. AMENDING (writes text into the Constitution; do not encode)
  words: O caput do art. 167 da Constituição Federal passa a vigorar acrescido de inciso X, com a seguinte redação:
  citation `caput do art. 167`: revocation (Constituição Federal passa a vigorar acrescido de inciso X, com a seguin)
  citation `inciso X`: revocation (an amending clause cites what it rewrites (executed; its text is in the Constitution))

## EC19:21
Instrument: Emenda Constitucional nº 19, de 04 de junho de 1998
Context: -

- path `` [inForce] Art. 21. AMENDING (writes text into the Constitution; do not encode)
  words: O art. 169 da Constituição Federal passa a vigorar com a seguinte redação:
  citation `art. 169`: revocation (Constituição Federal passa a vigorar com a seguinte redação:)

## EC19:22
Instrument: Emenda Constitucional nº 19, de 04 de junho de 1998
Context: -

- path `` [inForce] Art. 22. AMENDING (writes text into the Constitution; do not encode)
  words: O § 1º do art. 173 da Constituição Federal passa a vigorar com a seguinte redação:
  citation `§ 1º do art. 173`: revocation (Constituição Federal passa a vigorar com a seguinte redação:)

## EC19:23
Instrument: Emenda Constitucional nº 19, de 04 de junho de 1998
Context: -

- path `` [inForce] Art. 23. AMENDING (writes text into the Constitution; do not encode)
  words: O inciso V do art. 206 da Constituição Federal passa a vigorar com a seguinte redação:
  citation `inciso V do art. 206`: revocation (Constituição Federal passa a vigorar com a seguinte redação:)

## EC19:24
Instrument: Emenda Constitucional nº 19, de 04 de junho de 1998
Context: -

- path `` [inForce] Art. 24. AMENDING (writes text into the Constitution; do not encode)
  words: O art. 241 da Constituição Federal passa a vigorar com a seguinte redação:
  citation `art. 241`: revocation (Constituição Federal passa a vigorar com a seguinte redação:)

## EC19:25
Instrument: Emenda Constitucional nº 19, de 04 de junho de 1998
Context: -

- path `` [inForce] Art. 25.
  words: Até a instituição do fundo a que se refere o inciso XIV do art. 21 da Constituição Federal, compete à União manter os atuais compromissos financeiros com a prestação de serviços públicos do Distrito Federal.
  citation `inciso XIV do art. 21` → CF:21 XIV (explicit)

## EC19:26
Instrument: Emenda Constitucional nº 19, de 04 de junho de 1998
Context: -

- path `` [inForce] Art. 26.
  words: No prazo de dois anos da promulgação desta Emenda, as entidades da administração indireta terão seus estatutos revistos quanto à respectiva natureza jurídica, tendo em conta a finalidade e as competências efetivamente executadas.

## EC19:27
Instrument: Emenda Constitucional nº 19, de 04 de junho de 1998
Context: -

- path `` [inForce] Art. 27.
  words: O Congresso Nacional, dentro de cento e vinte dias da promulgação desta Emenda, elaborará lei de defesa do usuário de serviços públicos.

## EC19:28
Instrument: Emenda Constitucional nº 19, de 04 de junho de 1998
Context: -

- path `` [inForce] Art. 28.
  words: É assegurado o prazo de dois anos de efetivo exercício para aquisição da estabilidade aos atuais servidores em estágio probatório, sem prejuízo da avaliação a que se refere o § 4º do art. 41 da Constituição Federal.
  citation `§ 4º do art. 41` → CF:41 p4 (explicit)

## EC19:29
Instrument: Emenda Constitucional nº 19, de 04 de junho de 1998
Context: -

- path `` [inForce] Art. 29.
  words: Os subsídios, vencimentos, remuneração, proventos da aposentadoria e pensões e quaisquer outras espécies remuneratórias adequar-se-ão, a partir da promulgação desta Emenda, aos limites decorrentes da Constituição Federal, não se admitindo a percepção de excesso a qualquer título.

## EC19:30
Instrument: Emenda Constitucional nº 19, de 04 de junho de 1998
Context: -

- path `` [inForce] Art. 30.
  words: O projeto de lei complementar a que se refere o art. 163 da Constituição Federal será apresentado pelo Poder Executivo ao Congresso Nacional no prazo máximo de cento e oitenta dias da promulgação desta Emenda.
  citation `art. 163` → CF:163 caput (explicit)

## EC19:31
Instrument: Emenda Constitucional nº 19, de 04 de junho de 1998
Context: -

- path `` [inForce] Art. 31.
  words: A pessoa que revestiu a condição de servidor público federal da administração direta, autárquica ou fundacional, de servidor municipal ou de integrante da carreira de policial, civil ou militar, dos ex-Territórios Federais do Amapá e de Roraima e que, comprovadamente, encontrava-se no exercício de suas funções, prestando serviço à administração pública dos ex-Territórios ou de prefeituras neles localizadas, na data em que foram transformados em Estado, ou a condição de servidor ou de policial, civil ou militar, admitido pelos Estados do Amapá e de Roraima, entre a data de sua transformação em Estado e outubro de 1993, bem como a pessoa que comprove ter mantido, nesse período, relação ou vínculo funcional, de caráter efetivo ou não, ou relação ou vínculo empregatício, estatutário ou de trabalho com a administração pública dos ex-Territórios, dos Estados ou das prefeituras neles localizadas ou com empresa pública ou sociedade de economia mista que haja sido constituída pelo ex-Território ou pela União para atuar no âmbito do ex-Território Federal, inclusive as extintas, poderão integrar, mediante opção, quadro em extinção da administração pública federal.
  notes: Redação dada pela Emenda Constitucional nº 98, de 2017
- path `p1` [inForce] § 1º
  words: O enquadramento referido no caput deste artigo, para os servidores, para os policiais, civis ou militares, e para as pessoas que tenham revestido essa condição, entre a transformação e a instalação dos Estados em outubro de 1993, dar-se-á no cargo em que foram originariamente admitidos ou em cargo equivalente.
  notes: Redação dada pela Emenda Constitucional nº 98, de 2017
  citation `caput` → EC19:31 caput (sameArticle)
- path `p2` [inForce] § 2º
  words: Os integrantes da carreira policial militar a que se refere o caput continuarão prestando serviços aos respectivos Estados, na condição de cedidos, submetidos às disposições estatutárias a que estão sujeitas as corporações das respectivas Polícias Militares, observados as atribuições de função compatíveis com seu grau hierárquico e o direito às devidas promoções.
  notes: Redação dada pela Emenda Constitucional nº 79, de 2014
  citation `caput` → EC19:31 caput (sameArticle)
- path `p3` [inForce] § 3º
  words: As pessoas a que se referem este artigo prestarão serviços aos respectivos Estados ou a seus Municípios, na condição de servidores cedidos, sem ônus para o cessionário, até seu aproveitamento em órgão ou entidade da administração federal direta, autárquica ou fundacional, podendo os Estados, por conta e delegação da União, adotar os procedimentos necessários à cessão de servidores a seus Municípios.
  notes: Redação dada pela Emenda Constitucional nº 98, de 2017
- path `p4` [inForce] § 4º
  words: Para fins do disposto no caput deste artigo, são meios probatórios de relação ou vínculo funcional, empregatício, estatutário ou de trabalho, independentemente da existência de vínculo atual, além dos admitidos em lei:
  notes: Incluído pela Emenda Constitucional nº 98, de 2017
  citation `caput` → EC19:31 caput (sameArticle)
- path `p4/I` [inForce] I -
  words: o contrato, o convênio, o ajuste ou o ato administrativo por meio do qual a pessoa tenha revestido a condição de profissional, empregado, servidor público, prestador de serviço ou trabalhador e tenha atuado ou desenvolvido atividade laboral diretamente com o ex-Território, o Estado ou a prefeitura neles localizada, inclusive mediante a interveniência de cooperativa;
  notes: Incluído pela Emenda Constitucional nº 98, de 2017
- path `p4/II` [inForce] II -
  words: a retribuição, a remuneração ou o pagamento documentado ou formalizado, à época, mediante depósito em conta-corrente bancária ou emissão de ordem de pagamento, de recibo, de nota de empenho ou de ordem bancária em que se identifique a administração pública do ex-Território, do Estado ou de prefeitura neles localizada como fonte pagadora ou origem direta dos recursos, assim como aquele realizado à conta de recursos oriundos de fundo de participação ou de fundo especial, inclusive em proveito do pessoal integrante das tabelas especiais.
  notes: Incluído pela Emenda Constitucional nº 98, de 2017
- path `p5` [inForce] § 5º
  words: Além dos meios probatórios de que trata o § 4º deste artigo, sem prejuízo daqueles admitidos em lei, o enquadramento referido no caput deste artigo dependerá de a pessoa ter mantido relação ou vínculo funcional, empregatício, estatutário ou de trabalho com o ex-Território ou o Estado que o tenha sucedido por, pelo menos, noventa dias.
  notes: Incluído pela Emenda Constitucional nº 98, de 2017
  citation `§ 4º` → EC19:31 p4 (sameArticle)
  citation `caput` → EC19:31 caput (sameArticle)
- path `p6` [inForce] § 6º
  words: As pessoas a que se referem este artigo, para efeito de exercício em órgão ou entidade da administração pública estadual ou municipal dos Estados do Amapá e de Roraima, farão jus à percepção de todas as gratificações e dos demais valores que componham a estrutura remuneratória dos cargos em que tenham sido enquadradas, vedando-se reduzi-los ou suprimi-los por motivo de cessão ao Estado ou a seu Município.
  notes: Incluído pela Emenda Constitucional nº 98, de 2017

## EC19:32
Instrument: Emenda Constitucional nº 19, de 04 de junho de 1998
Context: -

- path `` [inForce] Art. 32. AMENDING (writes text into the Constitution; do not encode)
  words: A Constituição Federal passa a vigorar acrescida do seguinte artigo:

## EC19:33
Instrument: Emenda Constitucional nº 19, de 04 de junho de 1998
Context: -

- path `` [inForce] Art. 33.
  words: Consideram-se servidores não estáveis, para os fins do art. 169, § 3º, II, da Constituição Federal aqueles admitidos na administração direta, autárquica e fundacional sem concurso público de provas ou de provas e títulos após o dia 5 de outubro de 1983.
  citation `art. 169, § 3º, II` → CF:169 p3/II (explicit)

## EC19:34
Instrument: Emenda Constitucional nº 19, de 04 de junho de 1998
Context: -

- path `` [inForce] Art. 34.
  words: Esta Emenda Constitucional entra em vigor na data de sua promulgação.

## EC20:1
Instrument: Emenda Constitucional nº 20, de 15 de dezembro de 1998
Context: -

- path `` [inForce] Art. 1º AMENDING (writes text into the Constitution; do not encode)
  words: A Constituição Federal passa a vigorar com as seguintes alterações:

## EC20:2
Instrument: Emenda Constitucional nº 20, de 15 de dezembro de 1998
Context: -

- path `` [inForce] Art. 2º AMENDING (writes text into the Constitution; do not encode)
  words: A Constituição Federal, nas Disposições Constitucionais Gerais, é acrescida dos seguintes artigos:

## EC20:3
Instrument: Emenda Constitucional nº 20, de 15 de dezembro de 1998
Context: -

- path `` [inForce] Art. 3º
  words: É assegurada a concessão de aposentadoria e pensão, a qualquer tempo, aos servidores públicos e aos segurados do regime geral de previdência social, bem como aos seus dependentes, que, até a data da publicação desta Emenda, tenham cumprido os requisitos para a obtenção destes benefícios, com base nos critérios da legislação então vigente.
- path `p1` [inForce] § 1º
  words: O servidor de que trata este artigo, que tenha completado as exigências para aposentadoria integral e que opte por permanecer em atividade fará jus à isenção da contribuição previdenciária até completar as exigências para aposentadoria contidas no art. 40, § 1º, III, "a", da Constituição Federal.
  citation `art. 40, § 1º, III, "a"` → CF:40 p1/III/a (explicit) [target MISSING: found by the program]
- path `p2` [inForce] § 2º
  words: Os proventos da aposentadoria a ser concedida aos servidores públicos referidos no "caput", em termos integrais ou proporcionais ao tempo de serviço já exercido até a data de publicação desta Emenda, bem como as pensões de seus dependentes, serão calculados de acordo com a legislação em vigor à época em que foram atendidas as prescrições nela estabelecidas para a concessão destes benefícios ou nas condições da legislação vigente.
  citation `caput` → EC20:3 caput (sameArticle)
- path `p3` [inForce] § 3º
  words: São mantidos todos os direitos e garantias assegurados nas disposições constitucionais vigentes à data de publicação desta Emenda aos servidores e militares, inativos e pensionistas, aos anistiados e aos ex-combatentes, assim como àqueles que já cumpriram, até aquela data, os requisitos para usufruírem tais direitos, observado o disposto no art. 37, XI, da Constituição Federal.
  citation `art. 37, XI` → CF:37 XI (explicit)

## EC20:4
Instrument: Emenda Constitucional nº 20, de 15 de dezembro de 1998
Context: -

- path `` [inForce] Art. 4º
  words: Observado o disposto no art. 40, § 10, da Constituição Federal, o tempo de serviço considerado pela legislação vigente para efeito de aposentadoria, cumprido até que a lei discipline a matéria, será contado como tempo de contribuição.
  citation `art. 40, § 10` → CF:40 p10 (explicit)

## EC20:5
Instrument: Emenda Constitucional nº 20, de 15 de dezembro de 1998
Context: -

- path `` [inForce] Art. 5º
  words: O disposto no art. 202, § 3º, da Constituição Federal, quanto à exigência de paridade entre a contribuição da patrocinadora e a contribuição do segurado, terá vigência no prazo de dois anos a partir da publicação desta Emenda, ou, caso ocorra antes, na data de publicação da lei complementar a que se refere o § 4º do mesmo artigo.
  citation `art. 202, § 3º` → CF:202 p3 (explicit)
  citation `§ 4º` → CF:202 p4 (possessive)

## EC20:6
Instrument: Emenda Constitucional nº 20, de 15 de dezembro de 1998
Context: -

- path `` [inForce] Art. 6º
  words: As entidades fechadas de previdência privada patrocinadas por entidades públicas, inclusive empresas públicas e sociedades de economia mista, deverão rever, no prazo de dois anos, a contar da publicação desta Emenda, seus planos de benefícios e serviços, de modo a ajustá-los atuarialmente a seus ativos, sob pena de intervenção, sendo seus dirigentes e os de suas respectivas patrocinadoras responsáveis civil e criminalmente pelo descumprimento do disposto neste artigo.

## EC20:7
Instrument: Emenda Constitucional nº 20, de 15 de dezembro de 1998
Context: -

- path `` [inForce] Art. 7º
  words: Os projetos das leis complementares previstas no art. 202 da Constituição Federal deverão ser apresentados ao Congresso Nacional no prazo máximo de noventa dias após a publicação desta Emenda.
  citation `art. 202` → CF:202 caput (explicit)

## EC20:8
Instrument: Emenda Constitucional nº 20, de 15 de dezembro de 1998
Context: -

- path `` [revoked] Art. 8º
  words: 
  notes: Revogado pela Emenda Constitucional nº 41, de 19.12.2003
- path `I` [revoked] I -
  words: 
  notes: Revogado pela Emenda Constitucional nº 41, de 19.12.2003
- path `II` [revoked] II -
  words: 
  notes: Revogado pela Emenda Constitucional nº 41, de 19.12.2003
- path `III` [revoked] III -
  words: 
  notes: Revogado pela Emenda Constitucional nº 41, de 19.12.2003
- path `III/a` [revoked] a)
  words: 
  notes: Revogado pela Emenda Constitucional nº 41, de 19.12.2003
- path `III/b` [revoked] b)
  words: 
  notes: Revogado pela Emenda Constitucional nº 41, de 19.12.2003
- path `p1` [revoked] § 1º
  words: 
  notes: Revogado pela Emenda Constitucional nº 41, de 19.12.2003
- path `p1/I` [revoked] I -
  words: 
  notes: Revogado pela Emenda Constitucional nº 41, de 19.12.2003
- path `p1/I/a` [revoked] a)
  words: 
  notes: Revogado pela Emenda Constitucional nº 41, de 19.12.2003
- path `p1/I/b` [revoked] b)
  words: 
  notes: Revogado pela Emenda Constitucional nº 41, de 19.12.2003
- path `p1/II` [revoked] II -
  words: 
  notes: Revogado pela Emenda Constitucional nº 41, de 19.12.2003
- path `p2` [revoked] § 2º
  words: 
  notes: Revogado pela Emenda Constitucional nº 41, de 19.12.2003
- path `p3` [revoked] § 3º
  words: 
  notes: Revogado pela Emenda Constitucional nº 41, de 19.12.2003
- path `p4` [revoked] § 4º
  words: 
  notes: Revogado pela Emenda Constitucional nº 41, de 19.12.2003
- path `p5` [revoked] § 5º
  words: 
  notes: Revogado pela Emenda Constitucional nº 41, de 19.12.2003

## EC20:9
Instrument: Emenda Constitucional nº 20, de 15 de dezembro de 1998
Context: -

- path `` [revoked] Art. 9º
  words: 
  notes: Revogado pela Emenda Constitucional nº 103, de 2019
- path `I` [revoked] I -
  words: 
  notes: Revogado pela Emenda Constitucional nº 103, de 2019
- path `II` [revoked] II -
  words: 
  notes: Revogado pela Emenda Constitucional nº 103, de 2019
- path `II/a` [revoked] a)
  words: 
  notes: Revogado pela Emenda Constitucional nº 103, de 2019
- path `p1` [revoked] § 1º
  words: 
  notes: Revogado pela Emenda Constitucional nº 103, de 2019
- path `p1/I` [revoked] I -
  words: 
  notes: Revogado pela Emenda Constitucional nº 103, de 2019
- path `p1/I/a` [revoked] a)
  words: 
  notes: Revogado pela Emenda Constitucional nº 103, de 2019
- path `p1/I/b` [revoked] b)
  words: 
  notes: Revogado pela Emenda Constitucional nº 103, de 2019
- path `p1/II` [revoked] II -
  words: 
  notes: Revogado pela Emenda Constitucional nº 103, de 2019
- path `p2` [revoked] § 2º
  words: 
  notes: Revogado pela Emenda Constitucional nº 103, de 2019

## EC20:10
Instrument: Emenda Constitucional nº 20, de 15 de dezembro de 1998
Context: -

- path `` [revoked] Art. 10
  words: 
  notes: Revogado pela Emenda Constitucional nº 41, de 19.12.2003

## EC20:11
Instrument: Emenda Constitucional nº 20, de 15 de dezembro de 1998
Context: -

- path `` [inForce] Art. 11
  words: A vedação prevista no art. 37, § 10, da Constituição Federal, não se aplica aos membros de poder e aos inativos, servidores e militares, que, até a publicação desta Emenda, tenham ingressado novamente no serviço público por concurso público de provas ou de provas e títulos, e pelas demais formas previstas na Constituição Federal, sendo-lhes proibida a percepção de mais de uma aposentadoria pelo regime de previdência a que se refere o art. 40 da Constituição Federal, aplicando-se-lhes, em qualquer hipótese, o limite de que trata o § 11 deste mesmo artigo.
  citation `art. 37, § 10` → CF:37 p10 (explicit)
  citation `art. 40` → CF:40 caput (explicit)
  citation `§ 11` → CF:40 p11 (possessive)

## EC20:12
Instrument: Emenda Constitucional nº 20, de 15 de dezembro de 1998
Context: -

- path `` [inForce] Art. 12
  words: Até que produzam efeitos as leis que irão dispor sobre as contribuições de que trata o art. 195 da Constituição Federal, são exigíveis as estabelecidas em lei, destinadas ao custeio da seguridade social e dos diversos regimes previdenciários.
  citation `art. 195` → CF:195 caput (explicit)

## EC20:13
Instrument: Emenda Constitucional nº 20, de 15 de dezembro de 1998
Context: -

- path `` [revoked] Art. 13
  words: 
  notes: Revogado pela Emenda Constitucional nº 103, de 2019

## EC20:14
Instrument: Emenda Constitucional nº 20, de 15 de dezembro de 1998
Context: -

- path `` [inForce] Art. 14
  words: O limite máximo para o valor dos benefícios do regime geral de previdência social de que trata o art. 201 da Constituição Federal é fixado em R$ 1.200,00 (um mil e duzentos reais), devendo, a partir da data da publicação desta Emenda, ser reajustado de forma a preservar, em caráter permanente, seu valor real, atualizado pelos mesmos índices aplicados aos benefícios do regime geral de previdência social.
  citation `art. 201` → CF:201 caput (explicit)

## EC20:15
Instrument: Emenda Constitucional nº 20, de 15 de dezembro de 1998
Context: -

- path `` [revoked] Art. 15
  words: 
  notes: Revogado pela Emenda Constitucional nº 103, de 2019

## EC20:16
Instrument: Emenda Constitucional nº 20, de 15 de dezembro de 1998
Context: -

- path `` [inForce] Art. 16
  words: Esta Emenda Constitucional entra em vigor na data de sua publicação.

## EC20:17
Instrument: Emenda Constitucional nº 20, de 15 de dezembro de 1998
Context: -

- path `` [inForce] Art. 17
  words: Revoga-se o inciso II do § 2º do art. 153 da Constituição Federal.
  citation `inciso II do § 2º do art. 153`: revocation (Constituição Federal)

## EC21:1
Instrument: Emenda Constitucional nº 21, de 18 de março de 1999
Context: -

- path `` [inForce] Art. 1º AMENDING (writes text into the Constitution; do not encode)
  words: Fica incluído o art. 75 no Ato das Disposições Constitucionais Transitórias, com a seguinte redação:
  citation `art. 75`: revocation (Ato das Disposições Constitucionais Transitórias, com a seguinte redação:)

## EC21:2
Instrument: Emenda Constitucional nº 21, de 18 de março de 1999
Context: -

- path `` [inForce] Art. 2º
  words: Esta Emenda entra em vigor na data de sua publicação.

## EC22:1
Instrument: Emenda Constitucional nº 22, de 18 de março de 1999
Context: -

- path `` [inForce] Art. 1o AMENDING (writes text into the Constitution; do not encode)
  words: É acrescentado ao art. 98 da Constituição Federal o seguinte parágrafo único:
  citation `art. 98`: revocation (Constituição Federal o seguinte parágrafo único:)
  citation `parágrafo único`: revocation (an amending clause cites what it rewrites (executed; its text is in the Constitution))

## EC22:2
Instrument: Emenda Constitucional nº 22, de 18 de março de 1999
Context: -

- path `` [inForce] Art. 2o AMENDING (writes text into the Constitution; do not encode)
  words: A alínea "i" do inciso I do art. 102 da Constituição Federal passa a vigorar com a seguinte redação:

## EC22:3
Instrument: Emenda Constitucional nº 22, de 18 de março de 1999
Context: -

- path `` [inForce] Art. 3º AMENDING (writes text into the Constitution; do not encode)
  words: A alínea "c" do inciso I do art. 105 da Constituição Federal passa a vigorar com a seguinte redação:

## EC22:4
Instrument: Emenda Constitucional nº 22, de 18 de março de 1999
Context: -

- path `` [inForce] Art. 4o
  words: Esta Emenda Constitucional entra em vigor na data de sua publicação.

## EC23:1
Instrument: Emenda Constitucional nº 23, de 2 de setembro de 1999
Context: -

- path `` [inForce] Art. 1o AMENDING (writes text into the Constitution; do not encode)
  words: Os arts. 12, 52, 84, 91, 102 e 105 da Constituição Federal, passam a vigorar com as seguintes alterações:
  citation `arts. 12, 52, 84, 91, 102 e 105`: revocation (Constituição Federal, passam a vigorar com as seguintes alterações:)

## EC23:2
Instrument: Emenda Constitucional nº 23, de 2 de setembro de 1999
Context: -

- path `` [inForce] Art. 2o
  words: Esta Emenda Constitucional entra em vigor na data de sua publicação.

## EC24:1
Instrument: Emenda Constitucional nº 24, de 9 de dezembro de 1999
Context: -

- path `` [inForce] Art. 1º AMENDING (writes text into the Constitution; do not encode)
  words: Os arts. 111, 112, 113, 115 e 116 da Constituição Federal passam a vigorar com a seguinte redação:
  notes: Revogado | Revogado | Revogado | Revogado
  citation `arts. 111, 112, 113, 115 e 116`: revocation (Constituição Federal passam a vigorar com a seguinte redação:)

## EC24:2
Instrument: Emenda Constitucional nº 24, de 9 de dezembro de 1999
Context: -

- path `` [inForce] Art. 2º
  words: É assegurado o cumprimento dos mandatos dos atuais ministros classistas temporários do Tribunal Superior do Trabalho e dos atuais juizes classistas temporários dos Tribunais Regionais do Trabalho e das Juntas de Conciliação e Julgamento.

## EC24:3
Instrument: Emenda Constitucional nº 24, de 9 de dezembro de 1999
Context: -

- path `` [inForce] Art. 3º
  words: Esta Emenda Constitucional entra em vigor na data de sua publicação.

## EC24:4
Instrument: Emenda Constitucional nº 24, de 9 de dezembro de 1999
Context: -

- path `` [inForce] Art. 4º
  words: Revoga-se o art. 117 da Constituição Federal.
  citation `art. 117`: revocation (Constituição Federal)

## EC25:1
Instrument: Emenda Constitucional nº 25, de 14 de fevereiro de 2000
Context: -

- path `` [inForce] Art. 1o AMENDING (writes text into the Constitution; do not encode)
  words: O inciso VI do art. 29 da Constituição Federal passa a vigorar com a seguinte redação:
  citation `inciso VI do art. 29`: revocation (Constituição Federal passa a vigorar com a seguinte redação:)

## EC25:2
Instrument: Emenda Constitucional nº 25, de 14 de fevereiro de 2000
Context: -

- path `` [inForce] Art. 2o AMENDING (writes text into the Constitution; do not encode)
  words: A Constituição Federal passa a vigorar acrescida do seguinte art. 29-A:
  citation `art. 29-A`: revocation (an amending clause cites what it rewrites (executed; its text is in the Constitution))

## EC25:3
Instrument: Emenda Constitucional nº 25, de 14 de fevereiro de 2000
Context: -

- path `` [inForce] Art. 3o
  words: Esta Emenda Constitucional entra em vigor em 1o de janeiro de 2001.

## EC26:1
Instrument: Emenda Constitucional nº 26, de 14 de fevereiro de 2000
Context: -

- path `` [inForce] Art. 1o AMENDING (writes text into the Constitution; do not encode)
  words: O art. 6o da Constituição Federal passa a vigorar com a seguinte redação:
  citation `art. 6o`: revocation (Constituição Federal passa a vigorar com a seguinte redação:)

## EC26:2
Instrument: Emenda Constitucional nº 26, de 14 de fevereiro de 2000
Context: -

- path `` [inForce] Art. 2o
  words: Esta Emenda Constitucional entra em vigor na data de sua publicação.

## EC27:1
Instrument: Emenda Constitucional nº 27, de 21 de março de 2000
Context: -

- path `` [inForce] Art. 1o AMENDING (writes text into the Constitution; do not encode)
  words: É incluído o art. 76 ao Ato das Disposições Constitucionais Transitórias, com a seguinte redação:
  citation `art. 76`: revocation (Ato das Disposições Constitucionais Transitórias, com a seguinte redação:)

## EC27:2
Instrument: Emenda Constitucional nº 27, de 21 de março de 2000
Context: -

- path `` [inForce] Art. 2o
  words: Esta Emenda Constitucional entra em vigor na data de sua publicação.

## EC28:1
Instrument: Emenda Constitucional nº 28, de 25 de maio de 2000
Context: -

- path `` [inForce] Art. 1o AMENDING (writes text into the Constitution; do not encode)
  words: O inciso XXIX do art. 7o da Constituição Federal passa a vigorar com a seguinte redação:
  notes: Revogada | Revogada
  citation `inciso XXIX do art. 7o`: revocation (Constituição Federal passa a vigorar com a seguinte redação:)

## EC28:2
Instrument: Emenda Constitucional nº 28, de 25 de maio de 2000
Context: -

- path `` [inForce] Art. 2o
  words: Revoga-se o art. 233 da Constituição Federal.
  citation `art. 233`: revocation (Constituição Federal)

## EC28:3
Instrument: Emenda Constitucional nº 28, de 25 de maio de 2000
Context: -

- path `` [inForce] Art. 3o
  words: Esta Emenda Constitucional entra em vigor na data de sua publicação.

## EC29:1
Instrument: Emenda Constitucional nº 29, de 13 de setembro de 2000
Context: -

- path `` [inForce] Art. 1º AMENDING (writes text into the Constitution; do not encode)
  words: A alínea e do inciso VII do art. 34 passa a vigorar com a seguinte redação:
  citation `alínea e do inciso VII do art. 34`: revocation (an amending clause cites what it rewrites (executed; its text is in the Constitution))

## EC29:2
Instrument: Emenda Constitucional nº 29, de 13 de setembro de 2000
Context: -

- path `` [inForce] Art. 2º AMENDING (writes text into the Constitution; do not encode)
  words: O inciso III do art. 35 passa a vigorar com a seguinte redação:
  citation `inciso III do art. 35`: revocation (an amending clause cites what it rewrites (executed; its text is in the Constitution))

## EC29:3
Instrument: Emenda Constitucional nº 29, de 13 de setembro de 2000
Context: -

- path `` [inForce] Art. 3º AMENDING (writes text into the Constitution; do not encode)
  words: O § 1º do art. 156 da Constituição Federal passa a vigorar com a seguinte redação:
  citation `§ 1º do art. 156`: revocation (Constituição Federal passa a vigorar com a seguinte redação:)

## EC29:4
Instrument: Emenda Constitucional nº 29, de 13 de setembro de 2000
Context: -

- path `` [inForce] Art. 4º AMENDING (writes text into the Constitution; do not encode)
  words: O parágrafo único do art. 160 passa a vigorar com a seguinte redação:
  citation `parágrafo único do art. 160`: revocation (an amending clause cites what it rewrites (executed; its text is in the Constitution))

## EC29:5
Instrument: Emenda Constitucional nº 29, de 13 de setembro de 2000
Context: -

- path `` [inForce] Art. 5º AMENDING (writes text into the Constitution; do not encode)
  words: O inciso IV do art. 167 passa a vigorar com a seguinte redação:
  citation `inciso IV do art. 167`: revocation (an amending clause cites what it rewrites (executed; its text is in the Constitution))

## EC29:6
Instrument: Emenda Constitucional nº 29, de 13 de setembro de 2000
Context: -

- path `` [inForce] Art. 6º AMENDING (writes text into the Constitution; do not encode)
  words: O art. 198 passa a vigorar acrescido dos seguintes §§ 2º e 3º, numerando-se o atual parágrafo único como § 1º:
  citation `art. 198`: revocation (an amending clause cites what it rewrites (executed; its text is in the Constitution))
  citation `§§ 2º e 3º`: revocation (an amending clause cites what it rewrites (executed; its text is in the Constitution))
  citation `parágrafo único`: revocation (an amending clause cites what it rewrites (executed; its text is in the Constitution))
  citation `§ 1º`: revocation (an amending clause cites what it rewrites (executed; its text is in the Constitution))

## EC29:7
Instrument: Emenda Constitucional nº 29, de 13 de setembro de 2000
Context: -

- path `` [inForce] Art. 7º AMENDING (writes text into the Constitution; do not encode)
  words: O Ato das Disposições Constitucionais Transitórias passa a vigorar acrescido do seguinte art. 77:
  citation `art. 77`: revocation (an amending clause cites what it rewrites (executed; its text is in the Constitution))

## EC29:8
Instrument: Emenda Constitucional nº 29, de 13 de setembro de 2000
Context: -

- path `` [inForce] Art. 8º
  words: Esta Emenda Constitucional entra em vigor na data de sua publicação.

## EC30:1
Instrument: Emenda Constitucional nº 30, de 13 de setembro de 2000
Context: -

- path `` [inForce] Art. 1º AMENDING (writes text into the Constitution; do not encode)
  words: O art. 100 da Constituição Federal passa a vigorar com a seguinte redação:
  citation `art. 100`: revocation (Constituição Federal passa a vigorar com a seguinte redação:)

## EC30:2
Instrument: Emenda Constitucional nº 30, de 13 de setembro de 2000
Context: -

- path `` [inForce] Art. 2º AMENDING (writes text into the Constitution; do not encode)
  words: É acrescido, no Ato das Disposições Constitucionais Transitórias, o art. 78, com a seguinte redação:
  citation `art. 78`: revocation (an amending clause cites what it rewrites (executed; its text is in the Constitution))

## EC30:3
Instrument: Emenda Constitucional nº 30, de 13 de setembro de 2000
Context: -

- path `` [inForce] Art. 3º
  words: Esta Emenda Constitucional entra em vigor na data de sua publicação.

## EC31:1
Instrument: Emenda Constitucional nº 31, de 14 de dezembro de 2000
Context: -

- path `` [inForce] Art. 1º AMENDING (writes text into the Constitution; do not encode)
  words: A Constituição Federal, no Ato das Disposições Constitucionais Transitórias, é acrescida dos seguintes artigos:

## EC31:2
Instrument: Emenda Constitucional nº 31, de 14 de dezembro de 2000
Context: -

- path `` [inForce] Art. 2º
  words: esta Emenda Constitucional entra em vigor na data de sua publicação.

## EC32:1
Instrument: Emenda Constitucional nº 32, de 11 de setembro de 2001
Context: -

- path `` [inForce] Art. 1º AMENDING (writes text into the Constitution; do not encode)
  words: Os arts. 48, 57, 61, 62, 64, 66, 84, 88 e 246 da Constituição Federal passam a vigorar com as seguintes alterações:
  citation `arts. 48, 57, 61, 62, 64, 66, 84, 88 e 246`: revocation (Constituição Federal passam a vigorar com as seguintes alterações:)

## EC32:2
Instrument: Emenda Constitucional nº 32, de 11 de setembro de 2001
Context: -

- path `` [inForce] Art. 2º
  words: As medidas provisórias editadas em data anterior à da publicação desta emenda continuam em vigor até que medida provisória ulterior as revogue explicitamente ou até deliberação definitiva do Congresso Nacional.

## EC32:3
Instrument: Emenda Constitucional nº 32, de 11 de setembro de 2001
Context: -

- path `` [inForce] Art. 3º
  words: Esta Emenda Constitucional entra em vigor na data de sua publicação.

## EC33:1
Instrument: Emenda Constitucional nº 33, de 11 de dezembro de 2001
Context: -

- path `` [inForce] Art. 1º AMENDING (writes text into the Constitution; do not encode)
  words: O Art. 149 da Constituição Federal passa a vigorar acrescido dos seguintes parágrafos, renumerando-se o atual parágrafo único para § 1º:
  citation `Art. 149`: revocation (Constituição Federal passa a vigorar acrescido dos seguintes parágrafos,)
  citation `parágrafo único`: revocation (an amending clause cites what it rewrites (executed; its text is in the Constitution))
  citation `§ 1º`: revocation (an amending clause cites what it rewrites (executed; its text is in the Constitution))

## EC33:2
Instrument: Emenda Constitucional nº 33, de 11 de dezembro de 2001
Context: -

- path `` [inForce] Art. 2º AMENDING (writes text into the Constitution; do not encode)
  words: O art. 155 da Constituição Federal passa a vigorar com as seguintes alterações:
  citation `art. 155`: revocation (Constituição Federal passa a vigorar com as seguintes alterações:)

## EC33:3
Instrument: Emenda Constitucional nº 33, de 11 de dezembro de 2001
Context: -

- path `` [inForce] Art. 3º AMENDING (writes text into the Constitution; do not encode)
  words: O art. 177 da Constituição Federal passa a vigorar acrescido do seguinte parágrafo:
  citation `art. 177`: revocation (Constituição Federal passa a vigorar acrescido do seguinte parágrafo:)

## EC33:4
Instrument: Emenda Constitucional nº 33, de 11 de dezembro de 2001
Context: -

- path `` [inForce] Art. 4º
  words: Enquanto não entrar em vigor a lei complementar de que trata o art. 155, § 2º, XII, h, da Constituição Federal, os Estados e o Distrito Federal, mediante convênio celebrado nos termos do § 2º, XII, g, do mesmo artigo, fixarão normas para regular provisoriamente a matéria.
  citation `art. 155, § 2º, XII, h` → CF:155 p2/XII/h (explicit)
  citation `§ 2º` → CF:155 p2/XII/g (possessive)

## EC33:5
Instrument: Emenda Constitucional nº 33, de 11 de dezembro de 2001
Context: -

- path `` [inForce] Art. 5º
  words: Esta Emenda Constitucional entra em vigor na data de sua promulgação.

## EC34:1
Instrument: Emenda Constitucional nº 34, de 13 de dezembro de 2001
Context: -

- path `` [inForce] Art. 1º AMENDING (writes text into the Constitution; do not encode)
  words: A alínea c do inciso XVI do art. 37 da Constituição Federal passa a vigorar com a seguinte redação:
  citation `alínea c do inciso XVI do art. 37`: revocation (Constituição Federal passa a vigorar com a seguinte redação:)

## EC34:2
Instrument: Emenda Constitucional nº 34, de 13 de dezembro de 2001
Context: -

- path `` [inForce] Art. 2º
  words: Esta Emenda Constitucional entra em vigor na data de sua publicação.

## EC35:1
Instrument: Emenda Constitucional nº 35, de 20 de dezembro de 2001
Context: -

- path `` [inForce] Art. 1º AMENDING (writes text into the Constitution; do not encode)
  words: O art. 53 da Constituição Federal passa a vigorar com as seguintes alterações:
  citation `art. 53`: revocation (Constituição Federal passa a vigorar com as seguintes alterações:)

## EC35:2
Instrument: Emenda Constitucional nº 35, de 20 de dezembro de 2001
Context: -

- path `` [inForce] Art. 2º
  words: Esta Emenda Constitucional entra em vigor na data de sua publicação.

## EC36:1
Instrument: Emenda Constitucional nº 36, de 28 de maio de 2002
Context: -

- path `` [inForce] Art. 1º AMENDING (writes text into the Constitution; do not encode)
  words: O art. 222 da Constituição Federal passa a vigorar com a seguinte redação:
  citation `art. 222`: revocation (Constituição Federal passa a vigorar com a seguinte redação:)

## EC36:2
Instrument: Emenda Constitucional nº 36, de 28 de maio de 2002
Context: -

- path `` [inForce] Art. 2º
  words: Esta Emenda Constitucional entra em vigor na data de sua publicação.

## EC37:1
Instrument: Emenda Constitucional nº 37, de 12 de junho de 2002
Context: -

- path `` [inForce] Art. 1º AMENDING (writes text into the Constitution; do not encode)
  words: O art. 100 da Constituição Federal passa a vigorar acrescido do seguinte § 4º, renumerando-se os subseqüentes:
  citation `art. 100`: revocation (Constituição Federal passa a vigorar acrescido do seguinte § 4º, renumer)
  citation `§ 4º`: revocation (an amending clause cites what it rewrites (executed; its text is in the Constitution))

## EC37:2
Instrument: Emenda Constitucional nº 37, de 12 de junho de 2002
Context: -

- path `` [inForce] Art. 2º AMENDING (writes text into the Constitution; do not encode)
  words: O § 3º do art. 156 da Constituição Federal passa a vigorar com a seguinte redação:
  citation `§ 3º do art. 156`: revocation (Constituição Federal passa a vigorar com a seguinte redação:)

## EC37:3
Instrument: Emenda Constitucional nº 37, de 12 de junho de 2002
Context: -

- path `` [inForce] Art. 3º AMENDING (writes text into the Constitution; do not encode)
  words: O Ato das Disposições Constitucionais Transitórias passa a vigorar acrescido dos seguintes arts. 84, 85, 86, 87 e 88:
  citation `arts. 84, 85, 86, 87 e 88`: revocation (an amending clause cites what it rewrites (executed; its text is in the Constitution))

## EC37:4
Instrument: Emenda Constitucional nº 37, de 12 de junho de 2002
Context: -

- path `` [inForce] Art. 4º
  words: Esta Emenda Constitucional entra em vigor na data de sua publicação.

## EC38:1
Instrument: Emenda Constitucional nº 38, de 12 de junho de 2002
Context: -

- path `` [inForce] Art. 1º AMENDING (writes text into the Constitution; do not encode)
  words: O Ato das Disposições Constitucionais Transitórias passa a vigorar acrescido do seguinte art. 89:
  citation `art. 89`: revocation (an amending clause cites what it rewrites (executed; its text is in the Constitution))

## EC38:2
Instrument: Emenda Constitucional nº 38, de 12 de junho de 2002
Context: -

- path `` [inForce] Art. 2º
  words: Esta Emenda Constitucional entra em vigor na data de sua publicação.

## EC39:1
Instrument: Emenda Constitucional nº 39, de 19 de dezembro de 2002
Context: -

- path `` [inForce] Art. 1º AMENDING (writes text into the Constitution; do not encode)
  words: A Constituição Federal passa a vigorar acrescida do seguinte art. 149-A:
  citation `art. 149-A`: revocation (an amending clause cites what it rewrites (executed; its text is in the Constitution))

## EC39:2
Instrument: Emenda Constitucional nº 39, de 19 de dezembro de 2002
Context: -

- path `` [inForce] Art. 2º
  words: Esta Emenda Constitucional entra em vigor na data de sua publicação.

## EC40:1
Instrument: Emenda Constitucional nº 40, de 29 de maio de 2003
Context: -

- path `` [inForce] Art. 1° AMENDING (writes text into the Constitution; do not encode)
  words: O inciso V do art. 163 da Constituição Federal passa a vigorar com a seguinte redação:
  citation `inciso V do art. 163`: revocation (Constituição Federal passa a vigorar com a seguinte redação:)

## EC40:2
Instrument: Emenda Constitucional nº 40, de 29 de maio de 2003
Context: -

- path `` [inForce] Art. 2° AMENDING (writes text into the Constitution; do not encode)
  words: O art. 192 da Constituição Federal passa a vigorar com a seguinte redação:
  notes: Revogado | Revogado | Revogado | Revogado | Revogado | Revogado | Revogado | Revogado | Revogado | Revogado | Revogado | Revogado | Revogado
  citation `art. 192`: revocation (Constituição Federal passa a vigorar com a seguinte redação:)

## EC40:3
Instrument: Emenda Constitucional nº 40, de 29 de maio de 2003
Context: -

- path `` [inForce] Art. 3° AMENDING (writes text into the Constitution; do not encode)
  words: O caput do art. 52 do Ato das Disposições Constitucionais Transitórias passa a vigorar com a seguinte redação:
  citation `caput do art. 52`: revocation (Ato das Disposições Constitucionais Transitórias passa a vigorar com a seguinte)

## EC40:4
Instrument: Emenda Constitucional nº 40, de 29 de maio de 2003
Context: -

- path `` [inForce] Art. 4°
  words: Esta Emenda Constitucional entra em vigor na data de sua publicação.

## EC41:1
Instrument: Emenda Constitucional nº 41, de 19 de dezembro de 2003
Context: -

- path `` [inForce] Art. 1º AMENDING (writes text into the Constitution; do not encode)
  words: A Constituição Federal passa a vigorar com as seguintes alterações:
  notes: Vide ADIN 3133 | Vide ADIN 3133 | Vide ADIN 3133 | Vide ADIN 3133

## EC41:2
Instrument: Emenda Constitucional nº 41, de 19 de dezembro de 2003
Context: -

- path `` [inForce] Art. 2º
  words: Observado o disposto no art. 4º da Emenda Constitucional nº 20, de 15 de dezembro de 1998, é assegurado o direito de opção pela aposentadoria voluntária com proventos calculados de acordo com o art. 40, §§ 3º e 17, da Constituição Federal, àquele que tenha ingressado regularmente em cargo efetivo na Administração Pública direta, autárquica e fundacional, até a data de publicação daquela Emenda, quando o servidor, cumulativamente:
  citation `art. 4º` → EC20:4 caput (explicit)
  citation `art. 40, §§ 3º e 17` → CF:40 p3, CF:40 p17 (explicit)
- path `I` [inForce] I -
  words: tiver cinqüenta e três anos de idade, se homem, e quarenta e oito anos de idade, se mulher;
- path `II` [inForce] II -
  words: tiver cinco anos de efetivo exercício no cargo em que se der a aposentadoria;
- path `III` [inForce] III -
  words: contar tempo de contribuição igual, no mínimo, à soma de:
- path `III/a` [inForce] a)
  words: trinta e cinco anos, se homem, e trinta anos, se mulher; e
- path `III/b` [inForce] b)
  words: um período adicional de contribuição equivalente a vinte por cento do tempo que, na data de publicação daquela Emenda, faltaria para atingir o limite de tempo constante da alínea a deste inciso.
- path `p1` [inForce] § 1 º
  words: O servidor de que trata este artigo que cumprir as exigências para aposentadoria na forma do caput terá os seus proventos de inatividade reduzidos para cada ano antecipado em relação aos limites de idade estabelecidos pelo art. 40, § 1º, III, a, e § 5º da Constituição Federal, na seguinte proporção:
  citation `art. 40, § 1º, III, a, e § 5º` → CF:40 p1/III/a, CF:40 p5 (explicit) [target MISSING: found by the program]
  citation `caput` → EC41:2 caput (sameArticle)
- path `p1/I` [inForce] I -
  words: três inteiros e cinco décimos por cento, para aquele que completar as exigências para aposentadoria na forma do caput até 31 de dezembro de 2005;
  citation `caput` → EC41:2 caput (sameArticle)
- path `p1/II` [inForce] II -
  words: cinco por cento, para aquele que completar as exigências para aposentadoria na forma do caput a partir de 1º de janeiro de 2006.
  citation `caput` → EC41:2 caput (sameArticle)
- path `p2` [inForce] § 2º
  words: Aplica-se ao magistrado e ao membro do Ministério Público e de Tribunal de Contas o disposto neste artigo.
- path `p3` [inForce] § 3º
  words: Na aplicação do disposto no § 2º deste artigo, o magistrado ou o membro do Ministério Público ou de Tribunal de Contas, se homem, terá o tempo de serviço exercido até a data de publicação da Emenda Constitucional nº 20, de 15 de dezembro de 1998, contado com acréscimo de dezessete por cento, observado o disposto no § 1º deste artigo.
  citation `§ 2º` → EC41:2 p2 (sameArticle)
  citation `§ 1º` → EC41:2 p1 (sameArticle)
- path `p4` [inForce] § 4º
  words: O professor, servidor da União, dos Estados, do Distrito Federal e dos Municípios, incluídas suas autarquias e fundações, que, até a data de publicação da Emenda Constitucional nº 20, de 15 de dezembro de 1998, tenha ingressado, regularmente, em cargo efetivo de magistério e que opte por aposentar-se na forma do disposto no caput, terá o tempo de serviço exercido até a publicação daquela Emenda contado com o acréscimo de dezessete por cento, se homem, e de vinte por cento, se mulher, desde que se aposente, exclusivamente, com tempo de efetivo exercício nas funções de magistério, observado o disposto no § 1º.
  citation `caput` → EC41:2 caput (sameArticle)
  citation `§ 1º` → EC41:2 p1 (sameArticle)
- path `p5` [inForce] § 5º
  words: O servidor de que trata este artigo, que tenha completado as exigências para aposentadoria voluntária estabelecidas no caput, e que opte por permanecer em atividade, fará jus a um abono de permanência equivalente ao valor da sua contribuição previdenciária até completar as exigências para aposentadoria compulsória contidas no art. 40, § 1º, II, da Constituição Federal.
  citation `art. 40, § 1º, II` → CF:40 p1/II (explicit)
  citation `caput` → EC41:2 caput (sameArticle)
- path `p6` [inForce] § 6º
  words: Às aposentadorias concedidas de acordo com este artigo aplica-se o disposto no art. 40, § 8º, da Constituição Federal.
  citation `art. 40, § 8º` → CF:40 p8 (explicit)

## EC41:3
Instrument: Emenda Constitucional nº 41, de 19 de dezembro de 2003
Context: -

- path `` [inForce] Art. 3º
  words: É assegurada a concessão, a qualquer tempo, de aposentadoria aos servidores públicos, bem como pensão aos seus dependentes, que, até a data de publicação desta Emenda, tenham cumprido todos os requisitos para obtenção desses benefícios, com base nos critérios da legislação então vigente.
- path `p1` [inForce] § 1º
  words: O servidor de que trata este artigo que opte por permanecer em atividade tendo completado as exigências para aposentadoria voluntária e que conte com, no mínimo, vinte e cinco anos de contribuição, se mulher, ou trinta anos de contribuição, se homem, fará jus a um abono de permanência equivalente ao valor da sua contribuição previdenciária até completar as exigências para aposentadoria compulsória contidas no art. 40, § 1º, II, da Constituição Federal.
  citation `art. 40, § 1º, II` → CF:40 p1/II (explicit)
- path `p2` [inForce] § 2º
  words: Os proventos da aposentadoria a ser concedida aos servidores públicos referidos no caput, em termos integrais ou proporcionais ao tempo de contribuição já exercido até a data de publicação desta Emenda, bem como as pensões de seus dependentes, serão calculados de acordo com a legislação em vigor à época em que foram atendidos os requisitos nela estabelecidos para a concessão desses benefícios ou nas condições da legislação vigente.
  citation `caput` → EC41:3 caput (sameArticle)

## EC41:4
Instrument: Emenda Constitucional nº 41, de 19 de dezembro de 2003
Context: -

- path `` [inForce] Art. 4º
  words: Os servidores inativos e os pensionistas da União, dos Estados, do Distrito Federal e dos Municípios, incluídas suas autarquias e fundações, em gozo de benefícios na data de publicação desta Emenda, bem como os alcançados pelo disposto no seu art. 3º, contribuirão para o custeio do regime de que trata o art. 40 da Constituição Federal com percentual igual ao estabelecido para os servidores titulares de cargos efetivos.
  notes: Vide ADIN nº 3105 | Vide ADIN 3133
  citation `art. 3º` → EC41:3 caput (explicit)
  citation `art. 40` → CF:40 caput (explicit)
- path `pu` [inForce] Parágrafo único
  words: A contribuição previdenciária a que se refere o caput incidirá apenas sobre a parcela dos proventos e das pensões que supere:
  citation `caput` → EC41:4 caput (sameArticle)
- path `pu/I` [inForce] I -
  words: cinqüenta por cento do limite máximo estabelecido para os benefícios do regime geral de previdência social de que trata o art. 201 da Constituição Federal, para os servidores inativos e os pensionistas dos Estados, do Distrito Federal e dos Municípios;
  notes: Vide ADIN 3143 | Vide ADIN 3184
  citation `art. 201` → CF:201 caput (explicit)
- path `pu/II` [inForce] II -
  words: sessenta por cento do limite máximo estabelecido para os benefícios do regime geral de previdência social de que trata o art. 201 da Constituição Federal, para os servidores inativos e os pensionistas da União.
  notes: Vide ADIN 3143 | Vide ADIN 3184
  citation `art. 201` → CF:201 caput (explicit)

## EC41:5
Instrument: Emenda Constitucional nº 41, de 19 de dezembro de 2003
Context: -

- path `` [inForce] Art. 5º
  words: O limite máximo para o valor dos benefícios do regime geral de previdência social de que trata o art. 201 da Constituição Federal é fixado em R$ 2.400,00 (dois mil e quatrocentos reais), devendo, a partir da data de publicação desta Emenda, ser reajustado de forma a preservar, em caráter permanente, seu valor real, atualizado pelos mesmos índices aplicados aos benefícios do regime geral de previdência social.
  citation `art. 201` → CF:201 caput (explicit)

## EC41:6
Instrument: Emenda Constitucional nº 41, de 19 de dezembro de 2003
Context: -

- path `` [inForce] Art. 6º
  words: Ressalvado o direito de opção à aposentadoria pelas normas estabelecidas pelo art. 40 da Constituição Federal ou pelas regras estabelecidas pelo art. 2º desta Emenda, o servidor da União, dos Estados, do Distrito Federal e dos Municípios, incluídas suas autarquias e fundações, que tenha ingressado no serviço público até a data de publicação desta Emenda poderá aposentar-se com proventos integrais, que corresponderão à totalidade da remuneração do servidor no cargo efetivo em que se der a aposentadoria, na forma da lei, quando, observadas as reduções de idade e tempo de contribuição contidas no § 5º do art. 40 da Constituição Federal, vier a preencher, cumulativamente, as seguintes condições:
  citation `art. 40` → CF:40 caput (explicit)
  citation `art. 2º` → EC41:2 caput (explicit)
  citation `§ 5º do art. 40` → CF:40 p5 (explicit)
- path `I` [inForce] I -
  words: sessenta anos de idade, se homem, e cinqüenta e cinco anos de idade, se mulher;
- path `II` [inForce] II -
  words: trinta e cinco anos de contribuição, se homem, e trinta anos de contribuição, se mulher;
- path `III` [inForce] III -
  words: vinte anos de efetivo exercício no serviço público; e
- path `IV` [inForce] IV -
  words: dez anos de carreira e cinco anos de efetivo exercício no cargo em que se der a aposentadoria.
- path `pu` [revoked] Parágrafo único
  words: 
  notes: Revogado pela Emenda Constitucional nº 47, de 2005

## EC41:6-A
Instrument: Emenda Constitucional nº 41, de 19 de dezembro de 2003
Context: -

- path `` [inForce] Art. 6º-A.
  words: O servidor da União, dos Estados, do Distrito Federal e dos Municípios, incluídas suas autarquias e fundações, que tenha ingressado no serviço público até a data de publicação desta Emenda Constitucional e que tenha se aposentado ou venha a se aposentar por invalidez permanente, com fundamento no inciso I do § 1º do art. 40 da Constituição Federal, tem direito a proventos de aposentadoria calculados com base na remuneração do cargo efetivo em que se der a aposentadoria, na forma da lei, não sendo aplicáveis as disposições constantes dos §§ 3º, 8º e 17 do art. 40 da Constituição Federal.
  notes: Incluído pela Emenda Constitucional nº 70, de 2012
  citation `inciso I do § 1º do art. 40` → CF:40 p1/I (explicit)
  citation `§§ 3º, 8º e 17 do art. 40` → CF:40 p3, CF:40 p8, CF:40 p17 (explicit)
- path `pu` [inForce] Parágrafo único
  words: Aplica-se ao valor dos proventos de aposentadorias concedidas com base no caput o disposto no art. 7º desta Emenda Constitucional, observando-se igual critério de revisão às pensões derivadas dos proventos desses servidores.
  notes: Incluído pela Emenda Constitucional nº 70, de 2012
  citation `art. 7º` → EC41:7 caput (explicit)
  citation `caput` → EC41:6-A caput (sameArticle)

## EC41:7
Instrument: Emenda Constitucional nº 41, de 19 de dezembro de 2003
Context: -

- path `` [inForce] Art. 7º
  words: Observado o disposto no art. 37, XI, da Constituição Federal, os proventos de aposentadoria dos servidores públicos titulares de cargo efetivo e as pensões dos seus dependentes pagos pela União, Estados, Distrito Federal e Municípios, incluídas suas autarquias e fundações, em fruição na data de publicação desta Emenda, bem como os proventos de aposentadoria dos servidores e as pensões dos dependentes abrangidos pelo art. 3º desta Emenda, serão revistos na mesma proporção e na mesma data, sempre que se modificar a remuneração dos servidores em atividade, sendo também estendidos aos aposentados e pensionistas quaisquer benefícios ou vantagens posteriormente concedidos aos servidores em atividade, inclusive quando decorrentes da transformação ou reclassificação do cargo ou função em que se deu a aposentadoria ou que serviu de referência para a concessão da pensão, na forma da lei.
  citation `art. 37, XI` → CF:37 XI (explicit)
  citation `art. 3º` → EC41:3 caput (explicit)

## EC41:8
Instrument: Emenda Constitucional nº 41, de 19 de dezembro de 2003
Context: -

- path `` [inForce] Art. 8º
  words: Até que seja fixado o valor do subsídio de que trata o art. 37, XI, da Constituição Federal, será considerado, para os fins do limite fixado naquele inciso, o valor da maior remuneração atribuída por lei na data de publicação desta Emenda a Ministro do Supremo Tribunal Federal, a título de vencimento, de representação mensal e da parcela recebida em razão de tempo de serviço, aplicando-se como limite, nos Municípios, o subsídio do Prefeito, e nos Estados e no Distrito Federal, o subsídio mensal do Governador no âmbito do Poder Executivo, o subsídio dos Deputados Estaduais e Distritais no âmbito do Poder Legislativo e o subsídio dos Desembargadores do Tribunal de Justiça, limitado a noventa inteiros e vinte e cinco centésimos por cento da maior remuneração mensal de Ministro do Supremo Tribunal Federal a que se refere este artigo, no âmbito do Poder Judiciário, aplicável este limite aos membros do Ministério Público, aos Procuradores e aos Defensores Públicos.
  citation `art. 37, XI` → CF:37 XI (explicit)

## EC41:9
Instrument: Emenda Constitucional nº 41, de 19 de dezembro de 2003
Context: -

- path `` [inForce] Art. 9º
  words: Aplica-se o disposto no art. 17 do Ato das Disposições Constitucionais Transitórias aos vencimentos, remunerações e subsídios dos ocupantes de cargos, funções e empregos públicos da administração direta, autárquica e fundacional, dos membros de qualquer dos Poderes da União, dos Estados, do Distrito Federal e dos Municípios, dos detentores de mandato eletivo e dos demais agentes políticos e os proventos, pensões ou outra espécie remuneratória percebidos cumulativamente ou não, incluídas as vantagens pessoais ou de qualquer outra natureza.
  notes: Vide ADIN 3184
  citation `art. 17` → ADCT:17 caput (explicit)

## EC41:10
Instrument: Emenda Constitucional nº 41, de 19 de dezembro de 2003
Context: -

- path `` [inForce] Art. 10.
  words: Revogam-se o inciso IX do § 3º do art. 142 da Constituição Federal, bem como os arts. 8º e 10 da Emenda Constitucional nº 20, de 15 de dezembro de 1998.
  citation `inciso IX do § 3º do art. 142`: revocation (Constituição Federal, bem como os arts)
  citation `arts. 8º e 10`: revocation (Emenda Constitucional nº 20, de 15 de dezembro de 1998)

## EC41:11
Instrument: Emenda Constitucional nº 41, de 19 de dezembro de 2003
Context: -

- path `` [inForce] Art. 11.
  words: Esta Emenda Constitucional entra em vigor na data de sua publicação.

## EC42:1
Instrument: Emenda Constitucional nº 42, de 19 de dezembro de 2003
Context: -

- path `` [inForce] Art. 1º AMENDING (writes text into the Constitution; do not encode)
  words: Os artigos da Constituição a seguir enumerados passam a vigorar com as seguintes alterações:

## EC42:2
Instrument: Emenda Constitucional nº 42, de 19 de dezembro de 2003
Context: -

- path `` [inForce] Art. 2º AMENDING (writes text into the Constitution; do not encode)
  words: Os artigos do Ato das Disposições Constitucionais Transitórias a seguir enumerados passam a vigorar com as seguintes alterações:

## EC42:3
Instrument: Emenda Constitucional nº 42, de 19 de dezembro de 2003
Context: -

- path `` [inForce] Art. 3º AMENDING (writes text into the Constitution; do not encode)
  words: O Ato das Disposições Constitucionais Transitórias passa a vigorar acrescido dos seguintes artigos:
  notes: Vide Decreto nº 7.212, de 2010

## EC42:4
Instrument: Emenda Constitucional nº 42, de 19 de dezembro de 2003
Context: -

- path `` [inForce] Art. 4º
  words: Os adicionais criados pelos Estados e pelo Distrito Federal até a data da promulgação desta Emenda, naquilo em que estiverem em desacordo com o previsto nesta Emenda, na Emenda Constitucional nº 31, de 14 de dezembro de 2000, ou na lei complementar de que trata o art. 155, § 2º, XII, da Constituição, terão vigência, no máximo, até o prazo previsto no art. 79 do Ato das Disposições Constitucionais Transitórias.
  citation `art. 155, § 2º, XII` → CF:155 p2/XII (explicit)
  citation `art. 79` → ADCT:79 caput (explicit)

## EC42:5
Instrument: Emenda Constitucional nº 42, de 19 de dezembro de 2003
Context: -

- path `` [inForce] Art. 5º
  words: O Poder Executivo, em até sessenta dias contados da data da promulgação desta Emenda, encaminhará ao Congresso Nacional projeto de lei, sob o regime de urgência constitucional, que disciplinará os benefícios fiscais para a capacitação do setor de tecnologia da informação, que vigerão até 2019 nas condições que estiverem em vigor no ato da aprovação desta Emenda.

## EC42:6
Instrument: Emenda Constitucional nº 42, de 19 de dezembro de 2003
Context: -

- path `` [inForce] Art. 6º
  words: Fica revogado o inciso II do § 3º do art. 84 do Ato das Disposições Constitucionais Transitórias.
  citation `inciso II do § 3º do art. 84`: revocation (Ato das Disposições Constitucionais Transitórias)

## EC43:1
Instrument: Emenda Constitucional nº 43, de 15 de abril de 2004
Context: -

- path `` [inForce] Art. 1º AMENDING (writes text into the Constitution; do not encode)
  words: O caput do art. 42 do Ato das Disposições Constitucionais Transitórias passa a vigorar com a seguinte redação:
  citation `caput do art. 42`: revocation (Ato das Disposições Constitucionais Transitórias passa a vigorar com a seguinte)

## EC43:2
Instrument: Emenda Constitucional nº 43, de 15 de abril de 2004
Context: -

- path `` [inForce] Art. 2º
  words: Esta Emenda Constitucional entra em vigor na data de sua publicação.

## EC44:1
Instrument: Emenda Constitucional nº 44, de 30 de junho de 2004
Context: -

- path `` [inForce] Art. 1º AMENDING (writes text into the Constitution; do not encode)
  words: O inciso III do art. 159 da Constituição passa a vigorar com a seguinte redação:
  citation `inciso III do art. 159`: revocation (Constituição passa a vigorar com a seguinte redação:)

## EC44:2
Instrument: Emenda Constitucional nº 44, de 30 de junho de 2004
Context: -

- path `` [inForce] Art. 2º
  words: Esta Emenda à Constituição entra em vigor na data de sua publicação.

## EC45:1
Instrument: Emenda Constitucional nº 45, de 30 de dezembro de 2004
Context: -

- path `` [inForce] Art. 1º AMENDING (writes text into the Constitution; do not encode)
  words: Os arts. 5º, 36, 52, 92, 93, 95, 98, 99, 102, 103, 104, 105, 107, 109, 111, 112, 114, 115, 125, 126, 127, 128, 129, 134 e 168 da Constituição Federal passam a vigorar com a seguinte redação:
  notes: Revogado | Revogada | Revogado | Revogado | Revogado | Revogado | Vide ADI nº 3423 | Vide ADI nº 3423 | Vide ADI nº 3423 | Vide ADI nº 3431 | Vide ADI nº 3432 | Vide ADI nº 3520 | Vide ADI nº 3423 | Vide ADI nº 3423 | Vide ADI nº 3431 | Vide ADI nº 3520
  citation `arts. 5º, 36, 52, 92, 93, 95, 98, 99, 102, 103, 104, 105, 107, 109, 111, 112, 114, 115, 125, 126, 127, 128, 129, 134 e 168`: revocation (Constituição Federal passam a vigorar com a seguinte redação:)

## EC45:2
Instrument: Emenda Constitucional nº 45, de 30 de dezembro de 2004
Context: -

- path `` [inForce] Art. 2º AMENDING (writes text into the Constitution; do not encode)
  words: A Constituição Federal passa a vigorar acrescida dos seguintes arts. 103-A, 103-B, 111-A e 130-A:
  citation `arts. 103-A, 103-B, 111-A e 130-A`: revocation (an amending clause cites what it rewrites (executed; its text is in the Constitution))

## EC45:3
Instrument: Emenda Constitucional nº 45, de 30 de dezembro de 2004
Context: -

- path `` [inForce] Art. 3º
  words: A lei criará o Fundo de Garantia das Execuções Trabalhistas, integrado pelas multas decorrentes de condenações trabalhistas e administrativas oriundas da fiscalização do trabalho, além de outras receitas.

## EC45:4
Instrument: Emenda Constitucional nº 45, de 30 de dezembro de 2004
Context: -

- path `` [inForce] Art. 4º
  words: Ficam extintos os tribunais de Alçada, onde houver, passando os seus membros a integrar os Tribunais de Justiça dos respectivos Estados, respeitadas a antigüidade e classe de origem.
- path `pu` [inForce] Parágrafo único
  words: No prazo de cento e oitenta dias, contado da promulgação desta Emenda, os Tribunais de Justiça, por ato administrativo, promoverão a integração dos membros dos tribunais extintos em seus quadros, fixando-lhes a competência e remetendo, em igual prazo, ao Poder Legislativo, proposta de alteração da organização e da divisão judiciária correspondentes, assegurados os direitos dos inativos e pensionistas e o aproveitamento dos servidores no Poder Judiciário estadual.

## EC45:5
Instrument: Emenda Constitucional nº 45, de 30 de dezembro de 2004
Context: -

- path `` [inForce] Art. 5º
  words: O Conselho Nacional de Justiça e o Conselho Nacional do Ministério Público serão instalados no prazo de cento e oitenta dias a contar da promulgação desta Emenda, devendo a indicação ou escolha de seus membros ser efetuada até trinta dias antes do termo final.
- path `p1` [inForce] § 1º
  words: Não efetuadas as indicações e escolha dos nomes para os Conselhos Nacional de Justiça e do Ministério Público dentro do prazo fixado no caput deste artigo, caberá, respectivamente, ao Supremo Tribunal Federal e ao Ministério Público da União realizálas.
  citation `caput` → EC45:5 caput (sameArticle)
- path `p2` [inForce] § 2º
  words: Até que entre em vigor o Estatuto da Magistratura, o Conselho Nacional de Justiça, mediante resolução, disciplinará seu funcionamento e definirá as atribuições do Ministro-Corregedor.

## EC45:6
Instrument: Emenda Constitucional nº 45, de 30 de dezembro de 2004
Context: -

- path `` [inForce] Art. 6º
  words: O Conselho Superior da Justiça do Trabalho será instalado no prazo de cento e oitenta dias, cabendo ao Tribunal Superior do Trabalho regulamentar seu funcionamento por resolução, enquanto não promulgada a lei a que se refere o art. 111-A, § 2º, II.
  citation `art. 111-A, § 2º, II` → CF:111-A p2/II (explicit)

## EC45:7
Instrument: Emenda Constitucional nº 45, de 30 de dezembro de 2004
Context: -

- path `` [inForce] Art. 7º
  words: O Congresso Nacional instalará, imediatamente após a promulgação desta Emenda Constitucional, comissão especial mista, destinada a elaborar, em cento e oitenta dias, os projetos de lei necessários à regulamentação da matéria nela tratada, bem como promover alterações na legislação federal objetivando tornar mais amplo o acesso à Justiça e mais célere a prestação jurisdicional.

## EC45:8
Instrument: Emenda Constitucional nº 45, de 30 de dezembro de 2004
Context: -

- path `` [inForce] Art. 8º
  words: As atuais súmulas do Supremo Tribunal Federal somente produzirão efeito vinculante após sua confirmação por dois terços de seus integrantes e publicação na imprensa oficial.

## EC45:9
Instrument: Emenda Constitucional nº 45, de 30 de dezembro de 2004
Context: -

- path `` [inForce] Art. 9º
  words: São revogados o inciso IV do art. 36; a alínea h do inciso I do art. 102; o § 4º do art. 103; e os §§ 1º a 3º do art. 111.
  citation `inciso IV do art. 36`: revocation (a revoking clause cites what it revokes)
  citation `alínea h do inciso I do art. 102`: revocation (a revoking clause cites what it revokes)
  citation `§ 4º do art. 103`: revocation (a revoking clause cites what it revokes)
  citation `§§ 1º a 3º do art. 111`: revocation (a revoking clause cites what it revokes)

## EC45:10
Instrument: Emenda Constitucional nº 45, de 30 de dezembro de 2004
Context: -

- path `` [inForce] Art. 10.
  words: Esta Emenda Constitucional entra em vigor na data de sua publicação.

## EC46:1
Instrument: Emenda Constitucional nº 46, de 5 de maio de 2005
Context: -

- path `` [inForce] Art. 1º AMENDING (writes text into the Constitution; do not encode)
  words: O inciso IV do art. 20 da Constituição Federal passa a vigorar com a seguinte redação:
  citation `inciso IV do art. 20`: revocation (Constituição Federal passa a vigorar com a seguinte redação:)

## EC46:2
Instrument: Emenda Constitucional nº 46, de 5 de maio de 2005
Context: -

- path `` [inForce] Art. 2º
  words: Esta Emenda Constitucional entra em vigor na data de sua publicação.

## EC47:1
Instrument: Emenda Constitucional nº 47, de 5 de julho de 2005
Context: -

- path `` [inForce] Art. 1º AMENDING (writes text into the Constitution; do not encode)
  words: Os arts. 37, 40, 195 e 201 da Constituição Federal passam a vigorar com a seguinte redação:
  citation `arts. 37, 40, 195 e 201`: revocation (Constituição Federal passam a vigorar com a seguinte redação:)

## EC47:2
Instrument: Emenda Constitucional nº 47, de 5 de julho de 2005
Context: -

- path `` [inForce] Art. 2º
  words: Aplica-se aos proventos de aposentadorias dos servidores públicos que se aposentarem na forma do caput do art. 6º da Emenda Constitucional nº 41, de 2003, o disposto no art. 7º da mesma Emenda.
  citation `caput do art. 6º` → EC41:6 caput (explicit)
  citation `art. 7º` → CF:7 caput (explicit)

## EC47:3
Instrument: Emenda Constitucional nº 47, de 5 de julho de 2005
Context: -

- path `` [inForce] Art. 3º
  words: Ressalvado o direito de opção à aposentadoria pelas normas estabelecidas pelo art. 40 da Constituição Federal ou pelas regras estabelecidas pelos arts. 2º e 6º da Emenda Constitucional nº 41, de 2003, o servidor da União, dos Estados, do Distrito Federal e dos Municípios, incluídas suas autarquias e fundações, que tenha ingressado no serviço público até 16 de dezembro de 1998 poderá aposentar-se com proventos integrais, desde que preencha, cumulativamente, as seguintes condições:
  citation `art. 40` → CF:40 caput (explicit)
  citation `arts. 2º e 6º` → EC41:2 caput, EC41:6 caput (explicit)
- path `I` [inForce] I
  words: trinta e cinco anos de contribuição, se homem, e trinta anos de contribuição, se mulher;
- path `II` [inForce] II
  words: vinte e cinco anos de efetivo exercício no serviço público, quinze anos de carreira e cinco anos no cargo em que se der a aposentadoria;
- path `III` [inForce] III
  words: idade mínima resultante da redução, relativamente aos limites do art. 40, § 1º, inciso III, alínea "a", da Constituição Federal, de um ano de idade para cada ano de contribuição que exceder a condição prevista no inciso I do caput deste artigo.
  citation `art. 40, § 1º, inciso III, alínea "a"` → CF:40 p1/III/a (explicit) [target MISSING: found by the program]
  citation `inciso I do caput` → EC47:3 I (sameArticle)
- path `pu` [inForce] Parágrafo único
  words: Aplica-se ao valor dos proventos de aposentadorias concedidas com base neste artigo o disposto no art. 7º da Emenda Constitucional nº 41, de 2003, observando-se igual critério de revisão às pensões derivadas dos proventos de servidores falecidos que tenham se aposentado em conformidade com este artigo.
  citation `art. 7º` → EC41:7 caput (explicit)

## EC47:4
Instrument: Emenda Constitucional nº 47, de 5 de julho de 2005
Context: -

- path `` [inForce] Art. 4º
  words: Enquanto não editada a lei a que se refere o § 11 do art. 37 da Constituição Federal, não será computada, para efeito dos limites remuneratórios de que trata o inciso XI do caput do mesmo artigo, qualquer parcela de caráter indenizatório, assim definida pela legislação em vigor na data de publicação da Emenda Constitucional nº 41, de 2003.
  citation `§ 11 do art. 37` → CF:37 p11 (explicit)
  citation `inciso XI do caput` → CF:37 XI (possessive)

## EC47:5
Instrument: Emenda Constitucional nº 47, de 5 de julho de 2005
Context: -

- path `` [inForce] Art. 5º
  words: Revoga-se o parágrafo único do art. 6º da Emenda Constitucional nº 41, de 19 de dezembro de 2003.
  citation `parágrafo único do art. 6º`: revocation (Emenda Constitucional nº 41, de 19 de dezembro de 2003)

## EC47:6
Instrument: Emenda Constitucional nº 47, de 5 de julho de 2005
Context: -

- path `` [inForce] Art. 6º
  words: Esta Emenda Constitucional entra em vigor na data de sua publicação, com efeitos retroativos à data de vigência da Emenda Constitucional nº 41, de 2003.

## EC48:1
Instrument: Emenda Constitucional nº 48, de 10 de agosto de 2005
Context: -

- path `` [inForce] Art. 1º AMENDING (writes text into the Constitution; do not encode)
  words: O art. 215 da Constituição Federal passa a vigorar acrescido do seguinte § 3º:
  citation `art. 215`: revocation (Constituição Federal passa a vigorar acrescido do seguinte § 3º:)
  citation `§ 3º`: revocation (an amending clause cites what it rewrites (executed; its text is in the Constitution))

## EC48:2
Instrument: Emenda Constitucional nº 48, de 10 de agosto de 2005
Context: -

- path `` [inForce] Art. 2º
  words: Esta Emenda Constitucional entra em vigor na data de sua publicação.

## EC49:1
Instrument: Emenda Constitucional nº 49, de 8 de fevereiro de 2006
Context: -

- path `` [inForce] Art. 1º AMENDING (writes text into the Constitution; do not encode)
  words: O inciso XXIII do art. 21 da Constituição Federal passa a vigorar com a seguinte redação:
  citation `inciso XXIII do art. 21`: revocation (Constituição Federal passa a vigorar com a seguinte redação:)

## EC49:2
Instrument: Emenda Constitucional nº 49, de 8 de fevereiro de 2006
Context: -

- path `` [inForce] Art. 2º AMENDING (writes text into the Constitution; do not encode)
  words: O inciso V do caput do art. 177 da Constituição Federal passa a vigorar com a seguinte redação:
  citation `inciso V do caput do art. 177`: revocation (Constituição Federal passa a vigorar com a seguinte redação:)

## EC49:3
Instrument: Emenda Constitucional nº 49, de 8 de fevereiro de 2006
Context: -

- path `` [inForce] Art. 3º
  words: Esta Emenda Constitucional entra em vigor na data de sua publicação.

## EC50:1
Instrument: Emenda Constitucional nº 50, de 14 de fevereiro de 2006
Context: -

- path `` [inForce] Art. 1º AMENDING (writes text into the Constitution; do not encode)
  words: O art. 57 da Constituição Federal passa a vigorar com a seguinte redação:
  citation `art. 57`: revocation (Constituição Federal passa a vigorar com a seguinte redação:)

## EC50:2
Instrument: Emenda Constitucional nº 50, de 14 de fevereiro de 2006
Context: -

- path `` [inForce] Art. 2º
  words: Esta Emenda Constitucional entra em vigor na data de sua publicação.

## EC51:1
Instrument: Emenda Constitucional nº 51, de 14 de fevereiro de 2006
Context: -

- path `` [inForce] Art. 1º AMENDING (writes text into the Constitution; do not encode)
  words: O art. 198 da Constituição Federal passa a vigorar acrescido dos seguintes §§ 4º, 5º e 6º:
  citation `art. 198`: revocation (Constituição Federal passa a vigorar acrescido dos seguintes §§ 4º, 5º e)
  citation `§§ 4º, 5º e 6º`: revocation (an amending clause cites what it rewrites (executed; its text is in the Constitution))

## EC51:2
Instrument: Emenda Constitucional nº 51, de 14 de fevereiro de 2006
Context: -

- path `` [inForce] Art 2º
  words: Após a promulgação da presente Emenda Constitucional, os agentes comunitários de saúde e os agentes de combate às endemias somente poderão ser contratados diretamente pelos Estados, pelo Distrito Federal ou pelos Municípios na forma do § 4º do art. 198 da Constituição Federal, observado o limite de gasto estabelecido na Lei Complementar de que trata o art. 169 da Constituição Federal.
  citation `§ 4º do art. 198` → CF:198 p4 (explicit)
  citation `art. 169` → CF:169 caput (explicit)
- path `pu` [inForce] Parágrafo único
  words: Os profissionais que, na data de promulgação desta Emenda e a qualquer título, desempenharem as atividades de agente comunitário de saúde ou de agente de combate às endemias, na forma da lei, ficam dispensados de se submeter ao processo seletivo público a que se refere o § 4º do art. 198 da Constituição Federal, desde que tenham sido contratados a partir de anterior processo de Seleção Pública efetuado por órgãos ou entes da administração direta ou indireta de Estado, Distrito Federal ou Município ou por outras instituições com a efetiva supervisão e autorização da administração direta dos entes da federação.
  citation `§ 4º do art. 198` → CF:198 p4 (explicit)

## EC51:3
Instrument: Emenda Constitucional nº 51, de 14 de fevereiro de 2006
Context: -

- path `` [inForce] Art. 3º
  words: Esta Emenda Constitucional entra em vigor na data da sua publicação.

## EC52:1
Instrument: Emenda Constitucional nº 52, de 8 de março de 2006
Context: -

- path `` [inForce] Art. 1º AMENDING (writes text into the Constitution; do not encode)
  words: O § 1º do art. 17 da Constituição Federal passa a vigorar com a seguinte redação:
  citation `§ 1º do art. 17`: revocation (Constituição Federal passa a vigorar com a seguinte redação:)

## EC52:2
Instrument: Emenda Constitucional nº 52, de 8 de março de 2006
Context: -

- path `` [inForce] Art. 2º
  words: Esta Emenda Constitucional entra em vigor na data de sua publicação, aplicando-se às eleições que ocorrerão no ano de 2002.
  notes: Vide ADI nº 3.685-8

## EC53:1
Instrument: Emenda Constitucional nº 53, de 19 de dezembro de 2006
Context: -

- path `` [inForce] Art. 1º AMENDING (writes text into the Constitution; do not encode)
  words: A Constituição Federal passa a vigorar com as seguintes alterações:

## EC53:2
Instrument: Emenda Constitucional nº 53, de 19 de dezembro de 2006
Context: -

- path `` [inForce] Art. 2º AMENDING (writes text into the Constitution; do not encode)
  words: O art. 60 do Ato das Disposições Constitucionais Transitórias passa a vigorar com a seguinte redação:
  notes: Vigência
  citation `art. 60`: revocation (Ato das Disposições Constitucionais Transitórias passa a vigorar com a seguinte)

## EC53:3
Instrument: Emenda Constitucional nº 53, de 19 de dezembro de 2006
Context: -

- path `` [inForce] Art. 3º
  words: Esta Emenda Constitucional entra em vigor na data de sua publicação, mantidos os efeitos do art. 60 do Ato das Disposições Constitucionais Transitórias, conforme estabelecido pela Emenda Constitucional nº 14, de 12 de setembro de 1996, até o início da vigência dos Fundos, nos termos desta Emenda Constitucional.
  citation `art. 60` → ADCT:60 caput (explicit)

## EC54:1
Instrument: Emenda Constitucional nº 54, de 20 de setembro de 2007
Context: -

- path `` [inForce] Art. 1º AMENDING (writes text into the Constitution; do not encode)
  words: A alínea c do inciso I do art. 12 da Constituição Federal passa a vigorar com a seguinte redação:
  citation `alínea c do inciso I do art. 12`: revocation (Constituição Federal passa a vigorar com a seguinte redação:)

## EC54:2
Instrument: Emenda Constitucional nº 54, de 20 de setembro de 2007
Context: -

- path `` [inForce] Art. 2º AMENDING (writes text into the Constitution; do not encode)
  words: O Ato das Disposições Constitucionais Transitórias passa a vigorar acrescido do seguinte art. 95:
  citation `art. 95`: revocation (an amending clause cites what it rewrites (executed; its text is in the Constitution))

## EC54:3
Instrument: Emenda Constitucional nº 54, de 20 de setembro de 2007
Context: -

- path `` [inForce] Art. 3º
  words: Esta Emenda Constitucional entra em vigor na data de sua publicação.

## EC55:1
Instrument: Emenda Constitucional nº 55, de 20 de setembro de 2007
Context: -

- path `` [inForce] Art. 1º AMENDING (writes text into the Constitution; do not encode)
  words: O art. 159 da Constituição Federal passa a vigorar com as seguintes alterações:
  citation `art. 159`: revocation (Constituição Federal passa a vigorar com as seguintes alterações:)

## EC55:2
Instrument: Emenda Constitucional nº 55, de 20 de setembro de 2007
Context: -

- path `` [inForce] Art. 2º
  words: No exercício de 2007, as alterações do art. 159 da Constituição Federal previstas nesta Emenda Constitucional somente se aplicam sobre a arrecadação dos impostos sobre renda e proventos de qualquer natureza e sobre produtos industrializados realizada a partir de 1º de setembro de 2007.
  citation `art. 159` → CF:159 caput (explicit)

## EC55:3
Instrument: Emenda Constitucional nº 55, de 20 de setembro de 2007
Context: -

- path `` [inForce] Art. 3º
  words: Esta Emenda Constitucional entra em vigor na data de sua publicação.

## EC56:1
Instrument: Emenda Constitucional nº 56, de 20 de dezembro de 2007
Context: -

- path `` [inForce] Art. 1º AMENDING (writes text into the Constitution; do not encode)
  words: O caput do art. 76 do Ato das Disposições Constitucionais Transitórias passa a vigorar com a seguinte redação:
  citation `caput do art. 76`: revocation (Ato das Disposições Constitucionais Transitórias passa a vigorar com a seguinte)

## EC56:2
Instrument: Emenda Constitucional nº 56, de 20 de dezembro de 2007
Context: -

- path `` [inForce] Art. 2º
  words: Esta Emenda Constitucional entra em vigor na data da sua publicação.

## EC57:1
Instrument: Emenda Constitucional nº 57, de 18 de dezembro de 2008
Context: -

- path `` [inForce] Art. 1º AMENDING (writes text into the Constitution; do not encode)
  words: O Ato das Disposições Constitucionais Transitórias passa a vigorar acrescido do seguinte art. 96:
  citation `art. 96`: revocation (an amending clause cites what it rewrites (executed; its text is in the Constitution))

## EC57:2
Instrument: Emenda Constitucional nº 57, de 18 de dezembro de 2008
Context: -

- path `` [inForce] Art. 2º
  words: Esta Emenda Constitucional entra em vigor na data de sua publicação.

## EC58:1
Instrument: Emenda Constitucional nº 58, de 23 de setembro de 2009
Context: -

- path `` [inForce] Art. 1º AMENDING (writes text into the Constitution; do not encode)
  words: O inciso IV do caput do art. 29 da Constituição Federal passa a vigorar com a seguinte redação:
  citation `inciso IV do caput do art. 29`: revocation (Constituição Federal passa a vigorar com a seguinte redação:)

## EC58:2
Instrument: Emenda Constitucional nº 58, de 23 de setembro de 2009
Context: -

- path `` [inForce] Art. 2º AMENDING (writes text into the Constitution; do not encode)
  words: O art. 29-A da Constituição Federal passa a vigorar com a seguinte redação:
  citation `art. 29-A`: revocation (Constituição Federal passa a vigorar com a seguinte redação:)

## EC58:3
Instrument: Emenda Constitucional nº 58, de 23 de setembro de 2009
Context: -

- path `` [inForce] Art. 3º
  words: Esta Emenda Constitucional entra em vigor na data de sua promulgação, produzindo efeitos:
- path `I` [inForce] I -
  words: o disposto no art. 1º, a partir do processo eleitoral de 2008; e
  citation `art. 1º` → EC58:1 caput (explicit)
- path `II` [inForce] II -
  words: o disposto no art. 2º, a partir de 1º de janeiro do ano subsequente ao da promulgação desta Emenda.
  citation `art. 2º` → EC58:2 caput (explicit)

## EC59:1
Instrument: Emenda Constitucional nº 59, de 11 de novembro de 2009
Context: -

- path `` [inForce] Art. 1º AMENDING (writes text into the Constitution; do not encode)
  words: Os incisos I e VII do art. 208 da Constituição Federal, passam a vigorar com as seguintes alterações:
  citation `incisos I e VII do art. 208`: revocation (Constituição Federal, passam a vigorar com as seguintes alterações:)

## EC59:2
Instrument: Emenda Constitucional nº 59, de 11 de novembro de 2009
Context: -

- path `` [inForce] Art. 2º AMENDING (writes text into the Constitution; do not encode)
  words: O § 4º do art. 211 da Constituição Federal passa a vigorar com a seguinte redação:
  citation `§ 4º do art. 211`: revocation (Constituição Federal passa a vigorar com a seguinte redação:)

## EC59:3
Instrument: Emenda Constitucional nº 59, de 11 de novembro de 2009
Context: -

- path `` [inForce] Art. 3º AMENDING (writes text into the Constitution; do not encode)
  words: O § 3º do art. 212 da Constituição Federal passa a vigorar com a seguinte redação:
  citation `§ 3º do art. 212`: revocation (Constituição Federal passa a vigorar com a seguinte redação:)

## EC59:4
Instrument: Emenda Constitucional nº 59, de 11 de novembro de 2009
Context: -

- path `` [inForce] Art. 4º AMENDING (writes text into the Constitution; do not encode)
  words: O caput do art. 214 da Constituição Federal passa a vigorar com a seguinte redação, acrescido do inciso VI:
  citation `caput do art. 214`: revocation (Constituição Federal passa a vigorar com a seguinte redação, acrescido d)
  citation `inciso VI`: revocation (an amending clause cites what it rewrites (executed; its text is in the Constitution))

## EC59:5
Instrument: Emenda Constitucional nº 59, de 11 de novembro de 2009
Context: -

- path `` [inForce] Art. 5º AMENDING (writes text into the Constitution; do not encode)
  words: O art. 76 do Ato das Disposições Constitucionais Transitórias passa a vigorar acrescido do seguinte § 3º:
  citation `art. 76`: revocation (Ato das Disposições Constitucionais Transitórias passa a vigorar acrescido do s)
  citation `§ 3º`: revocation (an amending clause cites what it rewrites (executed; its text is in the Constitution))

## EC59:6
Instrument: Emenda Constitucional nº 59, de 11 de novembro de 2009
Context: -

- path `` [inForce] Art. 6º
  words: O disposto no inciso I do art. 208 da Constituição Federal deverá ser implementado progressivamente, até 2016, nos termos do Plano Nacional de Educação, com apoio técnico e financeiro da União.
  citation `inciso I do art. 208` → CF:208 I (explicit)

## EC59:7
Instrument: Emenda Constitucional nº 59, de 11 de novembro de 2009
Context: -

- path `` [inForce] Art. 7º
  words: Esta Emenda Constitucional entra em vigor na data da sua publicação.

## EC60:1
Instrument: Emenda Constitucional nº 60, de 11 de novembro de 2009
Context: -

- path `` [inForce] Art. 1º AMENDING (writes text into the Constitution; do not encode)
  words: O art. 89 do Ato das Disposições Constitucionais Transitórias passa a vigorar com a seguinte redação, vedado o pagamento, a qualquer título, em virtude de tal alteração, de ressarcimentos ou indenizações, de qualquer espécie, referentes a períodos anteriores à data de publicação desta Emenda Constitucional:
  citation `art. 89`: revocation (Ato das Disposições Constitucionais Transitórias passa a vigorar com a seguinte)

## EC60:2
Instrument: Emenda Constitucional nº 60, de 11 de novembro de 2009
Context: -

- path `` [inForce] Art. 2º
  words: Esta Emenda Constitucional entra em vigor na data de sua publicação, não produzindo efeitos retroativos.

## EC61:1
Instrument: Emenda Constitucional nº 61, de 11 de novembro de 2009
Context: -

- path `` [inForce] Art. 1º AMENDING (writes text into the Constitution; do not encode)
  words: O art. 103-B da Constituição Federal passa a vigorar com a seguinte redação:
  citation `art. 103-B`: revocation (Constituição Federal passa a vigorar com a seguinte redação:)

## EC61:2
Instrument: Emenda Constitucional nº 61, de 11 de novembro de 2009
Context: -

- path `` [inForce] Art. 2º
  words: Esta Emenda Constitucional entra em vigor na data de sua publicação.

## EC62:1
Instrument: Emenda Constitucional nº 62, de 9 de dezembro de 2009
Context: -

- path `` [inForce] Art. 1º AMENDING (writes text into the Constitution; do not encode)
  words: O art. 100 da Constituição Federal passa a vigorar com a seguinte redação:
  citation `art. 100`: revocation (Constituição Federal passa a vigorar com a seguinte redação:)

## EC62:2
Instrument: Emenda Constitucional nº 62, de 9 de dezembro de 2009
Context: -

- path `` [inForce] Art. 2º AMENDING (writes text into the Constitution; do not encode)
  words: O Ato das Disposições Constitucionais Transitórias passa a vigorar acrescido do seguinte art. 97:
  citation `art. 97`: revocation (an amending clause cites what it rewrites (executed; its text is in the Constitution))

## EC62:3
Instrument: Emenda Constitucional nº 62, de 9 de dezembro de 2009
Context: -

- path `` [inForce] Art. 3º
  words: A implantação do regime de pagamento criado pelo art. 97 do Ato das Disposições Constitucionais Transitórias deverá ocorrer no prazo de até 90 (noventa dias), contados da data da publicação desta Emenda Constitucional.
  citation `art. 97` → ADCT:97 caput (explicit)

## EC62:4
Instrument: Emenda Constitucional nº 62, de 9 de dezembro de 2009
Context: -

- path `` [inForce] Art. 4º
  words: A entidade federativa voltará a observar somente o disposto no art. 100 da Constituição Federal:
  citation `art. 100` → CF:100 caput (explicit)
- path `I` [inForce] I -
  words: no caso de opção pelo sistema previsto no inciso I do § 1º do art. 97 do Ato das Disposições Constitucionais Transitórias, quando o valor dos precatórios devidos for inferior ao dos recursos destinados ao seu pagamento;
  citation `inciso I do § 1º do art. 97` → ADCT:97 p1/I (explicit)
- path `II` [inForce] II -
  words: no caso de opção pelo sistema previsto no inciso II do § 1º do art. 97 do Ato das Disposições Constitucionais Transitórias, ao final do prazo.
  citation `inciso II do § 1º do art. 97` → ADCT:97 p1/II (explicit)

## EC62:5
Instrument: Emenda Constitucional nº 62, de 9 de dezembro de 2009
Context: -

- path `` [inForce] Art. 5º
  words: Ficam convalidadas todas as cessões de precatórios efetuadas antes da promulgação desta Emenda Constitucional, independentemente da concordância da entidade devedora.

## EC62:6
Instrument: Emenda Constitucional nº 62, de 9 de dezembro de 2009
Context: -

- path `` [inForce] Art. 6º
  words: Ficam também convalidadas todas as compensações de precatórios com tributos vencidos até 31 de outubro de 2009 da entidade devedora, efetuadas na forma do disposto no § 2º do art. 78 do ADCT, realizadas antes da promulgação desta Emenda Constitucional.
  citation `§ 2º do art. 78` → ADCT:78 p2 (explicit)

## EC62:7
Instrument: Emenda Constitucional nº 62, de 9 de dezembro de 2009
Context: -

- path `` [inForce] Art. 7º
  words: Esta Emenda Constitucional entra em vigor na data de sua publicação.

## EC63:1
Instrument: Emenda Constitucional nº 63, de 4 de fevereiro de 2010
Context: -

- path `` [inForce] Art. 1º AMENDING (writes text into the Constitution; do not encode)
  words: O § 5º do art. 198 da Constituição Federal passa a vigorar com a seguinte redação:
  citation `§ 5º do art. 198`: revocation (Constituição Federal passa a vigorar com a seguinte redação:)

## EC63:2
Instrument: Emenda Constitucional nº 63, de 4 de fevereiro de 2010
Context: -

- path `` [inForce] Art. 2º
  words: Esta Emenda Constitucional entra em vigor na data de sua publicação.

## EC64:1
Instrument: Emenda Constitucional nº 64, de 4 de fevereiro de 2010
Context: -

- path `` [inForce] Art. 1º AMENDING (writes text into the Constitution; do not encode)
  words: O art. 6º da Constituição Federal passa a vigorar com a seguinte redação:
  citation `art. 6º`: revocation (Constituição Federal passa a vigorar com a seguinte redação:)

## EC64:2
Instrument: Emenda Constitucional nº 64, de 4 de fevereiro de 2010
Context: -

- path `` [inForce] Art. 2º
  words: Esta Emenda Constitucional entra em vigor na data de sua publicação.

## EC65:1
Instrument: Emenda Constitucional nº 65, de 13 de julho de 2010
Context: -

- path `` [inForce] Art. 1º
  words: O Capítulo VII do Título VIII da Constituição Federal passa a denominar-se "Da Família, da Criança, do Adolescente, do Jovem e do Idoso".

## EC65:2
Instrument: Emenda Constitucional nº 65, de 13 de julho de 2010
Context: -

- path `` [inForce] Art. 2º AMENDING (writes text into the Constitution; do not encode)
  words: O art. 227 da Constituição Federal passa a vigorar com a seguinte redação:
  citation `art. 227`: revocation (Constituição Federal passa a vigorar com a seguinte redação:)

## EC65:3
Instrument: Emenda Constitucional nº 65, de 13 de julho de 2010
Context: -

- path `` [inForce] Art. 3º
  words: Esta Emenda Constitucional entra em vigor na data de sua publicação.

## EC66:1
Instrument: Emenda Constitucional nº 66, de 13 de julho de 2010
Context: -

- path `` [inForce] Art. 1º AMENDING (writes text into the Constitution; do not encode)
  words: O § 6º do art. 226 da Constituição Federal passa a vigorar com a seguinte redação:
  citation `§ 6º do art. 226`: revocation (Constituição Federal passa a vigorar com a seguinte redação:)

## EC66:2
Instrument: Emenda Constitucional nº 66, de 13 de julho de 2010
Context: -

- path `` [inForce] Art. 2º
  words: Esta Emenda Constitucional entra em vigor na data de sua publicação.

## EC67:1
Instrument: Emenda Constitucional nº 67, de 22 de dezembro de 2010
Context: -

- path `` [inForce] Art. 1º
  words: Prorrogam-se, por tempo indeterminado, o prazo de vigência do Fundo de Combate e Erradicação da Pobreza a que se refere o caput do art. 79 do Ato das Disposições Constitucionais Transitórias e, igualmente, o prazo de vigência da Lei Complementar nº 111, de 6 de julho de 2001, que "Dispõe sobre o Fundo de Combate e Erradicação da Pobreza, na forma prevista nos arts. 79, 80 e 81 do Ato das Disposições Constitucionais Transitórias".
  citation `caput do art. 79` → ADCT:79 caput (explicit)
  citation `arts. 79, 80 e 81` → ADCT:79 caput, ADCT:80 caput, ADCT:81 caput (explicit)

## EC67:2
Instrument: Emenda Constitucional nº 67, de 22 de dezembro de 2010
Context: -

- path `` [inForce] Art. 2º
  words: Esta Emenda Constitucional entra em vigor na data de sua publicação.

## EC68:1
Instrument: Emenda Constitucional nº 68, de 21 de dezembro de 2011
Context: -

- path `` [inForce] Art. 1º AMENDING (writes text into the Constitution; do not encode)
  words: O art. 76 do Ato das Disposições Constitucionais Transitórias passa a vigorar com a seguinte redação:
  citation `art. 76`: revocation (Ato das Disposições Constitucionais Transitórias passa a vigorar com a seguinte)

## EC68:2
Instrument: Emenda Constitucional nº 68, de 21 de dezembro de 2011
Context: -

- path `` [inForce] Art. 2°
  words: Esta Emenda Constitucional entra em vigor na data da sua publicação.

## EC69:1
Instrument: Emenda Constitucional nº 69, de 29 de março de 2012
Context: -

- path `` [inForce] Art. 1º AMENDING (writes text into the Constitution; do not encode)
  words: Os arts. 21, 22 e 48 da Constituição Federal passam a vigorar com a seguinte redação:
  citation `arts. 21, 22 e 48`: revocation (Constituição Federal passam a vigorar com a seguinte redação:)

## EC69:2
Instrument: Emenda Constitucional nº 69, de 29 de março de 2012
Context: -

- path `` [inForce] Art. 2º
  words: Sem prejuízo dos preceitos estabelecidos na Lei Orgânica do Distrito Federal, aplicam-se à Defensoria Pública do Distrito Federal os mesmos princípios e regras que, nos termos da Constituição Federal, regem as Defensorias Públicas dos Estados.

## EC69:3
Instrument: Emenda Constitucional nº 69, de 29 de março de 2012
Context: -

- path `` [inForce] Art. 3º
  words: O Congresso Nacional e a Câmara Legislativa do Distrito Federal, imediatamente após a promulgação desta Emenda Constitucional e de acordo com suas competências, instalarão comissões especiais destinadas a elaborar, em 60 (sessenta) dias, os projetos de lei necessários à adequação da legislação infraconstitucional à matéria nela tratada.

## EC69:4
Instrument: Emenda Constitucional nº 69, de 29 de março de 2012
Context: -

- path `` [inForce] Art. 4º
  words: Esta Emenda Constitucional entra em vigor na data de sua publicação, produzindo efeitos quanto ao disposto no art. 1º após decorridos 120 (cento e vinte) dias de sua publicação oficial.
  citation `art. 1º` → EC69:1 caput (explicit)

## EC70:1
Instrument: Emenda Constitucional nº 70, de 29 de março de 2012
Context: -

- path `` [inForce] Art. 1º AMENDING (writes text into the Constitution; do not encode)
  words: A Emenda Constitucional nº 41, de 19 de dezembro de 2003, passa a vigorar acrescida do seguinte art. 6º-A:
  citation `art. 6º-A`: revocation (an amending clause cites what it rewrites (executed; its text is in the Constitution))

## EC70:2
Instrument: Emenda Constitucional nº 70, de 29 de março de 2012
Context: -

- path `` [inForce] Art. 2º
  words: A União, os Estados, o Distrito Federal e os Municípios, assim como as respectivas autarquias e fundações, procederão, no prazo de 180 (cento e oitenta) dias da entrada em vigor desta Emenda Constitucional, à revisão das aposentadorias, e das pensões delas decorrentes, concedidas a partir de 1º de janeiro de 2004, com base na redação dada ao § 1º do art. 40 da Constituição Federal pela Emenda Constitucional nº 20, de 15 de dezembro de 1998, com efeitos financeiros a partir da data de promulgação desta Emenda Constitucional.
  citation `§ 1º do art. 40` → CF:40 p1 (explicit)

## EC70:3
Instrument: Emenda Constitucional nº 70, de 29 de março de 2012
Context: -

- path `` [inForce] Art. 3º
  words: Esta Emenda Constitucional entra em vigor na data de sua publicação.

## EC71:1
Instrument: Emenda Constitucional nº 71, de 29 de novembro de 2012
Context: -

- path `` [inForce] Art. 1º AMENDING (writes text into the Constitution; do not encode)
  words: A Constituição Federal passa a vigorar acrescida do seguinte art. 216-A:
  citation `art. 216-A`: revocation (an amending clause cites what it rewrites (executed; its text is in the Constitution))

## EC71:2
Instrument: Emenda Constitucional nº 71, de 29 de novembro de 2012
Context: -

- path `` [inForce] Art. 2º
  words: Esta Emenda Constitucional entra em vigor na data de sua publicação.

## EC72:único
Instrument: Emenda Constitucional nº 72, de 2 de abril de 2013
Context: -

- path `` [inForce] Artigo único AMENDING (writes text into the Constitution; do not encode)
  words: O parágrafo único do art. 7º da Constituição Federal passa a vigorar com a seguinte redação:
  citation `parágrafo único do art. 7º`: revocation (Constituição Federal passa a vigorar com a seguinte redação:)

## EC73:1
Instrument: Emenda Constitucional nº 73, de 6 de junho de 2013
Context: -

- path `` [inForce] Art. 1º AMENDING (writes text into the Constitution; do not encode)
  words: O art. 27 do Ato das Disposições Constitucionais Transitórias passa a vigorar acrescido do seguinte § 11:
  citation `art. 27`: revocation (Ato das Disposições Constitucionais Transitórias passa a vigorar acrescido do s)
  citation `§ 11`: revocation (an amending clause cites what it rewrites (executed; its text is in the Constitution))

## EC73:2
Instrument: Emenda Constitucional nº 73, de 6 de junho de 2013
Context: -

- path `` [inForce] Art. 2º
  words: Os Tribunais Regionais Federais da 6ª, 7ª, 8ª e 9ª Regiões deverão ser instalados no prazo de 6 (seis) meses, a contar da promulgação desta Emenda Constitucional.

## EC73:3
Instrument: Emenda Constitucional nº 73, de 6 de junho de 2013
Context: -

- path `` [inForce] Art. 3º
  words: Esta Emenda Constitucional entra em vigor na data de sua publicação.

## EC74:1
Instrument: Emenda Constitucional nº 74, de 6 de agosto de 2013
Context: -

- path `` [inForce] Art. 1º AMENDING (writes text into the Constitution; do not encode)
  words: O art. 134 da Constituição Federal passa a vigorar acrescido do seguinte § 3º:
  citation `art. 134`: revocation (Constituição Federal passa a vigorar acrescido do seguinte § 3º:)
  citation `§ 3º`: revocation (an amending clause cites what it rewrites (executed; its text is in the Constitution))

## EC74:2
Instrument: Emenda Constitucional nº 74, de 6 de agosto de 2013
Context: -

- path `` [inForce] Art. 2º
  words: Esta Emenda Constitucional entra em vigor na data de sua publicação.

## EC75:1
Instrument: Emenda Constitucional nº 75, de 15 de outubro de 2013
Context: -

- path `` [inForce] Art. 1º AMENDING (writes text into the Constitution; do not encode)
  words: O inciso VI do art. 150 da Constituição Federal passa a vigorar acrescido da seguinte alínea e:
  citation `inciso VI do art. 150`: revocation (Constituição Federal passa a vigorar acrescido da seguinte alínea e:)

## EC75:2
Instrument: Emenda Constitucional nº 75, de 15 de outubro de 2013
Context: -

- path `` [inForce] Art. 2º
  words: Esta Emenda Constitucional entra em vigor na data de sua publicação.

## EC76:1
Instrument: Emenda Constitucional nº 76, de 28 de novembro de 2013
Context: -

- path `` [inForce] Art. 1º AMENDING (writes text into the Constitution; do not encode)
  words: Os arts. 55 e 66 da Constituição Federal passam a vigorar com as seguintes alterações:
  citation `arts. 55 e 66`: revocation (Constituição Federal passam a vigorar com as seguintes alterações:)

## EC76:2
Instrument: Emenda Constitucional nº 76, de 28 de novembro de 2013
Context: -

- path `` [inForce] Art. 2º
  words: Esta Emenda Constitucional entra em vigor na data de sua publicação.

## EC77:único
Instrument: Emenda Constitucional nº 77, de 11 de fevereiro de 2014
Context: -

- path `` [inForce] Artigo único AMENDING (writes text into the Constitution; do not encode)
  words: Os incisos II, III e VIII do § 3º do art. 142 da Constituição Federal passam a vigorar com as seguintes alterações:
  citation `incisos II, III e VIII do § 3º do art. 142`: revocation (Constituição Federal passam a vigorar com as seguintes alterações:)

## EC78:1
Instrument: Emenda Constitucional nº 78, de 14 de maio de 2014
Context: -

- path `` [inForce] Art. 1º AMENDING (writes text into the Constitution; do not encode)
  words: O Ato das Disposições Constitucionais Transitórias passa a vigorar acrescido do seguinte art. 54-A:
  citation `art. 54-A`: revocation (an amending clause cites what it rewrites (executed; its text is in the Constitution))

## EC78:2
Instrument: Emenda Constitucional nº 78, de 14 de maio de 2014
Context: -

- path `` [inForce] Art. 2º
  words: A indenização de que trata o art. 54-A do Ato das Disposições Constitucionais Transitórias somente se estende aos dependentes dos seringueiros que, na data de entrada em vigor desta Emenda Constitucional, detenham a condição de dependentes na forma do § 2º do art. 54 do Ato das Disposições Constitucionais Transitórias, devendo o valor de R$ 25.000,00 (vinte e cinco mil reais) ser rateado entre os pensionistas na proporção de sua cota-parte na pensão.
  citation `art. 54-A` → ADCT:54-A caput (explicit)
  citation `§ 2º do art. 54` → ADCT:54 p2 (explicit)

## EC78:3
Instrument: Emenda Constitucional nº 78, de 14 de maio de 2014
Context: -

- path `` [inForce] Art. 3º
  words: Esta Emenda Constitucional entra em vigor no exercício financeiro seguinte ao de sua publicação.

## EC79:1
Instrument: Emenda Constitucional nº 79, de 27 de maio de 2014
Context: -

- path `` [inForce] Art. 1º AMENDING (writes text into the Constitution; do not encode)
  words: O art. 31 da Emenda Constitucional nº 19, de 4 de junho de 1998, passa a vigorar com a seguinte redação:
  citation `art. 31`: revocation (Emenda Constitucional nº 19, de 4 de junho de 1998, passa a vigorar com a seguint)

## EC79:2
Instrument: Emenda Constitucional nº 79, de 27 de maio de 2014
Context: -

- path `` [inForce] Art. 2º
  words: Para fins do enquadramento disposto no caput do art. 31 da Emenda Constitucional nº 19, de 4 de junho de 1998, e no caput do art. 89 do Ato das Disposições Constitucionais Transitórias, é reconhecido o vínculo funcional, com a União, dos servidores regularmente admitidos nos quadros dos Municípios integrantes dos ex-Territórios do Amapá, de Roraima e de Rondônia em efetivo exercício na data de transformação desses ex-Territórios em Estados.
  citation `caput do art. 31` → EC19:31 caput (explicit)
  citation `caput do art. 89` → ADCT:89 caput (explicit)

## EC79:3
Instrument: Emenda Constitucional nº 79, de 27 de maio de 2014
Context: -

- path `` [inForce] Art. 3º
  words: Os servidores dos ex-Territórios do Amapá, de Roraima e de Rondônia incorporados a quadro em extinção da União serão enquadrados em cargos de atribuições equivalentes ou assemelhadas, integrantes de planos de cargos e carreiras da União, no nível de progressão alcançado, assegurados os direitos, vantagens e padrões remuneratórios a eles inerentes.
