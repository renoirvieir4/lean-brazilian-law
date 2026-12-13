# Batch 04: CP, crimes contra a pessoa e o patrimônio
Articles CP:154 to CP:183-A: 36 articles, 194 units to encode.

## CP:154
Instrument: Decreto-Lei nº 2.848, de 7 de dezembro de 1940 (Código Penal)
Context: PARTE ESPECIAL › TÍTULO I DOS CRIMES CONTRA A PESSOA › CAPÍTULO VI DOS CRIMES CONTRA A LIBERDADE INDIVIDUAL › SEÇÃO IV DOS CRIMES CONTRA A INVIOLABILIDADE DOS SEGREDOS

- path `` [inForce] Art. 154 (marginal heading: Violação do segredo profissional)
  words: Revelar alguém, sem justa causa, segredo, de que tem ciência em razão de função, ministério, ofício ou profissão, e cuja revelação possa produzir dano a outrem:
- path `pena` [inForce] Pena PENALTY (penalty layer; do not encode)
  words: detenção, de três meses a um ano, ou multa de um conto a dez contos de réis.
  notes: Vide Lei nº 7.209, de 1984
  penalty read by the kernel: detencao de 3 mes(es) a 1 ano(s), ou multa
- path `pu` [inForce] Parágrafo único
  words: Somente se procede mediante representação.

## CP:154-A
Instrument: Decreto-Lei nº 2.848, de 7 de dezembro de 1940 (Código Penal)
Context: PARTE ESPECIAL › TÍTULO I DOS CRIMES CONTRA A PESSOA › CAPÍTULO VI DOS CRIMES CONTRA A LIBERDADE INDIVIDUAL › SEÇÃO IV DOS CRIMES CONTRA A INVIOLABILIDADE DOS SEGREDOS

- path `` [inForce] Art. 154-A. (marginal heading: Invasão de dispositivo informático)
  words: Invadir dispositivo informático de uso alheio, conectado ou não à rede de computadores, com o fim de obter, adulterar ou destruir dados ou informações sem autorização expressa ou tácita do usuário do dispositivo ou de instalar vulnerabilidades para obter vantagem ilícita:
  notes: Redação dada pela Lei nº 14.155, de 2021
- path `pena` [inForce] Pena PENALTY (penalty layer; do not encode)
  words: reclusão, de 1 (um) a 4 (quatro) anos, e multa.
  notes: Redação dada pela Lei nº 14.155, de 2021
  penalty read by the kernel: reclusao de 1 ano(s) a 4 ano(s), e multa
- path `p1` [inForce] § 1o
  words: Na mesma pena incorre quem produz, oferece, distribui, vende ou difunde dispositivo ou programa de computador com o intuito de permitir a prática da conduta definida no caput.
  notes: Incluído pela Lei nº 12.737, de 2012 | Vigência
  citation `caput` → CP:154-A caput (sameArticle)
- path `p2` [inForce] § 2º
  words: Aumenta-se a pena de 1/3 (um terço) a 2/3 (dois terços) se da invasão resulta prejuízo econômico.
  notes: Redação dada pela Lei nº 14.155, de 2021
- path `p3` [inForce] § 3o
  words: Se da invasão resultar a obtenção de conteúdo de comunicações eletrônicas privadas, segredos comerciais ou industriais, informações sigilosas, assim definidas em lei, ou o controle remoto não autorizado do dispositivo invadido:
  notes: Incluído pela Lei nº 12.737, de 2012 | Vigência
- path `p3/pena` [inForce] Pena PENALTY (penalty layer; do not encode)
  words: reclusão, de 2 (dois) a 5 (cinco) anos, e multa.
  notes: Redação dada pela Lei nº 14.155, de 2021
  penalty read by the kernel: reclusao de 2 ano(s) a 5 ano(s), e multa
- path `p4` [inForce] § 4o
  words: Na hipótese do § 3o, aumenta-se a pena de um a dois terços se houver divulgação, comercialização ou transmissão a terceiro, a qualquer título, dos dados ou informações obtidos.
  notes: Incluído pela Lei nº 12.737, de 2012 | Vigência
  citation `§ 3o` → CP:154-A p3 (sameArticle)
- path `p5` [inForce] § 5o
  words: Aumenta-se a pena de um terço à metade se o crime for praticado contra:
  notes: Incluído pela Lei nº 12.737, de 2012 | Vigência
- path `p5/I` [inForce] I -
  words: Presidente da República, governadores e prefeitos;
  notes: Incluído pela Lei nº 12.737, de 2012 | Vigência
- path `p5/II` [inForce] II -
  words: Presidente do Supremo Tribunal Federal;
  notes: Incluído pela Lei nº 12.737, de 2012 | Vigência
- path `p5/III` [inForce] III -
  words: Presidente da Câmara dos Deputados, do Senado Federal, de Assembleia Legislativa de Estado, da Câmara Legislativa do Distrito Federal ou de Câmara Municipal; ou
  notes: Incluído pela Lei nº 12.737, de 2012 | Vigência
- path `p5/IV` [inForce] IV -
  words: dirigente máximo da administração direta e indireta federal, estadual, municipal ou do Distrito Federal.
  notes: Incluído pela Lei nº 12.737, de 2012 | Vigência

## CP:154-B
Instrument: Decreto-Lei nº 2.848, de 7 de dezembro de 1940 (Código Penal)
Context: PARTE ESPECIAL › TÍTULO I DOS CRIMES CONTRA A PESSOA › CAPÍTULO VI DOS CRIMES CONTRA A LIBERDADE INDIVIDUAL › SEÇÃO IV DOS CRIMES CONTRA A INVIOLABILIDADE DOS SEGREDOS

- path `` [inForce] Art. 154-B. (marginal heading: Ação penal)
  words: Nos crimes definidos no art. 154-A, somente se procede mediante representação, salvo se o crime é cometido contra a administração pública direta ou indireta de qualquer dos Poderes da União, Estados, Distrito Federal ou Municípios ou contra empresas concessionárias de serviços públicos.
  notes: Incluído pela Lei nº 12.737, de 2012 | Vigência
  citation `art. 154-A` → CP:154-A caput (explicit)

## CP:155
Instrument: Decreto-Lei nº 2.848, de 7 de dezembro de 1940 (Código Penal)
Context: PARTE ESPECIAL › TÍTULO II DOS CRIMES CONTRA O PATRIMÔNIO › CAPÍTULO I DO FURTO

- path `` [inForce] Art. 155 (marginal heading: Furto)
  words: Subtrair, para si ou para outrem, coisa alheia móvel:
- path `pena` [inForce] Pena PENALTY (penalty layer; do not encode)
  words: reclusão, de 1 (um) a 6 (seis) anos, e multa.
  notes: Redação dada pela Lei nº 15.397, de 2026
  penalty read by the kernel: reclusao de 1 ano(s) a 6 ano(s), e multa
- path `p1` [inForce] § 1º
  words: A pena aumenta-se de metade, se o crime é praticado durante o repouso noturno.
  notes: Redação dada pela Lei nº 15.397, de 2026
- path `p2` [inForce] § 2º
  words: Se o criminoso é primário, e é de pequeno valor a coisa furtada, o juiz pode substituir a pena de reclusão pela de detenção, diminuí-la de um a dois terços, ou aplicar somente a pena de multa.
- path `p3` [inForce] § 3º
  words: Equipara-se à coisa móvel a energia elétrica ou qualquer outra que tenha valor econômico.
- path `p4` [inForce] § 4º (marginal heading: Furto qualificado)
  words: A pena é de reclusão, de 2 (dois) a 8 (oito) anos, e multa, se o crime é cometido:
  notes: Redação dada pela Lei nº 15.397, de 2026
  penalty read by the kernel: reclusao de 2 ano(s) a 8 ano(s), e multa
- path `p4/I` [inForce] I -
  words: com destruição ou rompimento de obstáculo à subtração da coisa;
- path `p4/II` [inForce] II -
  words: com abuso de confiança, ou mediante fraude, escalada ou destreza;
- path `p4/III` [inForce] III -
  words: com emprego de chave falsa;
- path `p4/IV` [inForce] IV -
  words: mediante concurso de duas ou mais pessoas.
- path `p4/V` [inForce] V –
  words: contra quaisquer bens que comprometam o funcionamento de órgãos da União, de Estado, do Distrito Federal ou de Município ou de estabelecimentos públicos ou privados que prestem serviços essenciais.
  notes: Redação dada pela Lei nº 15.397, de 2026
- path `p4-A` [inForce] § 4º-A
  words: A pena é de reclusão de 4 (quatro) a 10 (dez) anos e multa, se houver emprego de explosivo ou de artefato análogo que cause perigo comum.
  notes: Incluído pela Lei nº 13.654, de 2018
  penalty read by the kernel: reclusao de 4 ano(s) a 10 ano(s), e multa
- path `p4-B` [inForce] § 4º-B.
  words: A pena é de reclusão, de 4 (quatro) a 10 (dez) anos, e multa, se o furto mediante fraude é cometido por meio de dispositivo eletrônico ou informático, conectado ou não à rede de computadores, com ou sem a violação de mecanismo de segurança ou a utilização de programa malicioso, ou por qualquer outro meio fraudulento análogo.
  notes: Redação dada pela Lei nº 15.397, de 2026
  penalty read by the kernel: reclusao de 4 ano(s) a 10 ano(s), e multa
- path `p4-C` [inForce] § 4º-C.
  words: A pena prevista no § 4º-B deste artigo, considerada a relevância do resultado gravoso:
  notes: Incluído pela Lei nº 14.155, de 2021
  citation `§ 4º` → CP:155 p4 (sameArticle)
- path `p4-C/I` [inForce] I –
  words: aumenta-se de 1/3 (um terço) a 2/3 (dois terços), se o crime é praticado mediante a utilização de servidor mantido fora do território nacional;
  notes: Incluído pela Lei nº 14.155, de 2021
- path `p4-C/II` [inForce] II –
  words: aumenta-se de 1/3 (um terço) ao dobro, se o crime é praticado contra idoso ou vulnerável.
  notes: Incluído pela Lei nº 14.155, de 2021
- path `p5` [inForce] § 5º
  words: A pena é de reclusão, de 4 (quatro) a 10 (dez) anos, e multa, se a subtração for de veículo automotor que venha a ser transportado para outro Estado ou para o exterior.
  notes: Redação dada pela Lei nº 15.397, de 2026
  penalty read by the kernel: reclusao de 4 ano(s) a 10 ano(s), e multa
- path `p6` [inForce] § 6º
  words: A pena é de reclusão, de 4 (quatro) a 10 (dez) anos, e multa, se a subtração for:
  notes: Redação dada pela Lei nº 15.397, de 2026
  penalty read by the kernel: reclusao de 4 ano(s) a 10 ano(s), e multa
- path `p6/I` [inForce] I –
  words: de semovente domesticável de produção, ainda que abatido ou dividido em partes no local da subtração, ou de animal doméstico;
  notes: Redação dada pela Lei nº 15.397, de 2026
- path `p6/II` [inForce] II –
  words: de aparelho de telefonia celular, de computador, inclusive portátil ou do tipo prancheta, ou de qualquer dispositivo eletrônico ou informático semelhante.
  notes: Redação dada pela Lei nº 15.397, de 2026
- path `p7` [inForce] § 7º
  words: A pena é de reclusão, de 4 (quatro) a 10 (dez) anos, e multa, se a subtração for:
  notes: Redação dada pela Lei nº 15.397, de 2026
  penalty read by the kernel: reclusao de 4 ano(s) a 10 ano(s), e multa
- path `p7/I` [inForce] I –
  words: de substâncias explosivas ou de acessórios que, conjunta ou isoladamente, possibilitem sua fabricação, montagem ou emprego;
  notes: Incluído pela Lei nº 15.397, de 2026
- path `p7/II` [inForce] II –
  words: de arma de fogo.
  notes: Incluído pela Lei nº 15.397, de 2026
- path `p8` [inForce] § 8º
  words: A pena é de reclusão, de 2 (dois) a 8 (oito) anos, e multa, se a subtração for de fios, cabos ou equipamentos utilizados para fornecimento ou transmissão de energia elétrica ou de telefonia ou para transferência de dados, bem como equipamentos ou materiais ferroviários ou metroviários, aplicável, em qualquer caso, o disposto no § 2º deste artigo.
  notes: Redação dada pela Lei nº 15.397, de 2026
  penalty read by the kernel: reclusao de 2 ano(s) a 8 ano(s), e multa
  citation `§ 2º` → CP:155 p2 (sameArticle)
- path `p9` [inForce] § 9º
  words: A pena é de reclusão de 4 (quatro) a 10 (dez) anos e multa, se a subtração, para si ou para outrem, de coisa alheia móvel é cometida por integrante de organização criminosa ultraviolenta, grupo paramilitar ou milícia privada, no contexto da atuação ou para a consecução das condutas previstas no art. 2º da lei que institui o marco legal do combate ao crime organizado no Brasil.
  notes: Incluído pela Lei nº 15.358, de 2026
  penalty read by the kernel: reclusao de 4 ano(s) a 10 ano(s), e multa
  citation `art. 2º` → CP:2 caput (explicit)
- path `p10` [inForce] § 10.
  words: A pena é de reclusão, de 4 (quatro) a 10 (dez) anos, e multa, se a subtração for de petróleo e derivados, gás natural e suas frações recuperáveis, álcool etílico hidratado carburante e demais combustíveis fluidos carburantes, inclusive biocombustíveis, e óleos lubrificantes, removidos dos estabelecimentos de produção ou de quaisquer instalações de armazenamento e de transporte de combustíveis, incluídos dutos e unidades de transporte em qualquer modal.
  notes: Incluído pela Lei nº 15.517, de 2026
  penalty read by the kernel: reclusao de 4 ano(s) a 10 ano(s), e multa
- path `p11` [inForce] § 11.
  words: Na hipótese do § 10 deste artigo, a pena é aumentada de 1/3 (um terço), se o crime é praticado:
  notes: Incluído pela Lei nº 15.517, de 2026
  citation `§ 10` → CP:155 p10 (sameArticle)
- path `p11/I` [inForce] I –
  words: com destruição, rompimento de obstáculo à subtração da coisa ou dano de qualquer natureza;
  notes: Incluído pela Lei nº 15.517, de 2026
- path `p11/II` [inForce] II –
  words: mediante o concurso de 2 (duas) ou mais pessoas;
  notes: Incluído pela Lei nº 15.517, de 2026
- path `p11/III` [inForce] III –
  words: com abuso de confiança ou valendo-se de vínculo atual ou passado com o ente lesado; ou
  notes: Incluído pela Lei nº 15.517, de 2026
- path `p11/IV` [inForce] IV –
  words: por ocupante de cargo, de emprego ou de função pública.
  notes: Incluído pela Lei nº 15.517, de 2026
- path `p12` [inForce] § 12.
  words: Na hipótese do § 10 deste artigo, a pena é aumentada de 2/3 (dois terços) se do crime resulta:
  notes: Incluído pela Lei nº 15.517, de 2026
  citation `§ 10` → CP:155 p10 (sameArticle)
- path `p12/I` [inForce] I –
  words: suspensão ou paralisação das atividades do estabelecimento;
  notes: Incluído pela Lei nº 15.517, de 2026
- path `p12/II` [inForce] II –
  words: desabastecimento;
  notes: Incluído pela Lei nº 15.517, de 2026
- path `p12/III` [inForce] III –
  words: incêndio;
  notes: Incluído pela Lei nº 15.517, de 2026
- path `p12/IV` [inForce] IV –
  words: poluição efetiva ou potencial ao meio ambiente;
  notes: Incluído pela Lei nº 15.517, de 2026
- path `p12/V` [inForce] V –
  words: lesão corporal grave; ou
  notes: Incluído pela Lei nº 15.517, de 2026
- path `p12/VI` [inForce] VI –
  words: morte.
  notes: Incluído pela Lei nº 15.517, de 2026

## CP:156
Instrument: Decreto-Lei nº 2.848, de 7 de dezembro de 1940 (Código Penal)
Context: PARTE ESPECIAL › TÍTULO II DOS CRIMES CONTRA O PATRIMÔNIO › CAPÍTULO I DO FURTO

- path `` [inForce] Art. 156 (marginal heading: Furto de coisa comum)
  words: Subtrair o condômino, co-herdeiro ou sócio, para si ou para outrem, a quem legitimamente a detém, a coisa comum:
- path `pena` [inForce] Pena PENALTY (penalty layer; do not encode)
  words: detenção, de seis meses a dois anos, ou multa.
  penalty read by the kernel: detencao de 6 mes(es) a 2 ano(s), ou multa
- path `p1` [inForce] § 1º
  words: Somente se procede mediante representação.
- path `p2` [inForce] § 2º
  words: Não é punível a subtração de coisa comum fungível, cujo valor não excede a quota a que tem direito o agente.

## CP:157
Instrument: Decreto-Lei nº 2.848, de 7 de dezembro de 1940 (Código Penal)
Context: PARTE ESPECIAL › TÍTULO II DOS CRIMES CONTRA O PATRIMÔNIO › CAPÍTULO II DO ROUBO E DA EXTORSÃO

- path `` [inForce] Art. 157 (marginal heading: Roubo)
  words: Subtrair coisa móvel alheia, para si ou para outrem, mediante grave ameaça ou violência a pessoa, ou depois de havê-la, por qualquer meio, reduzido à impossibilidade de resistência:
- path `pena` [inForce] Pena PENALTY (penalty layer; do not encode)
  words: reclusão, de 6 (seis) a 10 (dez) anos, e multa.
  notes: Redação dada pela Lei nº 15.397, de 2026
  penalty read by the kernel: reclusao de 6 ano(s) a 10 ano(s), e multa
- path `p1` [inForce] § 1º
  words: Na mesma pena incorre quem, logo depois de subtraída a coisa, emprega violência contra pessoa ou grave ameaça, a fim de assegurar a impunidade do crime ou a detenção da coisa para si ou para terceiro.
- path `p1-A` [inForce] § 1º-A.
  words: A pena é de reclusão, de 6 (seis) a 12 (doze) anos, e multa, se a subtração for cometida contra quaisquer bens que comprometam o funcionamento de órgãos da União, de Estado, do Distrito Federal ou de Município ou de estabelecimentos públicos ou privados que prestem serviços públicos essenciais.
  notes: Redação dada pela Lei nº 15.397, de 2026
  penalty read by the kernel: reclusao de 6 ano(s) a 12 ano(s), e multa
- path `p2` [inForce] § 2º
  words: A pena aumenta-se de 1/3 (um terço) até metade:
  notes: Redação dada pela Lei nº 13.654, de 2018
- path `p2/I` [revoked] I –
  words: ;
  notes: revogado | Redação dada pela Lei nº 13.654, de 2018
- path `p2/II` [inForce] II -
  words: se há o concurso de duas ou mais pessoas;
- path `p2/III` [inForce] III -
  words: se a vítima está em serviço de transporte de valores e o agente conhece tal circunstância.
- path `p2/IV` [inForce] IV -
  words: se a subtração for de veículo automotor que venha a ser transportado para outro Estado ou para o exterior;
  notes: Incluído pela Lei nº 9.426, de 1996
- path `p2/V` [inForce] V -
  words: se o agente mantém a vítima em seu poder, restringindo sua liberdade.
  notes: Incluído pela Lei nº 9.426, de 1996
- path `p2/VI` [inForce] VI –
  words: se a subtração for de substâncias explosivas ou de acessórios que, conjunta ou isoladamente, possibilitem sua fabricação, montagem ou emprego.
  notes: Incluído pela Lei nº 13.654, de 2018
- path `p2/VII` [inForce] VII -
  words: se a violência ou grave ameaça é exercida com emprego de arma branca;
  notes: Incluído pela Lei nº 13.964, de 2019
- path `p2/VIII` [inForce] VIII –
  words: se a subtração for de fios, cabos ou equipamentos utilizados para fornecimento ou transmissão de energia elétrica ou de telefonia ou para transferência de dados, bem como equipamentos ou materiais ferroviários ou metroviários.
  notes: Incluído pela Lei nº 15.181, de 2025
- path `p2/IX` [inForce] IX –
  words: se a subtração for de aparelho de telefonia celular, de computador, inclusive portátil ou do tipo prancheta, ou de qualquer dispositivo eletrônico ou informático semelhante;
  notes: Incluído pela Lei nº 15.397, de 2026
- path `p2/X` [inForce] X –
  words: se a subtração for de arma de fogo.
  notes: Incluído pela Lei nº 15.397, de 2026
- path `p2/XI` [inForce] XI –
  words: se a subtração for de petróleo e derivados, gás natural e suas frações recuperáveis, álcool etílico hidratado carburante e demais combustíveis fluidos carburantes, inclusive biocombustíveis, e óleos lubrificantes, removidos dos estabelecimentos de produção ou de quaisquer instalações de armazenamento e de transporte de combustíveis, incluídos dutos e unidades de transporte em qualquer modal.
  notes: Incluído pela Lei nº 15.517, de 2026
- path `p2-A` [inForce] § 2º-A
  words: A pena aumenta-se de 2/3 (dois terços):
  notes: Incluído pela Lei nº 13.654, de 2018
- path `p2-A/I` [inForce] I –
  words: se a violência ou ameaça é exercida com emprego de arma de fogo;
  notes: Incluído pela Lei nº 13.654, de 2018
- path `p2-A/II` [inForce] II –
  words: se há destruição ou rompimento de obstáculo mediante o emprego de explosivo ou de artefato análogo que cause perigo comum.
  notes: Incluído pela Lei nº 13.654, de 2018
- path `p2-A/III` [inForce] III –
  words: se do crime previsto no inciso XI do § 2º deste artigo resulta:
  notes: Incluído pela Lei nº 15.517, de 2026
  citation `inciso XI do § 2º` → CP:157 p2/XI (sameArticle)
- path `p2-A/III/a` [inForce] a)
  words: suspensão ou paralisação das atividades do estabelecimento;
  notes: Incluído pela Lei nº 15.517, de 2026
- path `p2-A/III/b` [inForce] b)
  words: desabastecimento;
  notes: Incluído pela Lei nº 15.517, de 2026
- path `p2-A/III/c` [inForce] c)
  words: incêndio;
  notes: Incluído pela Lei nº 15.517, de 2026
- path `p2-A/III/d` [inForce] d)
  words: poluição efetiva ou potencial ao meio ambiente; ou
  notes: Incluído pela Lei nº 15.517, de 2026
- path `p2-A/III/e` [vetoed] e)
  words: .
  notes: Incluído pela Lei nº 15.517, de 2026 | VETADO
- path `p2-B` [inForce] § 2º-B.
  words: Se a violência ou grave ameaça é exercida com emprego de arma de fogo de uso restrito ou proibido, aplica-se em dobro a pena prevista no caput deste artigo.
  notes: Incluído pela Lei nº 13.964, de 2019
  citation `caput` → CP:157 caput (sameArticle)
- path `p3` [inForce] § 3º
  words: Se da violência resulta:
  notes: Redação dada pela Lei nº 13.654, de 2018
- path `p3/I` [inForce] I –
  words: lesão corporal grave, a pena é de reclusão de 7 (sete) a 18 (dezoito) anos, e multa;
  notes: Incluído pela Lei nº 13.654, de 2018
  penalty read by the kernel: reclusao de 7 ano(s) a 18 ano(s), e multa
- path `p3/II` [inForce] II –
  words: morte, a pena é de reclusão, de 24 (vinte e quatro) a 30 (trinta) anos, e multa.
  notes: Redação dada pela Lei nº 15.397, de 2026
  penalty read by the kernel: reclusao de 24 ano(s) a 30 ano(s), e multa
- path `p4` [inForce] § 4º
  words: Se a violência ou grave ameaça é cometida por integrante de organização criminosa ultraviolenta, grupo paramilitar ou milícia privada, no contexto da atuação ou para a consecução das condutas previstas no art. 2º da lei que institui o marco legal do combate ao crime organizado no Brasil, aplica-se em triplo a pena prevista no caput deste artigo, desprezadas as demais causas de aumento.
  notes: Incluído pela Lei nº 15.358, de 2026
  citation `art. 2º` → CP:2 caput (explicit)
  citation `caput` → CP:157 caput (sameArticle)
- path `p5` [inForce] § 5º
  words: Se o crime previsto no inciso II do § 3º deste artigo é cometido por integrante de organização criminosa ultraviolenta, grupo paramilitar ou milícia privada, no contexto da atuação ou para a consecução das condutas previstas no art. 2º da lei que institui o marco legal do combate ao crime organizado no Brasil, e da violência resulta morte:
  notes: Incluído pela Lei nº 15.358, de 2026
  citation `art. 2º` → CP:2 caput (explicit)
  citation `inciso II do § 3º` → CP:157 p3/II (sameArticle)
- path `p5/pena` [inForce] Pena PENALTY (penalty layer; do not encode)
  words: reclusão, de 20 (vinte) a 40 (quarenta) anos, e multa.
  notes: Incluído pela Lei nº 15.358, de 2026
  penalty read by the kernel: reclusao de 20 ano(s) a 40 ano(s), e multa

## CP:158
Instrument: Decreto-Lei nº 2.848, de 7 de dezembro de 1940 (Código Penal)
Context: PARTE ESPECIAL › TÍTULO II DOS CRIMES CONTRA O PATRIMÔNIO › CAPÍTULO II DO ROUBO E DA EXTORSÃO

- path `` [inForce] Art. 158 (marginal heading: Extorsão)
  words: Constranger alguém, mediante violência ou grave ameaça, e com o intuito de obter para si ou para outrem indevida vantagem econômica, a fazer, tolerar que se faça ou deixar de fazer alguma coisa:
- path `pena` [inForce] Pena PENALTY (penalty layer; do not encode)
  words: reclusão, de quatro a dez anos, e multa.
  penalty read by the kernel: reclusao de 4 ano(s) a 10 ano(s), e multa
- path `p1` [inForce] § 1º
  words: Se o crime é cometido por duas ou mais pessoas, ou com emprego de arma, aumenta-se a pena de um terço até metade.
- path `p2` [inForce] § 2º
  words: Aplica-se à extorsão praticada mediante violência o disposto no § 3º do artigo anterior.
  notes: Vide Lei nº 8.072, de 25.7.90
  citation `§ 3º do artigo anterior` → CP:157 p3 (previousArticle)
- path `p3` [inForce] § 3o
  words: Se o crime é cometido mediante a restrição da liberdade da vítima, e essa condição é necessária para a obtenção da vantagem econômica, a pena é de reclusão, de 6 (seis) a 12 (doze) anos, além da multa; se resulta lesão corporal grave ou morte, aplicam-se as penas previstas no art. 159, §§ 2o e 3o, respectivamente.
  notes: Incluído pela Lei nº 11.923, de 2009
  penalty read by the kernel: reclusao de 6 ano(s) a 12 ano(s), e multa
  citation `art. 159, §§ 2o e 3o` → CP:159 p2, CP:159 p3 (explicit)
- path `p4` [inForce] § 4º
  words: Se os crimes previstos neste artigo são cometidos por integrante de organização criminosa, grupo paramilitar ou milícia privada, no contexto da atuação ou para a consecução das condutas previstas, aplica-se em triplo a respectiva pena.
  notes: Incluído pela Lei nº 15.358, de 2026

## CP:159
Instrument: Decreto-Lei nº 2.848, de 7 de dezembro de 1940 (Código Penal)
Context: PARTE ESPECIAL › TÍTULO II DOS CRIMES CONTRA O PATRIMÔNIO › CAPÍTULO II DO ROUBO E DA EXTORSÃO

- path `` [inForce] Art. 159 (marginal heading: Extorsão mediante seqüestro)
  words: Seqüestrar pessoa com o fim de obter, para si ou para outrem, qualquer vantagem, como condição ou preço do resgate:
  notes: Vide Lei nº 8.072, de 25.7.90 | Vide Lei nº 10.446, de 2002
- path `pena` [inForce] Pena PENALTY (penalty layer; do not encode)
  words: reclusão, de oito a quinze anos.
  notes: Redação dada pela Lei nº 8.072, de 25.7.1990
  penalty read by the kernel: reclusao de 8 ano(s) a 15 ano(s)
- path `p1` [inForce] § 1o
  words: Se o seqüestro dura mais de 24 (vinte e quatro) horas, se o seqüestrado é menor de 18 (dezoito) ou maior de 60 (sessenta) anos, ou se o crime é cometido por bando ou quadrilha.
  notes: Vide Lei nº 8.072, de 25.7.90 | Redação dada pela Lei nº 10.741, de 2003
- path `p1/pena` [inForce] Pena PENALTY (penalty layer; do not encode)
  words: reclusão, de doze a vinte anos.
  notes: Redação dada pela Lei nº 8.072, de 25.7.1990
  penalty read by the kernel: reclusao de 12 ano(s) a 20 ano(s)
- path `p2` [inForce] § 2º
  words: Se do fato resulta lesão corporal de natureza grave:
  notes: Vide Lei nº 8.072, de 25.7.90
- path `p2/pena` [inForce] Pena PENALTY (penalty layer; do not encode)
  words: reclusão, de dezesseis a vinte e quatro anos.
  notes: Redação dada pela Lei nº 8.072, de 25.7.1990
  penalty read by the kernel: reclusao de 16 ano(s) a 24 ano(s)
- path `p3` [inForce] § 3º
  words: Se resulta a morte:
  notes: Vide Lei nº 8.072, de 25.7.90
- path `p3/pena` [inForce] Pena PENALTY (penalty layer; do not encode)
  words: reclusão, de vinte e quatro a trinta anos.
  notes: Redação dada pela Lei nº 8.072, de 25.7.1990
  penalty read by the kernel: reclusao de 24 ano(s) a 30 ano(s)
- path `p4` [inForce] § 4º
  words: Se o crime é cometido em concurso, o concorrente que o denunciar à autoridade, facilitando a libertação do seqüestrado, terá sua pena reduzida de um a dois terços.
  notes: Redação dada pela Lei nº 9.269, de 1996
- path `p5` [inForce] § 5º
  words: Se os crimes previstos neste artigo são cometidos por integrante de organização criminosa ultraviolenta, grupo paramilitar ou milícia privada, no contexto da atuação ou para a consecução das condutas previstas no art. 2º da lei que institui o marco legal do combate ao crime organizado no Brasil, aumenta-se a respectiva pena em 2/3 (dois terços).
  notes: Incluído pela Lei nº 15.358, de 2026
  citation `art. 2º` → CP:2 caput (explicit)

## CP:160
Instrument: Decreto-Lei nº 2.848, de 7 de dezembro de 1940 (Código Penal)
Context: PARTE ESPECIAL › TÍTULO II DOS CRIMES CONTRA O PATRIMÔNIO › CAPÍTULO II DO ROUBO E DA EXTORSÃO

- path `` [inForce] Art. 160 (marginal heading: Extorsão indireta)
  words: Exigir ou receber, como garantia de dívida, abusando da situação de alguém, documento que pode dar causa a procedimento criminal contra a vítima ou contra terceiro:
- path `pena` [inForce] Pena PENALTY (penalty layer; do not encode)
  words: reclusão, de um a três anos, e multa.
  penalty read by the kernel: reclusao de 1 ano(s) a 3 ano(s), e multa

## CP:161
Instrument: Decreto-Lei nº 2.848, de 7 de dezembro de 1940 (Código Penal)
Context: PARTE ESPECIAL › TÍTULO II DOS CRIMES CONTRA O PATRIMÔNIO › CAPÍTULO III DA USURPAÇÃO

- path `` [inForce] Art. 161 (marginal heading: Alteração de limites)
  words: Suprimir ou deslocar tapume, marco, ou qualquer outro sinal indicativo de linha divisória, para apropriar-se, no todo ou em parte, de coisa imóvel alheia:
- path `pena` [inForce] Pena PENALTY (penalty layer; do not encode)
  words: detenção, de um a seis meses, e multa.
  penalty read by the kernel: detencao de 1 mes(es) a 6 mes(es), e multa
- path `p1` [inForce] § 1º
  words: Na mesma pena incorre quem:
- path `p1/I` [inForce] I - (marginal heading: Usurpação de águas)
  words: desvia ou represa, em proveito próprio ou de outrem, águas alheias;
- path `p1/II` [inForce] II - (marginal heading: Esbulho possessório)
  words: invade, com violência a pessoa ou grave ameaça, ou mediante concurso de mais de duas pessoas, terreno ou edifício alheio, para o fim de esbulho possessório.
- path `p2` [inForce] § 2º
  words: Se o agente usa de violência, incorre também na pena a esta cominada.
- path `p3` [inForce] § 3º
  words: Se a propriedade é particular, e não há emprego de violência, somente se procede mediante queixa.

## CP:162
Instrument: Decreto-Lei nº 2.848, de 7 de dezembro de 1940 (Código Penal)
Context: PARTE ESPECIAL › TÍTULO II DOS CRIMES CONTRA O PATRIMÔNIO › CAPÍTULO III DA USURPAÇÃO

- path `` [inForce] Art. 162 (marginal heading: Supressão ou alteração de marca em animais)
  words: Suprimir ou alterar, indevidamente, em gado ou rebanho alheio, marca ou sinal indicativo de propriedade:
- path `pena` [inForce] Pena PENALTY (penalty layer; do not encode)
  words: detenção, de seis meses a três anos, e multa.
  penalty read by the kernel: detencao de 6 mes(es) a 3 ano(s), e multa

## CP:163
Instrument: Decreto-Lei nº 2.848, de 7 de dezembro de 1940 (Código Penal)
Context: PARTE ESPECIAL › TÍTULO II DOS CRIMES CONTRA O PATRIMÔNIO › CAPÍTULO IV DO DANO

- path `` [inForce] Art. 163 (marginal heading: Dano)
  words: Destruir, inutilizar ou deteriorar coisa alheia:
- path `pena` [inForce] Pena PENALTY (penalty layer; do not encode)
  words: detenção, de um a seis meses, ou multa.
  penalty read by the kernel: detencao de 1 mes(es) a 6 mes(es), ou multa
- path `pu` [inForce] Parágrafo único (marginal heading: Dano qualificado)
  words: Se o crime é cometido:
- path `pu/I` [inForce] I -
  words: com violência à pessoa ou grave ameaça;
- path `pu/II` [inForce] II -
  words: com emprego de substância inflamável ou explosiva, se o fato não constitui crime mais grave
- path `pu/III` [inForce] III -
  words: contra o patrimônio da União, de Estado, do Distrito Federal, de Município ou de autarquia, fundação pública, empresa pública, sociedade de economia mista ou empresa concessionária de serviços públicos;
  notes: Redação dada pela Lei nº 13.531, de 2017
- path `pu/IV` [inForce] IV -
  words: por motivo egoístico ou com prejuízo considerável para a vítima:
- path `pu/pena` [inForce] Pena PENALTY (penalty layer; do not encode)
  words: detenção, de seis meses a três anos, e multa, além da pena correspondente à violência.
  penalty read by the kernel: detencao de 6 mes(es) a 3 ano(s), e multa

## CP:164
Instrument: Decreto-Lei nº 2.848, de 7 de dezembro de 1940 (Código Penal)
Context: PARTE ESPECIAL › TÍTULO II DOS CRIMES CONTRA O PATRIMÔNIO › CAPÍTULO IV DO DANO

- path `` [inForce] Art. 164 (marginal heading: Introdução ou abandono de animais em propriedade alheia)
  words: Introduzir ou deixar animais em propriedade alheia, sem consentimento de quem de direito, desde que o fato resulte prejuízo:
- path `pena` [inForce] Pena PENALTY (penalty layer; do not encode)
  words: detenção, de quinze dias a seis meses, ou multa.
  penalty read by the kernel: detencao de 15 dia(s) a 6 mes(es), ou multa

## CP:165
Instrument: Decreto-Lei nº 2.848, de 7 de dezembro de 1940 (Código Penal)
Context: PARTE ESPECIAL › TÍTULO II DOS CRIMES CONTRA O PATRIMÔNIO › CAPÍTULO IV DO DANO

- path `` [inForce] Art. 165 (marginal heading: Dano em coisa de valor artístico, arqueológico ou histórico)
  words: Destruir, inutilizar ou deteriorar coisa tombada pela autoridade competente em virtude de valor artístico, arqueológico ou histórico:
- path `pena` [inForce] Pena PENALTY (penalty layer; do not encode)
  words: detenção, de seis meses a dois anos, e multa.
  penalty read by the kernel: detencao de 6 mes(es) a 2 ano(s), e multa

## CP:166
Instrument: Decreto-Lei nº 2.848, de 7 de dezembro de 1940 (Código Penal)
Context: PARTE ESPECIAL › TÍTULO II DOS CRIMES CONTRA O PATRIMÔNIO › CAPÍTULO IV DO DANO

- path `` [inForce] Art. 166 (marginal heading: Alteração de local especialmente protegido)
  words: Alterar, sem licença da autoridade competente, o aspecto de local especialmente protegido por lei:
- path `pena` [inForce] Pena PENALTY (penalty layer; do not encode)
  words: detenção, de um mês a um ano, ou multa.
  penalty read by the kernel: detencao de 1 mes(es) a 1 ano(s), ou multa

## CP:167
Instrument: Decreto-Lei nº 2.848, de 7 de dezembro de 1940 (Código Penal)
Context: PARTE ESPECIAL › TÍTULO II DOS CRIMES CONTRA O PATRIMÔNIO › CAPÍTULO IV DO DANO

- path `` [inForce] Art. 167 (marginal heading: Ação penal)
  words: Nos casos do art. 163, do inciso IV do seu parágrafo e do art. 164, somente se procede mediante queixa.
  citation `art. 163` → CP:163 caput (explicit)
  citation `art. 164` → CP:164 caput (explicit)
  citation `inciso IV` → CP:163 pu/IV (contextual)

## CP:168
Instrument: Decreto-Lei nº 2.848, de 7 de dezembro de 1940 (Código Penal)
Context: PARTE ESPECIAL › TÍTULO II DOS CRIMES CONTRA O PATRIMÔNIO › CAPÍTULO V DA APROPRIAÇÃO INDÉBITA

- path `` [inForce] Art. 168 (marginal heading: Apropriação indébita)
  words: Apropriar-se de coisa alheia móvel, de que tem a posse ou a detenção:
- path `pena` [inForce] Pena PENALTY (penalty layer; do not encode)
  words: reclusão, de um a quatro anos, e multa.
  penalty read by the kernel: reclusao de 1 ano(s) a 4 ano(s), e multa
- path `p1` [inForce] § 1º (marginal heading: Aumento de pena)
  words: A pena é aumentada de um terço, quando o agente recebeu a coisa:
- path `p1/I` [inForce] I -
  words: em depósito necessário;
- path `p1/II` [inForce] II -
  words: na qualidade de tutor, curador, síndico, liquidatário, inventariante, testamenteiro ou depositário judicial;
- path `p1/III` [inForce] III -
  words: em razão de ofício, emprego ou profissão.

## CP:168-A
Instrument: Decreto-Lei nº 2.848, de 7 de dezembro de 1940 (Código Penal)
Context: PARTE ESPECIAL › TÍTULO II DOS CRIMES CONTRA O PATRIMÔNIO › CAPÍTULO V DA APROPRIAÇÃO INDÉBITA

- path `` [inForce] Art. 168-A. (marginal heading: Apropriação indébita previdenciária)
  words: Deixar de repassar à previdência social as contribuições recolhidas dos contribuintes, no prazo e forma legal ou convencional:
  notes: Incluído pela Lei nº 9.983, de 2000
- path `pena` [inForce] Pena PENALTY (penalty layer; do not encode)
  words: reclusão, de 2 (dois) a 5 (cinco) anos, e multa.
  notes: Incluído pela Lei nº 9.983, de 2000
  penalty read by the kernel: reclusao de 2 ano(s) a 5 ano(s), e multa
- path `p1` [inForce] § 1o
  words: Nas mesmas penas incorre quem deixar de:
  notes: Incluído pela Lei nº 9.983, de 2000
- path `p1/I` [inForce] I –
  words: recolher, no prazo legal, contribuição ou outra importância destinada à previdência social que tenha sido descontada de pagamento efetuado a segurados, a terceiros ou arrecadada do público;
  notes: Incluído pela Lei nº 9.983, de 2000
- path `p1/II` [inForce] II –
  words: recolher contribuições devidas à previdência social que tenham integrado despesas contábeis ou custos relativos à venda de produtos ou à prestação de serviços;
  notes: Incluído pela Lei nº 9.983, de 2000
- path `p1/III` [inForce] III -
  words: pagar benefício devido a segurado, quando as respectivas cotas ou valores já tiverem sido reembolsados à empresa pela previdência social.
  notes: Incluído pela Lei nº 9.983, de 2000
- path `p2` [inForce] § 2o
  words: É extinta a punibilidade se o agente, espontaneamente, declara, confessa e efetua o pagamento das contribuições, importâncias ou valores e presta as informações devidas à previdência social, na forma definida em lei ou regulamento, antes do início da ação fiscal.
  notes: Incluído pela Lei nº 9.983, de 2000
- path `p3` [inForce] § 3o
  words: É facultado ao juiz deixar de aplicar a pena ou aplicar somente a de multa se o agente for primário e de bons antecedentes, desde que:
  notes: Incluído pela Lei nº 9.983, de 2000
- path `p3/I` [inForce] I –
  words: tenha promovido, após o início da ação fiscal e antes de oferecida a denúncia, o pagamento da contribuição social previdenciária, inclusive acessórios; ou
  notes: Incluído pela Lei nº 9.983, de 2000
- path `p3/II` [inForce] II –
  words: o valor das contribuições devidas, inclusive acessórios, seja igual ou inferior àquele estabelecido pela previdência social, administrativamente, como sendo o mínimo para o ajuizamento de suas execuções fiscais.
  notes: Incluído pela Lei nº 9.983, de 2000
- path `p4` [inForce] § 4o
  words: A faculdade prevista no § 3o deste artigo não se aplica aos casos de parcelamento de contribuições cujo valor, inclusive dos acessórios, seja superior àquele estabelecido, administrativamente, como sendo o mínimo para o ajuizamento de suas execuções fiscais.
  notes: Incluído pela Lei nº 13.606, de 2018
  citation `§ 3o` → CP:168-A p3 (sameArticle)
- path `p5` [inForce] § 5º
  words: A extinção de punibilidade de que trata o § 2º deste artigo não se aplica ao agente declarado devedor contumaz em decisão administrativa definitiva e inscrito no Cadastro Informativo dos créditos não quitados do setor público federal (Cadin), previsto na Lei nº 10.522, de 19 de julho de 2002.
  notes: Incluído pela Lei Complementar nº 225, de 2026
  citation `§ 2º` → CP:168-A p2 (sameArticle)
- path `p6` [inForce] § 6º
  words: O fato de o agente deixar de ser considerado devedor contumaz não afasta o disposto no § 5º deste artigo em relação aos atos praticados no período em que era assim considerado.
  notes: Incluído pela Lei Complementar nº 225, de 2026
  citation `§ 5º` → CP:168-A p5 (sameArticle)

## CP:169
Instrument: Decreto-Lei nº 2.848, de 7 de dezembro de 1940 (Código Penal)
Context: PARTE ESPECIAL › TÍTULO II DOS CRIMES CONTRA O PATRIMÔNIO › CAPÍTULO V DA APROPRIAÇÃO INDÉBITA

- path `` [inForce] Art. 169 (marginal heading: Apropriação de coisa havida por erro, caso fortuito ou força da natureza)
  words: Apropriar-se alguém de coisa alheia vinda ao seu poder por erro, caso fortuito ou força da natureza:
- path `pena` [inForce] Pena PENALTY (penalty layer; do not encode)
  words: detenção, de um mês a um ano, ou multa.
  penalty read by the kernel: detencao de 1 mes(es) a 1 ano(s), ou multa
- path `pu` [inForce] Parágrafo único
  words: Na mesma pena incorre:
- path `pu/I` [inForce] I - (marginal heading: Apropriação de tesouro)
  words: quem acha tesouro em prédio alheio e se apropria, no todo ou em parte, da quota a que tem direito o proprietário do prédio;
- path `pu/II` [inForce] II - (marginal heading: Apropriação de coisa achada)
  words: quem acha coisa alheia perdida e dela se apropria, total ou parcialmente, deixando de restituí-la ao dono ou legítimo possuidor ou de entregá-la à autoridade competente, dentro no prazo de quinze dias.

## CP:170
Instrument: Decreto-Lei nº 2.848, de 7 de dezembro de 1940 (Código Penal)
Context: PARTE ESPECIAL › TÍTULO II DOS CRIMES CONTRA O PATRIMÔNIO › CAPÍTULO V DA APROPRIAÇÃO INDÉBITA

- path `` [inForce] Art. 170
  words: Nos crimes previstos neste Capítulo, aplica-se o disposto no art. 155, § 2º.
  citation `art. 155, § 2º` → CP:155 p2 (explicit)

## CP:171
Instrument: Decreto-Lei nº 2.848, de 7 de dezembro de 1940 (Código Penal)
Context: PARTE ESPECIAL › TÍTULO II DOS CRIMES CONTRA O PATRIMÔNIO › CAPÍTULO VI DO ESTELIONATO E OUTRAS FRAUDES

- path `` [inForce] Art. 171 (marginal heading: Estelionato)
  words: Obter, para si ou para outrem, vantagem ilícita, em prejuízo alheio, induzindo ou mantendo alguém em erro, mediante artifício, ardil, ou qualquer outro meio fraudulento:
- path `pena` [inForce] Pena PENALTY (penalty layer; do not encode)
  words: reclusão, de 1 (um) a 5 (cinco) anos, e multa.
  notes: Redação dada pela Lei nº 15.397, de 2026
  penalty read by the kernel: reclusao de 1 ano(s) a 5 ano(s), e multa
- path `p1` [inForce] § 1º
  words: Se o criminoso é primário, e é de pequeno valor o prejuízo, o juiz pode aplicar a pena conforme o disposto no art. 155, § 2º.
  citation `art. 155, § 2º` → CP:155 p2 (explicit)
- path `p2` [inForce] § 2º
  words: Nas mesmas penas incorre quem:
- path `p2/I` [inForce] I - (marginal heading: Disposição de coisa alheia como própria)
  words: vende, permuta, dá em pagamento, em locação ou em garantia coisa alheia como própria;
- path `p2/II` [inForce] II - (marginal heading: Alienação ou oneração fraudulenta de coisa própria)
  words: vende, permuta, dá em pagamento ou em garantia coisa própria inalienável, gravada de ônus ou litigiosa, ou imóvel que prometeu vender a terceiro, mediante pagamento em prestações, silenciando sobre qualquer dessas circunstâncias;
- path `p2/III` [inForce] III - (marginal heading: Defraudação de penhor)
  words: defrauda, mediante alienação não consentida pelo credor ou por outro modo, a garantia pignoratícia, quando tem a posse do objeto empenhado;
- path `p2/IV` [inForce] IV - (marginal heading: Fraude na entrega de coisa)
  words: defrauda substância, qualidade ou quantidade de coisa que deve entregar a alguém;
- path `p2/V` [inForce] V - (marginal heading: Fraude para recebimento de indenização ou valor de seguro)
  words: destrói, total ou parcialmente, ou oculta coisa própria, ou lesa o próprio corpo ou a saúde, ou agrava as conseqüências da lesão ou doença, com o intuito de haver indenização ou valor de seguro;
- path `p2/VI` [inForce] VI - (marginal heading: Fraude no pagamento por meio de cheque)
  words: emite cheque, sem suficiente provisão de fundos em poder do sacado, ou lhe frustra o pagamento.
- path `p2/VII` [inForce] VII – (marginal heading: Cessão de conta laranja)
  words: cede, gratuita ou onerosamente, conta bancária para que nela transitem recursos destinados ao financiamento de atividade criminosa ou que dela sejam fruto.
  notes: Incluído pela Lei nº 15.397, de 2026
- path `p2-A` [inForce] § 2º-A. (marginal heading: Fraude eletrônica)
  words: A pena é de reclusão, de 4 (quatro) a 8 (oito) anos, e multa, se a fraude é cometida com a utilização de informações fornecidas pela vítima ou por terceiro induzido a erro por meio de redes sociais, contatos telefônicos, envio de correio eletrônico fraudulento, duplicação de dispositivo eletrônico ou aplicação de internet, ou por qualquer outro meio fraudulento análogo.
  notes: Redação dada pela Lei nº 15.397, de 2026
  penalty read by the kernel: reclusao de 4 ano(s) a 8 ano(s), e multa
- path `p2-B` [inForce] § 2º-B.
  words: A pena prevista no § 2º-A deste artigo, considerada a relevância do resultado gravoso, aumenta-se de 1/3 (um terço) a 2/3 (dois terços), se o crime é praticado mediante a utilização de servidor mantido fora do território nacional.
  notes: Incluído pela Lei nº 14.155, de 2021
  citation `§ 2º` → CP:171 p2 (sameArticle)
- path `p3` [inForce] § 3º
  words: A pena aumenta-se de um terço, se o crime é cometido em detrimento de entidade de direito público ou de instituto de economia popular, assistência social ou beneficência.
- path `p4` [inForce] § 4º (marginal heading: Estelionato contra idoso ou vulnerável)
  words: A pena aumenta-se de 1/3 (um terço) ao dobro, se o crime é cometido contra idoso ou vulnerável, considerada a relevância do resultado gravoso.
  notes: Redação dada pela Lei nº 14.155, de 2021
- path `p5` [revoked] § 5º.
  words: 
  notes: Revogado | Redação dada pela Lei nº 15.397, de 2026
- path `p5/I` [revoked] I –
  words: ;
  notes: Revogado | Redação dada pela Lei nº 15.397, de 2026
- path `p5/II` [revoked] II –
  words: ;
  notes: Revogado | Redação dada pela Lei nº 15.397, de 2026
- path `p5/III` [revoked] III –
  words: ;
  notes: Revogado | Redação dada pela Lei nº 15.397, de 2026
- path `p5/IV` [revoked] IV –
  words: .
  notes: Revogado | Redação dada pela Lei nº 15.397, de 2026

## CP:171-A
Instrument: Decreto-Lei nº 2.848, de 7 de dezembro de 1940 (Código Penal)
Context: PARTE ESPECIAL › TÍTULO II DOS CRIMES CONTRA O PATRIMÔNIO › CAPÍTULO VI DO ESTELIONATO E OUTRAS FRAUDES

- path `` [inForce] Art. 171-A.
  words: Organizar, gerir, ofertar ou distribuir carteiras ou intermediar operações que envolvam ativos virtuais, valores mobiliários ou quaisquer ativos financeiros com o fim de obter vantagem ilícita, em prejuízo alheio, induzindo ou mantendo alguém em erro, mediante artifício, ardil ou qualquer outro meio fraudulento.
  notes: Incluído pela Lei nº 14.478, de 2022 | Vigência
- path `pena` [inForce] Pena PENALTY (penalty layer; do not encode)
  words: reclusão, de 4 (quatro) a 8 (oito) anos, e multa.
  notes: Incluído pela Lei nº 14.478, de 2022 | Vigência
  penalty read by the kernel: reclusao de 4 ano(s) a 8 ano(s), e multa

## CP:172
Instrument: Decreto-Lei nº 2.848, de 7 de dezembro de 1940 (Código Penal)
Context: PARTE ESPECIAL › TÍTULO II DOS CRIMES CONTRA O PATRIMÔNIO › CAPÍTULO VI DO ESTELIONATO E OUTRAS FRAUDES

- path `` [inForce] Art. 172 (marginal heading: Duplicata simulada)
  words: Emitir fatura, duplicata ou nota de venda que não corresponda à mercadoria vendida, em quantidade ou qualidade, ou ao serviço prestado.
  notes: Redação dada pela Lei nº 8.137, de 27.12.1990
- path `pena` [inForce] Pena PENALTY (penalty layer; do not encode)
  words: detenção, de 2 (dois) a 4 (quatro) anos, e multa.
  notes: Redação dada pela Lei nº 8.137, de 27.12.1990
  penalty read by the kernel: detencao de 2 ano(s) a 4 ano(s), e multa
- path `pu` [inForce] Parágrafo único
  words: Nas mesmas penas incorrerá aquêle que falsificar ou adulterar a escrituração do Livro de Registro de Duplicatas.
  notes: Incluído pela Lei nº 5.474. de 1968

## CP:173
Instrument: Decreto-Lei nº 2.848, de 7 de dezembro de 1940 (Código Penal)
Context: PARTE ESPECIAL › TÍTULO II DOS CRIMES CONTRA O PATRIMÔNIO › CAPÍTULO VI DO ESTELIONATO E OUTRAS FRAUDES

- path `` [inForce] Art. 173 (marginal heading: Abuso de incapazes)
  words: Abusar, em proveito próprio ou alheio, de necessidade, paixão ou inexperiência de menor, ou da alienação ou debilidade mental de outrem, induzindo qualquer deles à prática de ato suscetível de produzir efeito jurídico, em prejuízo próprio ou de terceiro:
- path `pena` [inForce] Pena PENALTY (penalty layer; do not encode)
  words: reclusão, de dois a seis anos, e multa.
  penalty read by the kernel: reclusao de 2 ano(s) a 6 ano(s), e multa

## CP:174
Instrument: Decreto-Lei nº 2.848, de 7 de dezembro de 1940 (Código Penal)
Context: PARTE ESPECIAL › TÍTULO II DOS CRIMES CONTRA O PATRIMÔNIO › CAPÍTULO VI DO ESTELIONATO E OUTRAS FRAUDES

- path `` [inForce] Art. 174 (marginal heading: Induzimento à especulação)
  words: Abusar, em proveito próprio ou alheio, da inexperiência ou da simplicidade ou inferioridade mental de outrem, induzindo-o à prática de jogo ou aposta, ou à especulação com títulos ou mercadorias, sabendo ou devendo saber que a operação é ruinosa:
- path `pena` [inForce] Pena PENALTY (penalty layer; do not encode)
  words: reclusão, de um a três anos, e multa.
  penalty read by the kernel: reclusao de 1 ano(s) a 3 ano(s), e multa

## CP:175
Instrument: Decreto-Lei nº 2.848, de 7 de dezembro de 1940 (Código Penal)
Context: PARTE ESPECIAL › TÍTULO II DOS CRIMES CONTRA O PATRIMÔNIO › CAPÍTULO VI DO ESTELIONATO E OUTRAS FRAUDES

- path `` [inForce] Art. 175 (marginal heading: Fraude no comércio)
  words: Enganar, no exercício de atividade comercial, o adquirente ou consumidor:
- path `I` [inForce] I -
  words: vendendo, como verdadeira ou perfeita, mercadoria falsificada ou deteriorada;
- path `II` [inForce] II -
  words: entregando uma mercadoria por outra:
- path `pena` [inForce] Pena PENALTY (penalty layer; do not encode)
  words: detenção, de seis meses a dois anos, ou multa.
  penalty read by the kernel: detencao de 6 mes(es) a 2 ano(s), ou multa
- path `p1` [inForce] § 1º
  words: Alterar em obra que lhe é encomendada a qualidade ou o peso de metal ou substituir, no mesmo caso, pedra verdadeira por falsa ou por outra de menor valor; vender pedra falsa por verdadeira; vender, como precioso, metal de ou outra qualidade:
- path `p1/pena` [inForce] Pena PENALTY (penalty layer; do not encode)
  words: reclusão, de um a cinco anos, e multa.
  penalty read by the kernel: reclusao de 1 ano(s) a 5 ano(s), e multa
- path `p2` [inForce] § 2º
  words: É aplicável o disposto no art. 155, § 2º.
  citation `art. 155, § 2º` → CP:155 p2 (explicit)

## CP:176
Instrument: Decreto-Lei nº 2.848, de 7 de dezembro de 1940 (Código Penal)
Context: PARTE ESPECIAL › TÍTULO II DOS CRIMES CONTRA O PATRIMÔNIO › CAPÍTULO VI DO ESTELIONATO E OUTRAS FRAUDES

- path `` [inForce] Art. 176 (marginal heading: Outras fraudes)
  words: Tomar refeição em restaurante, alojar-se em hotel ou utilizar-se de meio de transporte sem dispor de recursos para efetuar o pagamento:
- path `pena` [inForce] Pena PENALTY (penalty layer; do not encode)
  words: detenção, de quinze dias a dois meses, ou multa.
  penalty read by the kernel: detencao de 15 dia(s) a 2 mes(es), ou multa
- path `pu` [inForce] Parágrafo único
  words: Somente se procede mediante representação, e o juiz pode, conforme as circunstâncias, deixar de aplicar a pena.

## CP:177
Instrument: Decreto-Lei nº 2.848, de 7 de dezembro de 1940 (Código Penal)
Context: PARTE ESPECIAL › TÍTULO II DOS CRIMES CONTRA O PATRIMÔNIO › CAPÍTULO VI DO ESTELIONATO E OUTRAS FRAUDES

- path `` [inForce] Art. 177 (marginal heading: Fraudes e abusos na fundação ou administração de sociedade por ações)
  words: Promover a fundação de sociedade por ações, fazendo, em prospecto ou em comunicação ao público ou à assembléia, afirmação falsa sobre a constituição da sociedade, ou ocultando fraudulentamente fato a ela relativo:
- path `pena` [inForce] Pena PENALTY (penalty layer; do not encode)
  words: reclusão, de um a quatro anos, e multa, se o fato não constitui crime contra a economia popular.
  penalty read by the kernel: reclusao de 1 ano(s) a 4 ano(s), e multa
- path `p1` [inForce] § 1º
  words: Incorrem na mesma pena, se o fato não constitui crime contra a economia popular:
  notes: Vide Lei nº 1.521, de 1951
- path `p1/I` [inForce] I -
  words: o diretor, o gerente ou o fiscal de sociedade por ações, que, em prospecto, relatório, parecer, balanço ou comunicação ao público ou à assembléia, faz afirmação falsa sobre as condições econômicas da sociedade, ou oculta fraudulentamente, no todo ou em parte, fato a elas relativo;
- path `p1/II` [inForce] II -
  words: o diretor, o gerente ou o fiscal que promove, por qualquer artifício, falsa cotação das ações ou de outros títulos da sociedade;
- path `p1/III` [inForce] III -
  words: o diretor ou o gerente que toma empréstimo à sociedade ou usa, em proveito próprio ou de terceiro, dos bens ou haveres sociais, sem prévia autorização da assembléia geral;
- path `p1/IV` [inForce] IV -
  words: o diretor ou o gerente que compra ou vende, por conta da sociedade, ações por ela emitidas, salvo quando a lei o permite;
- path `p1/V` [inForce] V -
  words: o diretor ou o gerente que, como garantia de crédito social, aceita em penhor ou em caução ações da própria sociedade;
- path `p1/VI` [inForce] VI -
  words: o diretor ou o gerente que, na falta de balanço, em desacordo com este, ou mediante balanço falso, distribui lucros ou dividendos fictícios;
- path `p1/VII` [inForce] VII -
  words: o diretor, o gerente ou o fiscal que, por interposta pessoa, ou conluiado com acionista, consegue a aprovação de conta ou parecer;
- path `p1/VIII` [inForce] VIII -
  words: o liquidante, nos casos dos ns. I, II, III, IV, V e VII;
- path `p1/IX` [inForce] IX -
  words: o representante da sociedade anônima estrangeira, autorizada a funcionar no País, que pratica os atos mencionados nos ns. I e II, ou dá falsa informação ao Governo.
- path `p2` [inForce] § 2º
  words: Incorre na pena de detenção, de seis meses a dois anos, e multa, o acionista que, a fim de obter vantagem para si ou para outrem, negocia o voto nas deliberações de assembléia geral.

## CP:178
Instrument: Decreto-Lei nº 2.848, de 7 de dezembro de 1940 (Código Penal)
Context: PARTE ESPECIAL › TÍTULO II DOS CRIMES CONTRA O PATRIMÔNIO › CAPÍTULO VI DO ESTELIONATO E OUTRAS FRAUDES

- path `` [inForce] Art. 178 (marginal heading: Emissão irregular de conhecimento de depósito ou "warrant")
  words: Emitir conhecimento de depósito ou warrant, em desacordo com disposição legal:
- path `pena` [inForce] Pena PENALTY (penalty layer; do not encode)
  words: reclusão, de um a quatro anos, e multa.
  penalty read by the kernel: reclusao de 1 ano(s) a 4 ano(s), e multa

## CP:179
Instrument: Decreto-Lei nº 2.848, de 7 de dezembro de 1940 (Código Penal)
Context: PARTE ESPECIAL › TÍTULO II DOS CRIMES CONTRA O PATRIMÔNIO › CAPÍTULO VI DO ESTELIONATO E OUTRAS FRAUDES

- path `` [inForce] Art. 179 (marginal heading: Fraude à execução)
  words: Fraudar execução, alienando, desviando, destruindo ou danificando bens, ou simulando dívidas:
- path `pena` [inForce] Pena PENALTY (penalty layer; do not encode)
  words: detenção, de seis meses a dois anos, ou multa.
  penalty read by the kernel: detencao de 6 mes(es) a 2 ano(s), ou multa
- path `pu` [inForce] Parágrafo único
  words: Somente se procede mediante queixa.

## CP:180
Instrument: Decreto-Lei nº 2.848, de 7 de dezembro de 1940 (Código Penal)
Context: PARTE ESPECIAL › TÍTULO II DOS CRIMES CONTRA O PATRIMÔNIO › CAPÍTULO VII DA RECEPTAÇÃO

- path `` [inForce] Art. 180 (marginal heading: Receptação)
  words: Adquirir, receber, transportar, conduzir ou ocultar, em proveito próprio ou alheio, coisa que sabe ser produto de crime, ou influir para que terceiro, de boa-fé, a adquira, receba ou oculte:
  notes: Redação dada pela Lei nº 9.426, de 1996
- path `pena` [inForce] Pena PENALTY (penalty layer; do not encode)
  words: reclusão, de 2 (dois) a 6 (seis) anos, e multa.
  notes: Redação dada pela Lei nº 15.397, de 2026
  penalty read by the kernel: reclusao de 2 ano(s) a 6 ano(s), e multa
- path `p1` [inForce] § 1º (marginal heading: Receptação qualificada)
  words: Adquirir, receber, transportar, conduzir, ocultar, ter em depósito, desmontar, montar, remontar, vender, expor à venda, ou de qualquer forma utilizar, em proveito próprio ou alheio, no exercício de atividade comercial ou industrial, coisa que deve saber ser produto de crime:
  notes: Redação dada pela Lei nº 9.426, de 1996
- path `p1/pena` [inForce] Pena PENALTY (penalty layer; do not encode)
  words: reclusão, de três a oito anos, e multa.
  notes: Redação dada pela Lei nº 9.426, de 1996
  penalty read by the kernel: reclusao de 3 ano(s) a 8 ano(s), e multa
- path `p2` [inForce] § 2º
  words: Equipara-se à atividade comercial, para efeito do parágrafo anterior, qualquer forma de comércio irregular ou clandestino, inclusive o exercício em residência.
  notes: Redação dada pela Lei nº 9.426, de 1996
  citation `parágrafo anterior` → CP:180 p1 (previousParagraph)
- path `p3` [inForce] § 3º
  words: Adquirir ou receber coisa que, por sua natureza ou pela desproporção entre o valor e o preço, ou pela condição de quem a oferece, deve presumir-se obtida por meio criminoso:
  notes: Redação dada pela Lei nº 9.426, de 1996
- path `p3/pena` [inForce] Pena PENALTY (penalty layer; do not encode)
  words: detenção, de um mês a um ano, ou multa, ou ambas as penas.
  notes: Redação dada pela Lei nº 9.426, de 1996
  penalty read by the kernel: detencao de 1 mes(es) a 1 ano(s), ou multa
- path `p4` [inForce] § 4º
  words: A receptação é punível, ainda que desconhecido ou isento de pena o autor do crime de que proveio a coisa.
  notes: Redação dada pela Lei nº 9.426, de 1996
- path `p5` [revoked] § 5º.
  words: 
  notes: Redação dada pela Lei nº 15.358, de 2026 | Revogado
- path `p6` [inForce] § 6o
  words: Tratando-se de bens do patrimônio da União, de Estado, do Distrito Federal, de Município ou de autarquia, fundação pública, empresa pública, sociedade de economia mista ou empresa concessionária de serviços públicos, aplica-se em dobro a pena prevista no caput deste artigo.
  notes: Redação dada pela Lei nº 13.531, de 2017
  citation `caput` → CP:180 caput (sameArticle)
- path `p7` [inForce] § 7º
  words: Se a receptação for de fios, cabos ou equipamentos utilizados para fornecimento ou transmissão de energia elétrica ou de telefonia, transferência de dados, ou de cargas transportadas em modais logísticos ferroviários ou metroviários, aplica-se em dobro a pena prevista no caput ou no § 1º deste artigo, conforme o caso.
  notes: Incluído pela Lei nº 15.181, de 2025
  citation `caput` → CP:180 caput (sameArticle)
  citation `§ 1º` → CP:180 p1 (sameArticle)
- path `p8` [inForce] § 8º
  words: Se os crimes previstos neste artigo são cometidos por integrante de organização criminosa ultraviolenta, grupo paramilitar ou milícia privada, no contexto da atuação ou para a consecução das condutas previstas no art. 2º da lei que institui o marco legal do combate ao crime organizado no Brasil, aumenta-se a respectiva pena em 2/3 (dois terços).
  notes: Incluído pela Lei nº 15.358, de 2026
  citation `art. 2º` → CP:2 caput (explicit)

## CP:180-A
Instrument: Decreto-Lei nº 2.848, de 7 de dezembro de 1940 (Código Penal)
Context: PARTE ESPECIAL › TÍTULO II DOS CRIMES CONTRA O PATRIMÔNIO › CAPÍTULO VII DA RECEPTAÇÃO

- path `` [inForce] Art. 180-A. (marginal heading: Receptação de animal)
  words: Adquirir, receber, transportar, conduzir, ocultar, ter em depósito ou vender, com a finalidade de produção ou de comercialização, semovente domesticável de produção, ainda que abatido ou dividido em partes, ou animal doméstico, que sabe ou deve saber ser produto de crime:
  notes: Redação dada pela Lei nº 15.397, de 2026
- path `pena` [inForce] Pena PENALTY (penalty layer; do not encode)
  words: reclusão, de 3 (três) a 8 (oito) anos, e multa.
  notes: Redação dada pela Lei nº 15.397, de 2026
  penalty read by the kernel: reclusao de 3 ano(s) a 8 ano(s), e multa

## CP:181
Instrument: Decreto-Lei nº 2.848, de 7 de dezembro de 1940 (Código Penal)
Context: PARTE ESPECIAL › TÍTULO II DOS CRIMES CONTRA O PATRIMÔNIO › CAPÍTULO VIII DISPOSIÇÕES GERAIS

- path `` [inForce] Art. 181
  words: É isento de pena quem comete qualquer dos crimes previstos neste título, em prejuízo:
  notes: Vide Lei nº 10.741, de 2003
- path `I` [inForce] I -
  words: do cônjuge, na constância da sociedade conjugal;
- path `II` [inForce] II -
  words: de ascendente ou descendente, seja o parentesco legítimo ou ilegítimo, seja civil ou natural.

## CP:182
Instrument: Decreto-Lei nº 2.848, de 7 de dezembro de 1940 (Código Penal)
Context: PARTE ESPECIAL › TÍTULO II DOS CRIMES CONTRA O PATRIMÔNIO › CAPÍTULO VIII DISPOSIÇÕES GERAIS

- path `` [inForce] Art. 182
  words: Somente se procede mediante representação, se o crime previsto neste título é cometido em prejuízo:
  notes: Vide Lei nº 10.741, de 2003
- path `I` [inForce] I -
  words: do cônjuge desquitado ou judicialmente separado;
- path `II` [inForce] II -
  words: de irmão, legítimo ou ilegítimo;
- path `III` [inForce] III -
  words: de tio ou sobrinho, com quem o agente coabita.

## CP:183
Instrument: Decreto-Lei nº 2.848, de 7 de dezembro de 1940 (Código Penal)
Context: PARTE ESPECIAL › TÍTULO II DOS CRIMES CONTRA O PATRIMÔNIO › CAPÍTULO VIII DISPOSIÇÕES GERAIS

- path `` [inForce] Art. 183
  words: Não se aplica o disposto nos dois artigos anteriores:
  citation `artigos anteriores` → CP:182 caput (previousArticles)
- path `I` [inForce] I -
  words: se o crime é de roubo ou de extorsão, ou, em geral, quando haja emprego de grave ameaça ou violência à pessoa;
- path `II` [inForce] II -
  words: ao estranho que participa do crime.
- path `III` [inForce] III –
  words: se o crime é praticado contra pessoa com idade igual ou superior a 60 (sessenta) anos.
  notes: Incluído pela Lei nº 10.741, de 2003

## CP:183-A
Instrument: Decreto-Lei nº 2.848, de 7 de dezembro de 1940 (Código Penal)
Context: PARTE ESPECIAL › TÍTULO II DOS CRIMES CONTRA O PATRIMÔNIO › CAPÍTULO VIII DISPOSIÇÕES GERAIS

- path `` [inForce] Art. 183-A.
  words: Nos crimes de que trata este Título, quando cometidos contra as instituições financeiras e os prestadores de serviço de segurança privada, de que trata o Estatuto da Segurança Privada e da Segurança das Instituições Financeiras, as penas serão aumentadas de 1/3 (um terço) até o dobro.
  notes: Incluído pela Lei nº 14.967, de 2024
