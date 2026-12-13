# Vacuous conditions

## Bounds checked mechanically

Two bounds on one quantity joined by "ou" (holds for every value when they overlap) or "e" (holds for none when they do not):

- **CP:213** `p1`: "menor de 18 (dezoito) ou maior de 14 (catorze) anos": always true: every value is below 18 or above 14
  - words: Se da conduta resulta lesão corporal de natureza grave ou se a vítima é menor de 18 (dezoito) ou maior de 14 (catorze) anos:

## Conditions and exceptions to check (417 rules)

Each rule's conditions or exceptions set a bound, an age, a period or a status. A condition is vacuous when it can never be met (or can never fail, when it is meant to restrict), so the rule or its exception never applies.

**CP:7** `p2` (other)
  - words: Nos casos do inciso II, a aplicação da lei brasileira depende do concurso das seguintes condições:
  - rule: Nos casos do inciso II, a aplicação da lei brasileira depende do concurso das condições das alíneas a a e.
  - conditions: agente entra no território nacional | fato punível também no país em que foi praticado | crime incluído entre os de extradição autorizada pela lei brasileira | agente não absolvido no estrangeiro ou não tendo aí cumprido a pena | agente não perdoado no estrangeiro e punibilidade não extinta, segundo a lei mais favorável
**CP:7** `p2/e` (other)
  - words: não ter sido o agente perdoado no estrangeiro ou, por outro motivo, não estar extinta a punibilidade, segundo a lei mais favorável.
  - rule: Nos casos do inciso II, a lei brasileira só se aplica se o agente não tiver sido perdoado no estrangeiro ou, por outro motivo, não estiver extinta a punibilidade, segundo a lei mais favorável.
  - conditions: não perdoado no estrangeiro | punibilidade não extinta, segundo a lei mais favorável
**CP:7** `p3` (other)
  - words: A lei brasileira aplica-se também ao crime cometido por estrangeiro contra brasileiro fora do Brasil, se, reunidas as condições previstas no parágrafo anterior:
  - rule: A lei brasileira aplica-se também ao crime cometido por estrangeiro contra brasileiro fora do Brasil, se reunidas as condições do parágrafo anterior e as hipóteses das alíneas a e b.
  - conditions: crime de estrangeiro contra brasileiro fora do Brasil | reunidas as condições do § 2º | extradição não pedida ou negada (alínea a) | requisição do Ministro da Justiça (alínea b)
**CP:13** `p2/b` (duty)
  - words: de outra forma, assumiu a responsabilidade de impedir o resultado;
  - rule: Tem o dever de agir para evitar o resultado quem, de outra forma, assumiu a responsabilidade de impedir o resultado.
  - conditions: assunção da responsabilidade de impedir o resultado
**CP:22** `caput` (exemption) [Coação irresistível e obediência hierárquica]
  - words: Se o fato é cometido sob coação irresistível ou em estrita obediência a ordem, não manifestamente ilegal, de superior hierárquico, só é punível o autor da coação ou da ordem.
  - rule: Se o fato é cometido sob coação irresistível ou em estrita obediência a ordem não manifestamente ilegal de superior hierárquico, só é punível o autor da coação ou da ordem.
  - conditions: coação irresistível | estrita obediência a ordem não manifestamente ilegal de superior hierárquico
**CP:23** `I` (exemption)
  - words: em estado de necessidade;
  - rule: Não há crime quando o agente pratica o fato em estado de necessidade (art. 24).
  - conditions: estado de necessidade
**CP:24** `caput` (definition) [Estado de necessidade]
  - words: Considera-se em estado de necessidade quem pratica o fato para salvar de perigo atual, que não provocou por sua vontade, nem podia de outro modo evitar, direito próprio ou alheio, cujo sacrifício, nas circunstâncias, não era razoável exigir-se.
  - rule: Considera-se em estado de necessidade quem pratica o fato para salvar de perigo atual, que não provocou por sua vontade nem podia de outro modo evitar, direito próprio ou alheio cujo sacrifício, nas circunstâncias, não era razoável exigir-se.
  - conditions: perigo atual não provocado por sua vontade | impossibilidade de evitar de outro modo | sacrifício do direito não razoável de exigir-se
**CP:26** `caput` (extinction) [Inimputáveis]
  - words: É isento de pena o agente que, por doença mental ou desenvolvimento mental incompleto ou retardado, era, ao tempo da ação ou da omissão, inteiramente incapaz de entender o caráter ilícito do fato ou de determinar-se de acordo com esse entendimento.
  - rule: É isento de pena o agente que, por doença mental ou desenvolvimento mental incompleto ou retardado, era, ao tempo da ação ou omissão, inteiramente incapaz de entender o caráter ilícito do fato ou de determinar-se de acordo com esse entendimento.
  - conditions: doença mental ou desenvolvimento mental incompleto ou retardado | incapacidade total de entender ou de determinar-se ao tempo do fato
**CP:26** `pu` (penaltyChange) [Redução de pena]
  - words: A pena pode ser reduzida de um a dois terços, se o agente, em virtude de perturbação de saúde mental ou por desenvolvimento mental incompleto ou retardado não era inteiramente capaz de entender o caráter ilícito do fato ou de determinar-se de acordo com esse entendimento.
  - rule: A pena pode ser reduzida de um a dois terços se o agente, por perturbação de saúde mental ou desenvolvimento mental incompleto ou retardado, não era inteiramente capaz de entender o caráter ilícito do fato ou de determinar-se de acordo com esse entendimento.
  - conditions: perturbação de saúde mental ou desenvolvimento incompleto ou retardado | capacidade não inteiramente plena ao tempo do fato
  - period/amount:  de um a dois terços
**CP:27** `caput` (exemption) [Menores de dezoito anos]
  - words: Os menores de 18 (dezoito) anos são penalmente inimputáveis, ficando sujeitos às normas estabelecidas na legislação especial.
  - rule: Os menores de 18 anos são penalmente inimputáveis e ficam sujeitos às normas da legislação especial.
  - conditions: menor de 18 anos
**CP:28** `p1` (extinction)
  - words: É isento de pena o agente que, por embriaguez completa, proveniente de caso fortuito ou força maior, era, ao tempo da ação ou da omissão, inteiramente incapaz de entender o caráter ilícito do fato ou de determinar-se de acordo com esse entendimento.
  - rule: É isento de pena o agente que, por embriaguez completa proveniente de caso fortuito ou força maior, era, ao tempo da ação ou omissão, inteiramente incapaz de entender o caráter ilícito do fato ou de determinar-se de acordo com esse entendimento.
  - conditions: embriaguez completa proveniente de caso fortuito ou força maior | incapacidade total ao tempo do fato
**CP:28** `p2` (penaltyChange)
  - words: A pena pode ser reduzida de um a dois terços, se o agente, por embriaguez, proveniente de caso fortuito ou força maior, não possuía, ao tempo da ação ou da omissão, a plena capacidade de entender o caráter ilícito do fato ou de determinar-se de acordo com esse entendimento.
  - rule: A pena pode ser reduzida de um a dois terços se o agente, por embriaguez proveniente de caso fortuito ou força maior, não tinha plena capacidade de entender o caráter ilícito do fato ou de determinar-se de acordo com esse entendimento.
  - conditions: embriaguez proveniente de caso fortuito ou força maior | capacidade não plena ao tempo do fato
  - period/amount:  de um a dois terços
**CP:29** `p1` (penaltyChange)
  - words: Se a participação for de menor importância, a pena pode ser diminuída de um sexto a um terço.
  - rule: Se a participação for de menor importância, a pena pode ser diminuída de um sexto a um terço.
  - conditions: participação de menor importância
  - period/amount:  de um sexto a um terço
**CP:33** `caput` (penaltyChange) [Reclusão e detenção]
  - words: A pena de reclusão deve ser cumprida em regime fechado, semi-aberto ou aberto. A de detenção, em regime semi-aberto, ou aberto, salvo necessidade de transferência a regime fechado.
  - rule: A pena de detenção deve ser cumprida em regime semi-aberto ou aberto, salvo necessidade de transferência a regime fechado.
  - conditions: pena de detenção
  - exceptions: necessidade de transferência a regime fechado
**CP:33** `p2/a` (penaltyChange)
  - words: o condenado a pena superior a 8 (oito) anos deverá começar a cumpri-la em regime fechado;
  - rule: Na execução progressiva, o condenado a pena superior a 8 anos deve começar a cumpri-la em regime fechado.
  - conditions: pena superior a 8 anos
  - period/amount:  superior a 8 anos
**CP:33** `p2/b` (penaltyChange)
  - words: o condenado não reincidente, cuja pena seja superior a 4 (quatro) anos e não exceda a 8 (oito), poderá, desde o princípio, cumpri-la em regime semi-aberto;
  - rule: Na execução progressiva, o condenado não reincidente cuja pena seja superior a 4 anos e não exceda a 8 anos pode, desde o princípio, cumpri-la em regime semi-aberto.
  - conditions: não reincidente | pena superior a 4 anos e não excedente a 8 anos
  - period/amount:  superior a 4 e não excedente a 8 anos
**CP:33** `p2/c` (penaltyChange)
  - words: o condenado não reincidente, cuja pena seja igual ou inferior a 4 (quatro) anos, poderá, desde o início, cumpri-la em regime aberto.
  - rule: Na execução progressiva, o condenado não reincidente cuja pena seja igual ou inferior a 4 anos pode, desde o início, cumpri-la em regime aberto.
  - conditions: não reincidente | pena igual ou inferior a 4 anos
  - period/amount:  igual ou inferior a 4 anos
**CP:44** `I` (penaltyChange)
  - words: aplicada pena privativa de liberdade não superior a quatro anos e o crime não for cometido com violência ou grave ameaça à pessoa ou, qualquer que seja a pena aplicada, se o crime for culposo;
  - rule: Requisito (cumulativo com os incisos II e III) para que as penas restritivas de direitos substituam a privativa de liberdade: pena privativa de liberdade aplicada não superior a quatro anos e crime não cometido com violência ou grave ameaça à pessoa, ou, qualquer que seja a pena aplicada, crime culposo.
  - conditions: pena privativa não superior a quatro anos e crime sem violência ou grave ameaça à pessoa | crime culposo, qualquer que seja a pena
  - period/amount:  não superior a quatro anos
**CP:44** `III` (penaltyChange)
  - words: a culpabilidade, os antecedentes, a conduta social e a personalidade do condenado, bem como os motivos e as circunstâncias indicarem que essa substituição seja suficiente.
  - rule: Requisito (cumulativo com os incisos I e II) para que as penas restritivas de direitos substituam a privativa de liberdade: a culpabilidade, os antecedentes, a conduta social e a personalidade do condenado, bem como os motivos e as circunstâncias, indicarem que essa substituição é suficiente.
  - conditions: culpabilidade, antecedentes, conduta social e personalidade do condenado, motivos e circunstâncias indicam a suficiência da substituição
**CP:44** `p2` (penaltyChange)
  - words: Na condenação igual ou inferior a um ano, a substituição pode ser feita por multa ou por uma pena restritiva de direitos; se superior a um ano, a pena privativa de liberdade pode ser substituída por uma pena restritiva de direitos e multa ou por duas restritivas de direitos.
  - rule: Na condenação igual ou inferior a um ano, a substituição pode ser feita por multa ou por uma pena restritiva de direitos; se superior a um ano, a pena privativa pode ser substituída por uma restritiva de direitos e multa ou por duas restritivas de direitos.
  - conditions: condenação igual ou inferior a um ano | condenação superior a um ano
  - period/amount:  igual ou inferior a um ano / superior a um ano
**CP:44** `p5` (power)
  - words: Sobrevindo condenação a pena privativa de liberdade, por outro crime, o juiz da execução penal decidirá sobre a conversão, podendo deixar de aplicá-la se for possível ao condenado cumprir a pena substitutiva anterior.
  - rule: Sobrevindo condenação a pena privativa de liberdade por outro crime, o juiz da execução penal decide sobre a conversão, podendo deixar de aplicá-la se for possível ao condenado cumprir a pena substitutiva anterior.
  - conditions: condenação posterior a pena privativa por outro crime | possibilidade de o condenado cumprir a pena substitutiva anterior
**CP:45** `p1` (penaltyChange)
  - words: A prestação pecuniária consiste no pagamento em dinheiro à vítima, a seus dependentes ou a entidade pública ou privada com destinação social, de importância fixada pelo juiz, não inferior a 1 (um) salário mínimo nem superior a 360 (trezentos e sessenta) salários mínimos. O valor pago será deduzido do montante de eventual condenação em ação de reparação civil, se coincidentes os beneficiários.
  - rule: A prestação pecuniária consiste no pagamento em dinheiro à vítima, a seus dependentes ou a entidade pública ou privada com destinação social, de importância fixada pelo juiz, não inferior a um salário mínimo nem superior a 360 salários mínimos.
  - conditions: pagamento à vítima, a dependentes ou a entidade com destinação social
  - period/amount:  de 1 a 360 salários mínimos
**CP:46** `caput` (penaltyChange) [Prestação de serviços à comunidade ou a entidades públicas]
  - words: A prestação de serviços à comunidade ou a entidades públicas é aplicável às condenações superiores a seis meses de privação da liberdade.
  - rule: A prestação de serviços à comunidade ou a entidades públicas é aplicável às condenações superiores a seis meses de privação da liberdade.
  - conditions: condenação superior a seis meses de privação da liberdade
  - period/amount:  superior a seis meses
**CP:46** `p4` (permission)
  - words: Se a pena substituída for superior a um ano, é facultado ao condenado cumprir a pena substitutiva em menor tempo (art. 55), nunca inferior à metade da pena privativa de liberdade fixada.
  - rule: Se a pena substituída for superior a um ano, é facultado ao condenado cumprir a pena substitutiva em menor tempo (art. 55), nunca inferior à metade da pena privativa de liberdade fixada.
  - conditions: pena substituída superior a um ano
  - period/amount:  nunca inferior à metade da pena privativa de liberdade fixada
**CP:49** `p1` (penaltyChange)
  - words: O valor do dia-multa será fixado pelo juiz não podendo ser inferior a um trigésimo do maior salário mínimo mensal vigente ao tempo do fato, nem superior a 5 (cinco) vezes esse salário.
  - rule: O valor do dia-multa é fixado pelo juiz, não podendo ser inferior a um trigésimo do maior salário mínimo mensal vigente ao tempo do fato nem superior a cinco vezes esse salário.
  - conditions: maior salário mínimo mensal vigente ao tempo do fato
  - period/amount:  de um trigésimo a cinco vezes o maior salário mínimo mensal
**CP:54** `caput` (penaltyChange) [Penas restritivas de direitos]
  - words: As penas restritivas de direitos são aplicáveis, independentemente de cominação na parte especial, em substituição à pena privativa de liberdade, fixada em quantidade inferior a 1 (um) ano, ou nos crimes culposos.
  - rule: As penas restritivas de direitos são aplicáveis, independentemente de cominação na parte especial, em substituição à pena privativa de liberdade fixada em quantidade inferior a um ano, ou nos crimes culposos.
  - conditions: pena privativa fixada em quantidade inferior a um ano | crime culposo
**CP:55** `caput` (penaltyChange)
  - words: As penas restritivas de direitos referidas nos incisos III, IV, V e VI do art. 43 terão a mesma duração da pena privativa de liberdade substituída, ressalvado o disposto no § 4o do art. 46.
  - rule: As penas restritivas de direitos dos incisos III a VI do art. 43 têm a mesma duração da pena privativa de liberdade substituída, ressalvado o disposto no § 4º do art. 46.
  - conditions: penas restritivas dos incisos III a VI do art. 43
  - exceptions: ressalvado o disposto no § 4º do art. 46
**CP:56** `caput` (penaltyChange)
  - words: As penas de interdição, previstas nos incisos I e II do art. 47 deste Código, aplicam-se para todo o crime cometido no exercício de profissão, atividade, ofício, cargo ou função, sempre que houver violação dos deveres que lhes são inerentes.
  - rule: As penas de interdição dos incisos I e II do art. 47 aplicam-se a todo crime cometido no exercício de profissão, atividade, ofício, cargo ou função, sempre que houver violação dos deveres que lhes são inerentes.
  - conditions: crime cometido no exercício de profissão, atividade, ofício, cargo ou função | violação dos deveres inerentes
**CP:58** `pu` (penaltyChange)
  - words: A multa prevista no parágrafo único do art. 44 e no § 2º do art. 60 deste Código aplica-se independentemente de cominação na parte especial.
  - rule: A multa prevista no parágrafo único do art. 44 e a do § 2º do art. 60 aplicam-se independentemente de cominação na parte especial. (O art. 44 não tem mais parágrafo único desde a Lei nº 9.714/1998, que o reescreveu em §§; a multa substitutiva está hoje no seu § 2º.)
  - conditions: multa prevista no parágrafo único do art. 44 (unidade que não existe na redação atual) | multa substitutiva do § 2º do art. 60
**CP:59** `caput` (power) [Fixação da pena]
  - words: O juiz, atendendo à culpabilidade, aos antecedentes, à conduta social, à personalidade do agente, aos motivos, às circunstâncias e conseqüências do crime, bem como ao comportamento da vítima, estabelecerá, conforme seja necessário e suficiente para reprovação e prevenção do crime:
  - rule: O juiz, atendendo à culpabilidade, aos antecedentes, à conduta social, à personalidade do agente, aos motivos, às circunstâncias, às consequências do crime e ao comportamento da vítima, estabelece a pena necessária e suficiente para reprovação e prevenção do crime.
  - conditions: culpabilidade, antecedentes, conduta social, personalidade do agente, motivos, circunstâncias, consequências do crime e comportamento da vítima
**CP:60** `p2` (penaltyChange) [Multa substitutiva]
  - words: A pena privativa de liberdade aplicada, não superior a 6 (seis) meses, pode ser substituída pela de multa, observados os critérios dos incisos II e III do art. 44 deste Código.
  - rule: A pena privativa de liberdade aplicada, não superior a seis meses, pode ser substituída pela de multa, observados os critérios dos incisos II e III do art. 44.
  - conditions: pena privativa não superior a seis meses
  - period/amount:  não superior a seis meses
**CP:61** `II/b` (penaltyChange)
  - words: para facilitar ou assegurar a execução, a ocultação, a impunidade ou vantagem de outro crime;
  - rule: São circunstâncias que sempre agravam a pena, quando não constituem ou qualificam o crime: ter o agente cometido o crime para facilitar ou assegurar a execução, a ocultação, a impunidade ou vantagem de outro crime.
  - conditions: crime cometido para facilitar ou assegurar a execução, ocultação, impunidade ou vantagem de outro crime
**CP:61** `II/f` (penaltyChange)
  - words: com abuso de autoridade ou prevalecendo-se de relações domésticas, de coabitação ou de hospitalidade, ou com violência contra a mulher na forma da lei específica;
  - rule: São circunstâncias que sempre agravam a pena, quando não constituem ou qualificam o crime: ter o agente cometido o crime com abuso de autoridade ou prevalecendo-se de relações domésticas, de coabitação ou de hospitalidade, ou com violência contra a mulher na forma da lei específica.
  - conditions: abuso de autoridade | prevalecimento de relações domésticas, de coabitação ou de hospitalidade | violência contra a mulher na forma da lei específica
**CP:61** `II/h` (penaltyChange)
  - words: contra criança, maior de 60 (sessenta) anos, enfermo ou mulher grávida;
  - rule: São circunstâncias que sempre agravam a pena, quando não constituem ou qualificam o crime: ter o agente cometido o crime contra criança, maior de 60 (sessenta) anos, enfermo ou mulher grávida.
  - conditions: vítima criança, maior de 60 anos, enferma ou mulher grávida
**CP:61** `II/i` (penaltyChange)
  - words: quando o ofendido estava sob a imediata proteção da autoridade;
  - rule: São circunstâncias que sempre agravam a pena, quando não constituem ou qualificam o crime: ter o agente cometido o crime quando o ofendido estava sob a imediata proteção da autoridade.
  - conditions: ofendido sob a imediata proteção da autoridade
**CP:61** `II/j` (penaltyChange)
  - words: em ocasião de incêndio, naufrágio, inundação ou qualquer calamidade pública, ou de desgraça particular do ofendido;
  - rule: São circunstâncias que sempre agravam a pena, quando não constituem ou qualificam o crime: ter o agente cometido o crime em ocasião de incêndio, naufrágio, inundação ou qualquer calamidade pública, ou de desgraça particular do ofendido.
  - conditions: ocasião de incêndio, naufrágio, inundação, calamidade pública ou desgraça particular do ofendido
**CP:62** `I` (penaltyChange)
  - words: promove, ou organiza a cooperação no crime ou dirige a atividade dos demais agentes;
  - rule: A pena é agravada em relação ao agente que promove ou organiza a cooperação no crime ou dirige a atividade dos demais agentes.
  - conditions: promoção ou organização da cooperação no crime | direção da atividade dos demais agentes
**CP:62** `III` (penaltyChange)
  - words: instiga ou determina a cometer o crime alguém sujeito à sua autoridade ou não-punível em virtude de condição ou qualidade pessoal;
  - rule: A pena é agravada em relação ao agente que instiga ou determina a cometer o crime alguém sujeito à sua autoridade ou não punível em virtude de condição ou qualidade pessoal.
  - conditions: instigação ou determinação a alguém sujeito à sua autoridade | instigado não punível por condição ou qualidade pessoal
**CP:64** `I` (definition)
  - words: não prevalece a condenação anterior, se entre a data do cumprimento ou extinção da pena e a infração posterior tiver decorrido período de tempo superior a 5 (cinco) anos, computado o período de prova da suspensão ou do livramento condicional, se não ocorrer revogação;
  - rule: Para efeito de reincidência, não prevalece a condenação anterior se, entre o cumprimento ou a extinção da pena e a infração posterior, tiver decorrido período superior a cinco anos, computado o período de prova da suspensão ou do livramento condicional, se não ocorrer revogação.
  - conditions: período superior a cinco anos entre o cumprimento ou extinção da pena e a infração posterior
  - period/amount: período superior a 5 anos entre a data do cumprimento ou extinção da pena e a infração posterior
  - scope: para efeito de reincidência
**CP:65** `I` (penaltyChange)
  - words: ser o agente menor de 21 (vinte e um) anos, na data do fato, ou maior de 70 (setenta) anos, na data da sentença, salvo se o crime envolver violência sexual contra a mulher;
  - rule: São circunstâncias que sempre atenuam a pena ser o agente menor de 21 anos na data do fato, ou maior de 70 anos na data da sentença, salvo se o crime envolver violência sexual contra a mulher.
  - conditions: menor de 21 anos na data do fato | maior de 70 anos na data da sentença
  - exceptions: crime que envolva violência sexual contra a mulher
**CP:65** `III/c` (penaltyChange)
  - words: cometido o crime sob coação a que podia resistir, ou em cumprimento de ordem de autoridade superior, ou sob a influência de violenta emoção, provocada por ato injusto da vítima;
  - rule: São circunstâncias que sempre atenuam a pena: ter o agente cometido o crime sob coação a que podia resistir, ou em cumprimento de ordem de autoridade superior, ou sob a influência de violenta emoção, provocada por ato injusto da vítima.
  - conditions: coação a que podia resistir | cumprimento de ordem de autoridade superior | violenta emoção provocada por ato injusto da vítima
**CP:65** `III/d` (penaltyChange)
  - words: confessado espontaneamente, perante a autoridade, a autoria do crime;
  - rule: São circunstâncias que sempre atenuam a pena: ter o agente confessado espontaneamente, perante a autoridade, a autoria do crime.
  - conditions: confissão espontânea da autoria perante a autoridade
**CP:66** `caput` (penaltyChange)
  - words: A pena poderá ser ainda atenuada em razão de circunstância relevante, anterior ou posterior ao crime, embora não prevista expressamente em lei.
  - rule: A pena pode ser ainda atenuada em razão de circunstância relevante, anterior ou posterior ao crime, embora não prevista expressamente em lei.
  - conditions: circunstância relevante, anterior ou posterior ao crime | circunstância não prevista expressamente em lei
**CP:74** `caput` (effect) [Resultado diverso do pretendido]
  - words: Fora dos casos do artigo anterior, quando, por acidente ou erro na execução do crime, sobrevém resultado diverso do pretendido, o agente responde por culpa, se o fato é previsto como crime culposo; se ocorre também o resultado pretendido, aplica-se a regra do art. 70 deste Código.
  - rule: Fora dos casos do artigo anterior, quando sobrevém, por acidente ou erro na execução do crime, resultado diverso do pretendido, o agente responde por culpa, se o fato é previsto como crime culposo.
  - conditions: resultado diverso do pretendido por acidente ou erro na execução | fato previsto como crime culposo
  - exceptions: fora dos casos do art. 73 (erro na execução que atinge pessoa diversa)
**CP:75** `p1` (duty)
  - words: Quando o agente for condenado a penas privativas de liberdade cuja soma seja superior a 40 (quarenta) anos, devem elas ser unificadas para atender ao limite máximo deste artigo.
  - rule: Quando o agente for condenado a penas privativas de liberdade cuja soma seja superior a quarenta anos, elas devem ser unificadas para atender ao limite máximo do caput.
  - conditions: soma das penas privativas de liberdade superior a quarenta anos
  - period/amount:  quarenta anos
**CP:75** `p2` (procedure)
  - words: Sobrevindo condenação por fato posterior ao início do cumprimento da pena, far-se-á nova unificação, desprezando-se, para esse fim, o período de pena já cumprido.
  - rule: Sobrevindo condenação por fato posterior ao início do cumprimento da pena, far-se-á nova unificação, desprezando-se o período de pena já cumprido.
  - conditions: condenação por fato posterior ao início do cumprimento da pena
**CP:77** `caput` (penaltyChange) [Requisitos da suspensão da pena]
  - words: A execução da pena privativa de liberdade, não superior a 2 (dois) anos, poderá ser suspensa, por 2 (dois) a 4 (quatro) anos, desde que:
  - rule: A execução da pena privativa de liberdade não superior a dois anos pode ser suspensa, por dois a quatro anos, desde que o condenado preencha os requisitos dos incisos seguintes.
  - conditions: pena privativa de liberdade não superior a 2 (dois) anos
  - period/amount: por 2 (dois) a 4 (quatro) anos
**CP:77** `II` (penaltyChange)
  - words: a culpabilidade, os antecedentes, a conduta social e personalidade do agente, bem como os motivos e as circunstâncias autorizem a concessão do benefício;
  - rule: Para a suspensão do caput, a culpabilidade, os antecedentes, a conduta social e a personalidade do agente, bem como os motivos e as circunstâncias, devem autorizar a concessão do benefício.
  - conditions: culpabilidade, antecedentes, conduta social e personalidade do agente, motivos e circunstâncias autorizam a concessão
**CP:77** `III` (penaltyChange)
  - words: Não seja indicada ou cabível a substituição prevista no art. 44 deste Código.
  - rule: Para a suspensão do caput, não pode ser indicada nem cabível a substituição da pena prevista no art. 44 deste Código.
  - conditions: não seja indicada ou cabível a substituição do art. 44
**CP:77** `p1` (penaltyChange)
  - words: A condenação anterior a pena de multa não impede a concessão do benefício.
  - rule: A condenação anterior a pena de multa não impede a concessão da suspensão.
  - conditions: condenação anterior a pena de multa
**CP:77** `p2` (penaltyChange)
  - words: A execução da pena privativa de liberdade, não superior a quatro anos, poderá ser suspensa, por quatro a seis anos, desde que o condenado seja maior de setenta anos de idade, ou razões de saúde justifiquem a suspensão.
  - rule: A pena privativa de liberdade não superior a quatro anos pode ser suspensa por quatro a seis anos, desde que o condenado tenha mais de setenta anos de idade ou razões de saúde justifiquem a suspensão.
  - conditions: pena privativa de liberdade não superior a quatro anos | condenado maior de setenta anos de idade, ou razões de saúde que justifiquem a suspensão
  - period/amount: por quatro a seis anos
**CP:78** `p2` (penaltyChange)
  - words: Se o condenado houver reparado o dano, salvo impossibilidade de fazê-lo, e se as circunstâncias do art. 59 deste Código lhe forem inteiramente favoráveis, o juiz poderá substituir a exigência do parágrafo anterior pelas seguintes condições, aplicadas cumulativamente:
  - rule: Se o condenado reparou o dano e as circunstâncias do art. 59 lhe são inteiramente favoráveis, o juiz pode substituir a exigência do § 1º pelas condições das alíneas a) a c), aplicadas cumulativamente.
  - conditions: condenado reparou o dano | circunstâncias do art. 59 inteiramente favoráveis
  - exceptions: impossibilidade de reparar o dano
**CP:78** `p2/a` (prohibition)
  - words: proibição de freqüentar determinados lugares;
  - rule: Quando o juiz substitui a exigência do § 1º pelas condições do § 2º, o condenado não pode frequentar determinados lugares.
  - conditions: condenado reparou o dano | circunstâncias do art. 59 inteiramente favoráveis
  - exceptions: impossibilidade de reparar o dano
**CP:78** `p2/b` (prohibition)
  - words: proibição de ausentar-se da comarca onde reside, sem autorização do juiz;
  - rule: Quando o juiz substitui a exigência do § 1º pelas condições do § 2º, o condenado não pode ausentar-se da comarca onde reside sem autorização do juiz.
  - conditions: condenado reparou o dano | circunstâncias do art. 59 inteiramente favoráveis
  - exceptions: impossibilidade de reparar o dano
**CP:78** `p2/c` (duty)
  - words: comparecimento pessoal e obrigatório a juízo, mensalmente, para informar e justificar suas atividades.
  - rule: Quando o juiz substitui a exigência do § 1º pelas condições do § 2º, o condenado deve comparecer pessoalmente e obrigatoriamente a juízo, para informar e justificar suas atividades.
  - conditions: condenado reparou o dano | circunstâncias do art. 59 inteiramente favoráveis
  - exceptions: impossibilidade de reparar o dano
  - period/amount: mensalmente
**CP:81** `I` (penaltyChange)
  - words: é condenado, em sentença irrecorrível, por crime doloso;
  - rule: A suspensão será revogada se, no curso do prazo, o beneficiário é condenado, em sentença irrecorrível, por crime doloso.
  - conditions: condenação em sentença irrecorrível por crime doloso no curso do prazo
**CP:81** `III` (penaltyChange)
  - words: descumpre a condição do § 1º do art. 78 deste Código.
  - rule: A suspensão será revogada se, no curso do prazo, o beneficiário descumpre a condição do § 1º do art. 78.
  - conditions: descumprimento da condição do § 1º do art. 78
**CP:82** `caput` (extinction) [Cumprimento das condições]
  - words: Expirado o prazo sem que tenha havido revogação, considera-se extinta a pena privativa de liberdade.
  - rule: Expirado o prazo da suspensão sem revogação, considera-se extinta a pena privativa de liberdade.
  - conditions: prazo expirado sem revogação
  - period/amount: ao expirar o prazo da suspensão
**CP:83** `caput` (penaltyChange) [Requisitos do livramento condicional]
  - words: O juiz poderá conceder livramento condicional ao condenado a pena privativa de liberdade igual ou superior a 2 (dois) anos, desde que:
  - rule: O juiz pode conceder livramento condicional ao condenado a pena privativa de liberdade igual ou superior a dois anos, desde que preenchidos os requisitos dos incisos seguintes.
  - conditions: pena privativa de liberdade igual ou superior a 2 (dois) anos
**CP:83** `IV` (penaltyChange)
  - words: tenha reparado, salvo efetiva impossibilidade de fazê-lo, o dano causado pela infração;
  - rule: Para o livramento condicional do caput, o condenado deve ter reparado o dano causado pela infração.
  - conditions: reparação do dano causado pela infração
  - exceptions: efetiva impossibilidade de reparar o dano
**CP:86** `II` (penaltyChange)
  - words: por crime anterior, observado o disposto no art. 84 deste Código.
  - rule: Revoga-se o livramento se o liberado é condenado, em sentença irrecorrível, a pena privativa de liberdade por crime anterior, observado o disposto no art. 84.
  - conditions: condenação em sentença irrecorrível a pena privativa de liberdade | crime anterior ao benefício
**CP:88** `caput` (prohibition) [Efeitos da revogação]
  - words: Revogado o livramento, não poderá ser novamente concedido, e, salvo quando a revogação resulta de condenação por outro crime anterior àquele benefício, não se desconta na pena o tempo em que esteve solto o condenado.
  - rule: Revogado o livramento, este não pode ser novamente concedido.
  - conditions: livramento revogado
**CP:88** `caput` (penaltyChange) [Efeitos da revogação]
  - words: Revogado o livramento, não poderá ser novamente concedido, e, salvo quando a revogação resulta de condenação por outro crime anterior àquele benefício, não se desconta na pena o tempo em que esteve solto o condenado.
  - rule: Revogado o livramento, o tempo em que o condenado esteve solto não se desconta na pena.
  - conditions: livramento revogado
  - exceptions: revogação resulta de condenação por outro crime anterior àquele benefício
**CP:90** `caput` (extinction)
  - words: Se até o seu término o livramento não é revogado, considera-se extinta a pena privativa de liberdade.
  - rule: Se o livramento não é revogado até o seu término, considera-se extinta a pena privativa de liberdade.
  - conditions: livramento não revogado até o seu término
  - period/amount: até o término do livramento
**CP:91** `p2` (procedure)
  - words: Na hipótese do § 1o, as medidas assecuratórias previstas na legislação processual poderão abranger bens ou valores equivalentes do investigado ou acusado para posterior decretação de perda.
  - rule: Na hipótese do § 1º, as medidas assecuratórias previstas na legislação processual podem abranger bens ou valores equivalentes do investigado ou acusado, para posterior decretação de perda.
  - conditions: hipótese do § 1º
**CP:91-A** `caput` (effect)
  - words: Na hipótese de condenação por infrações às quais a lei comine pena máxima superior a 6 (seis) anos de reclusão, poderá ser decretada a perda, como produto ou proveito do crime, dos bens correspondentes à diferença entre o valor do patrimônio do condenado e aquele que seja compatível com o seu rendimento lícito.
  - rule: Na condenação por infrações cuja pena máxima seja superior a seis anos de reclusão, pode ser decretada a perda, como produto ou proveito do crime, dos bens correspondentes à diferença entre o valor do patrimônio do condenado e o compatível com o seu rendimento lícito.
  - conditions: condenação por infrações com pena máxima superior a 6 (seis) anos de reclusão
**CP:91-A** `p1/II` (definition)
  - words: transferidos a terceiros a título gratuito ou mediante contraprestação irrisória, a partir do início da atividade criminal.
  - rule: Para efeito da perda do caput, o patrimônio do condenado compreende os bens transferidos a terceiros a título gratuito ou mediante contraprestação irrisória, a partir do início da atividade criminal.
  - conditions: transferência a terceiros a título gratuito ou mediante contraprestação irrisória | a partir do início da atividade criminal
  - scope: para efeito da perda prevista no caput deste artigo
**CP:92** `I/a` (effect)
  - words: quando aplicada pena privativa de liberdade por tempo igual ou superior a um ano, nos crimes praticados com abuso de poder ou violação de dever para com a Administração Pública;
  - rule: Como efeito da condenação, perdem-se o cargo, a função pública ou o mandato eletivo quando aplicada pena privativa de liberdade por tempo igual ou superior a um ano, nos crimes praticados com abuso de poder ou violação de dever para com a Administração Pública.
  - conditions: pena privativa de liberdade por tempo igual ou superior a um ano | crimes praticados com abuso de poder ou violação de dever para com a Administração Pública
**CP:92** `I/b` (effect)
  - words: quando for aplicada pena privativa de liberdade por tempo superior a 4 (quatro) anos nos demais casos.
  - rule: Como efeito da condenação, perdem-se o cargo, a função pública ou o mandato eletivo quando aplicada pena privativa de liberdade por tempo superior a quatro anos nos demais casos.
  - conditions: pena privativa de liberdade por tempo superior a quatro anos | demais casos, fora dos crimes de abuso de poder ou violação de dever para com a Administração Pública
**CP:92** `IV` (effect)
  - words: a suspensão, pelo prazo de 180 (cento e oitenta) dias, da eficácia da inscrição no Cadastro Nacional da Pessoa Jurídica (CNPJ) do estabelecimento que, no exercício de atividade comercial ou industrial, for constituída ou utilizada com o fim de permitir, facilitar ou ocultar a prática dos crimes definidos no caput e no § 1º do art. 180 deste Código.
  - rule: Como efeito da condenação, fica suspensa, pelo prazo de 180 dias, a eficácia da inscrição no CNPJ do estabelecimento que, no exercício de atividade comercial ou industrial, seja constituído ou utilizado com o fim de permitir, facilitar ou ocultar a prática dos crimes do caput e do § 1º do art. 180.
  - conditions: estabelecimento que, no exercício de atividade comercial ou industrial, é constituído ou utilizado para permitir, facilitar ou ocultar os crimes do caput e do § 1º do art. 180
  - period/amount: pelo prazo de 180 (cento e oitenta) dias
**CP:92** `p2/I` (effect)
  - words: aplicados os efeitos previstos nos incisos I e II do caput deste artigo;
  - rule: Ao condenado por crime praticado contra a mulher por razões da condição do sexo feminino (§ 1º do art. 121-A) e ao condenado por crime do caput e §§ 1º e 2º do art. 240, do caput e parágrafo único do art. 241, do caput e §§ 1º e 3º do art. 241-A, do caput do art. 241-B, do caput e §§ 1º e 2º do art. 241-D ou do caput e § 1º do art. 244-A do Estatuto da Criança e do Adolescente (Lei nº 8.069/1990) aplicam-se os efeitos dos incisos I e II do caput deste artigo (perda de cargo, função pública ou mandato eletivo; incapacidade para o exercício do poder familiar, da tutela ou da curatela).
  - conditions: condenação por crime praticado contra a mulher por razões da condição do sexo feminino, nos termos do § 1º do art. 121-A | ou condenação por crime do caput e §§ 1º e 2º do art. 240, do caput e parágrafo único do art. 241, do caput e §§ 1º e 3º do art. 241-A, do caput do art. 241-B, do caput e §§ 1º e 2º do art. 241-D ou do caput e § 1º do art. 244-A da Lei nº 8.069/1990
**CP:92** `p2/II` (prohibition)
  - words: vedadas a sua nomeação, designação ou diplomação em qualquer cargo, função pública ou mandato eletivo entre o trânsito em julgado da condenação até o efetivo cumprimento da pena;
  - rule: Ao condenado por crime praticado contra a mulher por razões da condição do sexo feminino (§ 1º do art. 121-A) e ao condenado por crime do caput e §§ 1º e 2º do art. 240, do caput e parágrafo único do art. 241, do caput e §§ 1º e 3º do art. 241-A, do caput do art. 241-B, do caput e §§ 1º e 2º do art. 241-D ou do caput e § 1º do art. 244-A do Estatuto da Criança e do Adolescente (Lei nº 8.069/1990) são vedadas a nomeação, a designação ou a diplomação em qualquer cargo, função pública ou mandato eletivo, desde o trânsito em julgado da condenação até o efetivo cumprimento da pena.
  - conditions: condenação por crime praticado contra a mulher por razões da condição do sexo feminino, nos termos do § 1º do art. 121-A | ou condenação por crime do caput e §§ 1º e 2º do art. 240, do caput e parágrafo único do art. 241, do caput e §§ 1º e 3º do art. 241-A, do caput do art. 241-B, do caput e §§ 1º e 2º do art. 241-D ou do caput e § 1º do art. 244-A da Lei nº 8.069/1990
  - period/amount: do trânsito em julgado da condenação até o efetivo cumprimento da pena
**CP:92** `p2/III` (effect)
  - words: automáticos os efeitos dos incisos I e II do caput e do inciso II do § 2º deste artigo.
  - rule: Ao condenado por crime praticado contra a mulher por razões da condição do sexo feminino (§ 1º do art. 121-A) e ao condenado por crime do caput e §§ 1º e 2º do art. 240, do caput e parágrafo único do art. 241, do caput e §§ 1º e 3º do art. 241-A, do caput do art. 241-B, do caput e §§ 1º e 2º do art. 241-D ou do caput e § 1º do art. 244-A do Estatuto da Criança e do Adolescente (Lei nº 8.069/1990), são automáticos os efeitos dos incisos I e II do caput e a vedação do inciso II do § 2º deste artigo.
  - conditions: condenação por crime praticado contra a mulher por razões da condição do sexo feminino, nos termos do § 1º do art. 121-A | ou condenação por crime do caput e §§ 1º e 2º do art. 240, do caput e parágrafo único do art. 241, do caput e §§ 1º e 3º do art. 241-A, do caput do art. 241-B, do caput e §§ 1º e 2º do art. 241-D ou do caput e § 1º do art. 244-A da Lei nº 8.069/1990
**CP:92** `p4` (effect)
  - words: Na hipótese da reincidência descrita no § 3º deste artigo, o administrador, direta ou indiretamente responsável pela infração cometida, será interditado para o exercício do comércio pelo período de 5 (cinco) anos.
  - rule: Na reincidência do § 3º, o administrador direta ou indiretamente responsável pela infração cometida é interditado para o exercício do comércio pelo período de cinco anos.
  - conditions: reincidência descrita no § 3º | administrador direta ou indiretamente responsável pela infração
  - period/amount: pelo período de 5 (cinco) anos
**CP:93** `pu` (effect)
  - words: A reabilitação poderá, também, atingir os efeitos da condenação, previstos no art. 92 deste Código, vedada reintegração na situação anterior, nos casos dos incisos I e II do mesmo artigo.
  - rule: A reabilitação também pode atingir os efeitos da condenação previstos no art. 92, vedada a reintegração na situação anterior nos casos dos incisos I e II desse artigo.
  - exceptions: reintegração na situação anterior nos casos dos incisos I e II do art. 92
**CP:94** `I` (right)
  - words: tenha tido domicílio no País no prazo acima referido;
  - rule: Para requerer a reabilitação (caput), o condenado deve ter tido domicílio no País no prazo de dois anos referido no caput.
  - conditions: domicílio no País no prazo de dois anos
**CP:94** `III` (right)
  - words: tenha ressarcido o dano causado pelo crime ou demonstre a absoluta impossibilidade de o fazer, até o dia do pedido, ou exiba documento que comprove a renúncia da vítima ou novação da dívida.
  - rule: Para requerer a reabilitação (caput), o condenado deve ter ressarcido o dano causado pelo crime, ou demonstrar a absoluta impossibilidade de fazê-lo, até o dia do pedido, ou exibir documento que comprove a renúncia da vítima ou a novação da dívida.
  - conditions: ressarcimento do dano causado pelo crime até o dia do pedido | demonstração de absoluta impossibilidade de ressarcir o dano até o dia do pedido | documento que comprove a renúncia da vítima ou novação da dívida
**CP:96** `pu` (effect)
  - words: Extinta a punibilidade, não se impõe medida de segurança nem subsiste a que tenha sido imposta.
  - rule: Extinta a punibilidade, não se impõe medida de segurança e não subsiste a que tenha sido imposta.
  - conditions: punibilidade extinta
**CP:97** `p1` (penaltyChange) [Prazo]
  - words: A internação, ou tratamento ambulatorial, será por tempo indeterminado, perdurando enquanto não for averiguada, mediante perícia médica, a cessação de periculosidade. O prazo mínimo deverá ser de 1 (um) a 3 (três) anos.
  - rule: A internação ou o tratamento ambulatorial é por tempo indeterminado, perdurando enquanto não for averiguada, mediante perícia médica, a cessação de periculosidade.
  - conditions: cessação de periculosidade não averiguada mediante perícia médica
**CP:97** `p3` (penaltyChange) [Desinternação ou liberação condicional]
  - words: A desinternação, ou a liberação, será sempre condicional devendo ser restabelecida a situação anterior se o agente, antes do decurso de 1 (um) ano, pratica fato indicativo de persistência de sua periculosidade.
  - rule: A desinternação ou a liberação é sempre condicional; restabelece-se a situação anterior se o agente, antes do decurso de um ano, pratica fato indicativo de persistência de sua periculosidade.
  - conditions: fato indicativo de persistência de periculosidade praticado pelo agente
  - period/amount: antes do decurso de 1 (um) ano
**CP:98** `caput` (penaltyChange) [Substituição da pena por medida de segurança para o semi-imputável]
  - words: Na hipótese do parágrafo único do art. 26 deste Código e necessitando o condenado de especial tratamento curativo, a pena privativa de liberdade pode ser substituída pela internação, ou tratamento ambulatorial, pelo prazo mínimo de 1 (um) a 3 (três) anos, nos termos do artigo anterior e respectivos §§ 1º a 4º.
  - rule: Ao condenado semi-imputável que necessita de especial tratamento curativo, a pena privativa de liberdade pode ser substituída pela internação ou tratamento ambulatorial, nos termos do artigo anterior e respectivos §§ 1º a 4º.
  - conditions: semi-imputável nos termos do parágrafo único do art. 26 | condenado necessita de especial tratamento curativo
  - period/amount: pelo prazo mínimo de 1 (um) a 3 (três) anos
**CP:100** `p3` (permission)
  - words: A ação de iniciativa privada pode intentar-se nos crimes de ação pública, se o Ministério Público não oferece denúncia no prazo legal.
  - rule: Nos crimes de ação pública, a ação de iniciativa privada pode ser intentada se o Ministério Público não oferece denúncia no prazo legal.
  - conditions: Ministério Público não oferece denúncia no prazo legal
**CP:109** `caput` (extinction) [Prescrição antes de transitar em julgado a sentença]
  - words: A prescrição, antes de transitar em julgado a sentença final, salvo o disposto no § 1o do art. 110 deste Código, regula-se pelo máximo da pena privativa de liberdade cominada ao crime, verificando-se:
  - rule: Antes do trânsito em julgado da sentença final, a prescrição regula-se pelo máximo da pena privativa de liberdade cominada ao crime, nos prazos dos incisos seguintes.
  - exceptions: disposto no § 1º do art. 110
**CP:109** `I` (extinction)
  - words: em vinte anos, se o máximo da pena é superior a doze;
  - rule: Antes do trânsito em julgado da sentença final, a prescrição ocorre em vinte anos se o máximo da pena é superior a doze anos.
  - conditions: máximo da pena superior a doze anos
  - period/amount: vinte anos
**CP:109** `II` (extinction)
  - words: em dezesseis anos, se o máximo da pena é superior a oito anos e não excede a doze;
  - rule: Antes do trânsito em julgado da sentença final, a prescrição ocorre em dezesseis anos se o máximo da pena é superior a oito anos e não excede a doze.
  - conditions: máximo da pena superior a oito anos e não excedente a doze
  - period/amount: dezesseis anos
**CP:109** `III` (extinction)
  - words: em doze anos, se o máximo da pena é superior a quatro anos e não excede a oito;
  - rule: Antes do trânsito em julgado da sentença final, a prescrição ocorre em doze anos se o máximo da pena é superior a quatro anos e não excede a oito.
  - conditions: máximo da pena superior a quatro anos e não excedente a oito
  - period/amount: doze anos
**CP:109** `IV` (extinction)
  - words: em oito anos, se o máximo da pena é superior a dois anos e não excede a quatro;
  - rule: Antes do trânsito em julgado da sentença final, a prescrição ocorre em oito anos se o máximo da pena é superior a dois anos e não excede a quatro.
  - conditions: máximo da pena superior a dois anos e não excedente a quatro
  - period/amount: oito anos
**CP:109** `V` (extinction)
  - words: em quatro anos, se o máximo da pena é igual a um ano ou, sendo superior, não excede a dois;
  - rule: Antes do trânsito em julgado da sentença final, a prescrição ocorre em quatro anos se o máximo da pena é igual a um ano ou, sendo superior, não excede a dois.
  - conditions: máximo da pena igual a um ano ou superior e não excedente a dois
  - period/amount: quatro anos
**CP:109** `VI` (extinction)
  - words: em 3 (três) anos, se o máximo da pena é inferior a 1 (um) ano.
  - rule: Antes do trânsito em julgado da sentença final, a prescrição ocorre em três anos se o máximo da pena é inferior a um ano.
  - conditions: máximo da pena inferior a um ano
  - period/amount: três anos
**CP:111** `V` (effect)
  - words: nos crimes contra a dignidade sexual ou que envolvam violência contra a criança e o adolescente, previstos neste Código ou em legislação especial, da data em que a vítima completar 18 (dezoito) anos, salvo se a esse tempo já houver sido proposta a ação penal.
  - rule: Antes do trânsito em julgado da sentença final, a prescrição começa a correr nos crimes contra a dignidade sexual ou que envolvam violência contra a criança e o adolescente, previstos neste Código ou em legislação especial, da data em que a vítima completar dezoito anos.
  - conditions: crimes contra a dignidade sexual ou que envolvam violência contra a criança e o adolescente, previstos neste Código ou em legislação especial
  - exceptions: ação penal já proposta até a data em que a vítima completar 18 (dezoito) anos
  - period/amount: da data em que a vítima completar 18 (dezoito) anos
**CP:115** `caput` (extinction) [Redução dos prazos de prescrição]
  - words: São reduzidos de metade os prazos de prescrição quando o criminoso era, ao tempo do crime, menor de 21 (vinte e um) anos ou, na data da sentença, maior de 70 (setenta) anos, salvo se o crime envolver violência sexual contra a mulher.
  - rule: São reduzidos de metade os prazos de prescrição quando o criminoso era, ao tempo do crime, menor de vinte e um anos ou, na data da sentença, maior de setenta anos.
  - conditions: criminoso menor de 21 (vinte e um) anos ao tempo do crime | criminoso maior de 70 (setenta) anos na data da sentença
  - exceptions: crime envolver violência sexual contra a mulher
  - period/amount:  metade
**CP:116** `III` (effect)
  - words: na pendência de embargos de declaração ou de recursos aos Tribunais Superiores, quando inadmissíveis; e
  - rule: Antes do trânsito em julgado da sentença final, a prescrição não corre na pendência de embargos de declaração ou de recursos aos Tribunais Superiores, quando inadmissíveis.
  - conditions: pendência de embargos de declaração ou de recursos aos Tribunais Superiores inadmissíveis
**CP:117** `p1` (effect)
  - words: Excetuados os casos dos incisos V e VI deste artigo, a interrupção da prescrição produz efeitos relativamente a todos os autores do crime. Nos crimes conexos, que sejam objeto do mesmo processo, estende-se aos demais a interrupção relativa a qualquer deles.
  - rule: A interrupção da prescrição produz efeitos relativamente a todos os autores do crime, salvo nos casos dos incisos V e VI deste artigo (início ou continuação do cumprimento da pena; reincidência).
  - exceptions: casos dos incisos V e VI do art. 117
**CP:121** `p2/V` (crime)
  - words: para assegurar a execução, a ocultação, a impunidade ou vantagem de outro crime:
  - rule: Matar alguém para assegurar a execução, a ocultação, a impunidade ou a vantagem de outro crime é homicídio qualificado, punido com reclusão de doze a trinta anos.
  - conditions: para assegurar a execução, a ocultação, a impunidade ou vantagem de outro crime
  - period/amount:  reclusão, de doze a trinta anos
**CP:121** `p2/VII/a` (crime)
  - words: autoridade ou agente descrito nos arts. 142 e 144 da Constituição Federal, integrantes do sistema prisional e da Força Nacional de Segurança Pública, no exercício da função ou em decorrência dela, ou contra seu cônjuge, companheiro ou parente consanguíneo até o terceiro grau, em razão dessa condição;
  - rule: Matar alguém contra autoridade ou agente descrito nos arts. 142 e 144 da Constituição Federal, integrantes do sistema prisional e da Força Nacional de Segurança Pública, no exercício da função ou em decorrência dela, ou contra seu cônjuge, companheiro ou parente consanguíneo até o terceiro grau, em razão dessa condição, é homicídio qualificado, punido com reclusão de doze a trinta anos.
  - conditions: vítima autoridade ou agente dos arts. 142 e 144 da Constituição Federal, do sistema prisional ou da Força Nacional, no exercício da função ou em decorrência dela | vítima cônjuge, companheiro ou parente consanguíneo até o terceiro grau, em razão dessa condição
  - period/amount:  reclusão, de doze a trinta anos
**CP:121** `p2/IX` (crime) [Homicídio contra menor de 14 (quatorze) anos]
  - words: contra menor de 14 (quatorze) anos:
  - rule: Matar pessoa menor de 14 anos é homicídio qualificado, punido com reclusão de doze a trinta anos.
  - conditions: vítima menor de 14 (quatorze) anos
  - period/amount:  reclusão, de doze a trinta anos
**CP:121** `p2-B/I` (penaltyChange)
  - words: 1/3 (um terço) até a metade se a vítima é pessoa com deficiência ou com doença que implique o aumento de sua vulnerabilidade;
  - rule: A pena do homicídio contra menor de 14 anos é aumentada de 1/3 até a metade se a vítima é pessoa com deficiência ou com doença que implique o aumento de sua vulnerabilidade.
  - conditions: vítima pessoa com deficiência ou com doença que implique o aumento de sua vulnerabilidade
  - period/amount:  1/3 (um terço) até a metade
**CP:121** `p2-B/II` (penaltyChange)
  - words: 2/3 (dois terços) se o autor é ascendente, padrasto ou madrasta, tio, irmão, cônjuge, companheiro, tutor, curador, preceptor ou empregador da vítima ou por qualquer outro título tiver autoridade sobre ela.
  - rule: A pena do homicídio contra menor de 14 anos é aumentada de 2/3 se o autor é pessoa com vínculo de família, tutela, preceptoria ou emprego com a vítima, ou tem autoridade sobre ela por qualquer outro título.
  - conditions: autor ascendente, padrasto ou madrasta, tio, irmão, cônjuge, companheiro, tutor, curador, preceptor ou empregador da vítima, ou quem tenha autoridade sobre ela
  - period/amount:  2/3 (dois terços)
**CP:121** `p2-C/I` (penaltyChange)
  - words: 1/3 (um terço) até a metade se a vítima é pessoa com deficiência ou com doença que acarrete condição limitante ou de vulnerabilidade física ou mental;
  - rule: A pena do homicídio cometido nas dependências de instituição de ensino é aumentada de 1/3 até a metade se a vítima é pessoa com deficiência ou com doença que acarrete condição limitante ou de vulnerabilidade física ou mental.
  - conditions: vítima pessoa com deficiência ou com doença que acarrete condição limitante ou de vulnerabilidade física ou mental
  - period/amount:  1/3 (um terço) até a metade
**CP:121** `p2-C/II` (penaltyChange)
  - words: 2/3 (dois terços) se o autor é ascendente, padrasto ou madrasta, tio, irmão, cônjuge, companheiro, tutor, curador, preceptor ou empregador da vítima ou por qualquer outro título tem autoridade sobre ela ou, ainda, se é professor ou funcionário da instituição de ensino.
  - rule: A pena do homicídio cometido nas dependências de instituição de ensino é aumentada de 2/3 se o autor tem vínculo de família, tutela, preceptoria ou emprego com a vítima, ou tem autoridade sobre ela, ou se é professor ou funcionário da instituição de ensino.
  - conditions: autor ascendente, padrasto ou madrasta, tio, irmão, cônjuge, companheiro, tutor, curador, preceptor ou empregador da vítima, ou quem tenha autoridade sobre ela | autor professor ou funcionário da instituição de ensino
  - period/amount:  2/3 (dois terços)
**CP:121** `p2-D` (crime)
  - words: Se o homicídio doloso é cometido por integrante de organização criminosa ultraviolenta, grupo paramilitar ou milícia privada, no contexto da atuação ou para a consecução das condutas previstas no art. 2º da lei que institui o marco legal do combate ao crime organizado no Brasil.
  - rule: Matar, com dolo, por integrante de organização criminosa ultraviolenta, grupo paramilitar ou milícia privada, no contexto da atuação ou para a consecução das condutas do art. 2º da lei que institui o marco legal do combate ao crime organizado no Brasil, é homicídio qualificado, punido com reclusão de vinte a quarenta anos.
  - conditions: homicídio doloso por integrante de organização criminosa ultraviolenta, grupo paramilitar ou milícia privada | no contexto da atuação ou para a consecução das condutas do art. 2º da lei do marco legal do combate ao crime organizado
  - period/amount:  reclusão, de 20 (vinte) a 40 (quarenta) anos
**CP:121** `p4` (penaltyChange) [Aumento de pena]
  - words: No homicídio culposo, a pena é aumentada de 1/3 (um terço), se o crime resulta de inobservância de regra técnica de profissão, arte ou ofício, ou se o agente deixa de prestar imediato socorro à vítima, não procura diminuir as conseqüências do seu ato, ou foge para evitar prisão em flagrante. Sendo doloso o homicídio, a pena é aumentada de 1/3 (um terço) se o crime é praticado contra pessoa menor de 14 (quatorze) ou maior de 60 (sessenta) anos.
  - rule: No homicídio doloso, a pena é aumentada de um terço se o crime é praticado contra pessoa menor de 14 anos ou maior de 60 anos.
  - conditions: homicídio doloso | vítima menor de 14 (quatorze) ou maior de 60 (sessenta) anos
  - period/amount:  1/3 (um terço)
**CP:121-A** `p2/I` (penaltyChange)
  - words: durante a gestação, nos 3 (três) meses posteriores ao parto ou se a vítima é a mãe ou a responsável por criança, adolescente ou pessoa com deficiência de qualquer idade;
  - rule: A pena do feminicídio é aumentada de 1/3 até a metade se o crime é praticado durante a gestação, nos três meses posteriores ao parto, ou contra a mãe ou a responsável por criança, adolescente ou pessoa com deficiência de qualquer idade.
  - conditions: durante a gestação | nos três meses posteriores ao parto | vítima é a mãe ou a responsável por criança, adolescente ou pessoa com deficiência de qualquer idade
  - period/amount:  de 1/3 (um terço) até a metade
**CP:121-A** `p2/II` (penaltyChange)
  - words: contra pessoa menor de 14 (catorze) anos, maior de 60 (sessenta) anos, com deficiência ou portadora de doenças degenerativas que acarretem condição limitante ou de vulnerabilidade física ou mental;
  - rule: A pena do feminicídio é aumentada de 1/3 até a metade se a vítima é pessoa menor de 14 anos, maior de 60 anos, com deficiência ou portadora de doenças degenerativas que acarretem condição limitante ou de vulnerabilidade física ou mental.
  - conditions: vítima menor de 14 (catorze) anos, maior de 60 (sessenta) anos, com deficiência ou portadora de doenças degenerativas limitantes
  - period/amount:  de 1/3 (um terço) até a metade
**CP:121-A** `p2/IV` (penaltyChange)
  - words: em descumprimento das medidas protetivas de urgência previstas nos incisos I, II e III do caput do art. 22 da Lei nº 11.340, de 7 de agosto de 2006 (Lei Maria da Penha);
  - rule: A pena do feminicídio é aumentada de 1/3 até a metade se o crime é praticado em descumprimento das medidas protetivas de urgência dos incisos I, II e III do caput do art. 22 da Lei Maria da Penha.
  - conditions: em descumprimento das medidas protetivas de urgência previstas no art. 22, I, II e III, da Lei nº 11.340/2006
  - period/amount:  de 1/3 (um terço) até a metade
**CP:121-A** `p2/V` (penaltyChange)
  - words: nas circunstâncias previstas nos incisos III, IV e VIII do § 2º do art. 121 deste Código.
  - rule: A pena do feminicídio é aumentada de 1/3 até a metade se o crime é praticado nas circunstâncias previstas nos incisos III, IV e VIII do § 2º do art. 121.
  - conditions: circunstâncias dos incisos III, IV e VIII do § 2º do art. 121
  - period/amount:  de 1/3 (um terço) até a metade
**CP:121-B** `caput` (crime) [Vicaricídio]
  - words: Matar descendente, ascendente, dependente, enteado ou pessoa sob guarda ou responsabilidade direta da mulher, com o fim específico de causar-lhe sofrimento, punição ou controle, no contexto de violência doméstica e familiar.
  - rule: Matar descendente, ascendente, dependente, enteado ou pessoa sob guarda ou responsabilidade direta da mulher, com o fim específico de causar-lhe sofrimento, punição ou controle, no contexto de violência doméstica e familiar, é vicaricídio, punido com reclusão de vinte a quarenta anos (pena da linha 'Pena').
  - conditions: vítima descendente, ascendente, dependente, enteado ou pessoa sob guarda ou responsabilidade direta da mulher | fim específico de causar-lhe sofrimento, punição ou controle | no contexto de violência doméstica e familiar
  - period/amount:  reclusão, de 20 (vinte) a 40 (quarenta) anos
**CP:122** `p3/II` (penaltyChange)
  - words: se a vítima é menor ou tem diminuída, por qualquer causa, a capacidade de resistência.
  - rule: A pena é duplicada se a vítima é menor ou tem diminuída, por qualquer causa, a capacidade de resistência.
  - conditions: vítima menor | vítima com capacidade de resistência diminuída por qualquer causa
  - period/amount:  duplicada
**CP:122** `p5` (penaltyChange)
  - words: Aplica-se a pena em dobro se o autor é líder, coordenador ou administrador de grupo, de comunidade ou de rede virtual, ou por estes é responsável.
  - rule: Aplica-se a pena em dobro se o autor é líder, coordenador ou administrador de grupo, de comunidade ou de rede virtual, ou por estes é responsável.
  - conditions: autor é líder, coordenador ou administrador de grupo, de comunidade ou de rede virtual, ou por estes é responsável
  - period/amount:  em dobro
**CP:122** `p6` (crime)
  - words: Se o crime de que trata o § 1º deste artigo resulta em lesão corporal de natureza gravíssima e é cometido contra menor de 14 (quatorze) anos ou contra quem, por enfermidade ou deficiência mental, não tem o necessário discernimento para a prática do ato, ou que, por qualquer outra causa, não pode oferecer resistência, responde o agente pelo crime descrito no § 2º do art. 129 deste Código.
  - rule: Se o crime do § 1º resulta em lesão corporal de natureza gravíssima e é cometido contra menor de 14 anos, ou contra quem, por enfermidade ou deficiência mental, não tem o necessário discernimento para a prática do ato, ou que, por qualquer outra causa, não pode oferecer resistência, o agente responde pelo crime de lesão corporal gravíssima do § 2º do art. 129.
  - conditions: lesão gravíssima resultante do crime do § 1º | vítima menor de 14 anos, ou sem o necessário discernimento por enfermidade ou deficiência mental, ou que por qualquer outra causa não pode oferecer resistência
**CP:122** `p7` (crime)
  - words: Se o crime de que trata o § 2º deste artigo é cometido contra menor de 14 (quatorze) anos ou contra quem não tem o necessário discernimento para a prática do ato, ou que, por qualquer outra causa, não pode oferecer resistência, responde o agente pelo crime de homicídio, nos termos do art. 121 deste Código.
  - rule: Se o crime do § 2º é cometido contra menor de 14 anos ou contra quem não tem discernimento para a prática do ato ou não pode oferecer resistência, o agente responde pelo crime de homicídio do art. 121.
  - conditions: vítima menor de 14 anos, sem discernimento ou que não pode oferecer resistência
**CP:126** `pu` (penaltyChange)
  - words: Aplica-se a pena do artigo anterior, se a gestante não é maior de quatorze anos, ou é alienada ou debil mental, ou se o consentimento é obtido mediante fraude, grave ameaça ou violência
  - rule: Aplica-se a pena do art. 125 (reclusão de três a dez anos) se a gestante não é maior de quatorze anos, ou é alienada ou débil mental, ou se o consentimento é obtido mediante fraude, grave ameaça ou violência.
  - conditions: gestante não maior de quatorze anos | gestante alienada ou débil mental | consentimento obtido mediante fraude, grave ameaça ou violência
  - period/amount:  a pena do art. 125 (reclusão, de três a dez anos)
**CP:129** `p1/I` (crime)
  - words: Incapacidade para as ocupações habituais, por mais de trinta dias;
  - rule: Ofender a integridade corporal ou a saúde de outrem, resultando incapacidade para as ocupações habituais por mais de trinta dias, é lesão corporal de natureza grave, punida com reclusão de um a cinco anos.
  - conditions: resulta incapacidade para as ocupações habituais por mais de trinta dias
  - period/amount:  reclusão, de um a cinco anos
**CP:129** `p1/III` (crime)
  - words: debilidade permanente de membro, sentido ou função;
  - rule: Ofender a integridade corporal ou a saúde de outrem, resultando debilidade permanente de membro, sentido ou função, é lesão corporal de natureza grave, punida com reclusão de um a cinco anos.
  - conditions: resulta debilidade permanente de membro, sentido ou função
  - period/amount:  reclusão, de um a cinco anos
**CP:129** `p2/I` (crime)
  - words: Incapacidade permanente para o trabalho;
  - rule: Ofender a integridade corporal ou a saúde de outrem, resultando incapacidade permanente para o trabalho, é lesão corporal qualificada do § 2º, punida com reclusão de dois a oito anos.
  - conditions: resulta incapacidade permanente para o trabalho
  - period/amount:  reclusão, de dois a oito anos
**CP:129** `p2/II` (crime)
  - words: enfermidade incuravel;
  - rule: Ofender a integridade corporal ou a saúde de outrem, resultando enfermidade incurável, é lesão corporal qualificada do § 2º, punida com reclusão de dois a oito anos.
  - conditions: resulta enfermidade incurável
  - period/amount:  reclusão, de dois a oito anos
**CP:129** `p2/IV` (crime)
  - words: deformidade permanente;
  - rule: Ofender a integridade corporal ou a saúde de outrem, resultando deformidade permanente, é lesão corporal qualificada do § 2º, punida com reclusão de dois a oito anos.
  - conditions: resulta deformidade permanente
  - period/amount:  reclusão, de dois a oito anos
**CP:129** `p3-A` (crime)
  - words: No crime previsto no § 3º deste artigo, se cometido no contexto da atuação ou para a consecução das condutas previstas no art. 2º da lei que institui o marco legal do combate ao crime organizado no Brasil:
  - rule: No crime de lesão seguida de morte (§ 3º), se cometido no contexto da atuação ou para a consecução das condutas do art. 2º da lei do marco legal do combate ao crime organizado, a pena é reclusão de vinte a quarenta anos.
  - conditions: lesão seguida de morte cometida no contexto da atuação ou para a consecução das condutas do art. 2º da lei do marco legal do combate ao crime organizado
  - period/amount:  reclusão, de 20 (vinte) a 40 (quarenta) anos
**CP:129** `p5/I` (penaltyChange)
  - words: se ocorre qualquer das hipóteses do parágrafo anterior;
  - rule: O juiz, não sendo graves as lesões, pode substituir a pena de detenção pela de multa se ocorre qualquer das hipóteses do § 4º (motivo de relevante valor social ou moral, ou domínio de violenta emoção logo em seguida a injusta provocação da vítima).
  - conditions: lesões não graves | hipóteses do § 4º (motivo de relevante valor social ou moral, ou domínio de violenta emoção)
**CP:129** `p7` (penaltyChange) [Aumento de pena]
  - words: Aumenta-se a pena de 1/3 (um terço) se ocorrer qualquer das hipóteses dos §§ 4o e 6o do art. 121 deste Código.
  - rule: Aumenta-se a pena da lesão corporal de um terço se ocorre qualquer das hipóteses dos §§ 4º e 6º do art. 121 (aumentos do homicídio).
  - conditions: hipóteses dos §§ 4º e 6º do art. 121
  - period/amount:  de 1/3 (um terço)
**CP:129** `p8-A` (penaltyChange)
  - words: Com exceção do disposto no § 3º-A deste artigo, aumenta-se a pena em 2/3 (dois terços) se a lesão é praticada por integrante de organização criminosa ultraviolenta, grupo paramilitar ou milícia privada, no contexto da atuação ou para a consecução das condutas previstas no art. 2º da lei que institui o marco legal do combate ao crime organizado no Brasil.
  - rule: Com exceção do disposto no § 3º-A, aumenta-se a pena da lesão em dois terços se a lesão é praticada por integrante de organização criminosa ultraviolenta, grupo paramilitar ou milícia privada, no contexto da atuação ou para a consecução das condutas do art. 2º da lei do marco legal do combate ao crime organizado.
  - conditions: lesão praticada por integrante de organização criminosa ultraviolenta, grupo paramilitar ou milícia privada | no contexto da atuação ou para a consecução das condutas do art. 2º da lei do marco legal do combate ao crime organizado
  - exceptions: o disposto no § 3º-A (lesão seguida de morte nas mesmas circunstâncias)
  - period/amount:  2/3 (dois terços)
**CP:129** `p9` (crime) [Violência Doméstica]
  - words: Se a lesão for praticada contra ascendente, descendente, irmão, cônjuge ou companheiro, pessoa com relação de trabalho doméstico ou com quem conviva ou tenha convivido, ou, ainda, prevalecendo-se o agente das relações domésticas, de trabalho doméstico, de coabitação ou de hospitalidade:
  - rule: Ofender a integridade corporal ou a saúde de ascendente, descendente, irmão, cônjuge ou companheiro, de pessoa com relação de trabalho doméstico ou com quem conviva ou tenha convivido, ou prevalecendo-se das relações domésticas, de trabalho doméstico, de coabitação ou de hospitalidade, é lesão corporal de violência doméstica, punida com reclusão de dois a cinco anos.
  - conditions: vítima ascendente, descendente, irmão, cônjuge ou companheiro, pessoa com relação de trabalho doméstico ou com quem conviva ou tenha convivido | prevalecimento das relações domésticas, de trabalho doméstico, de coabitação ou de hospitalidade
  - period/amount:  reclusão, de 2 (dois) a 5 (cinco) anos
**CP:129** `p10` (penaltyChange)
  - words: Nos casos previstos nos §§ 1o a 3o deste artigo, se as circunstâncias são as indicadas no § 9o deste artigo, aumenta-se a pena em 1/3 (um terço).
  - rule: Nos casos dos §§ 1º a 3º, se as circunstâncias são as do § 9º, aumenta-se a pena da lesão em um terço.
  - conditions: casos dos §§ 1º a 3º | circunstâncias do § 9º (violência doméstica e familiar)
  - period/amount:  1/3 (um terço)
**CP:129** `p11` (penaltyChange)
  - words: Na hipótese do § 9o deste artigo, a pena será aumentada de um terço se o crime for cometido contra pessoa portadora de deficiência.
  - rule: Na hipótese do § 9º, a pena da lesão é aumentada de um terço se o crime é cometido contra pessoa portadora de deficiência.
  - conditions: hipótese do § 9º | crime cometido contra pessoa portadora de deficiência
  - period/amount:  de um terço
**CP:129** `p12/I/a` (penaltyChange)
  - words: contra autoridade ou agente descrito nos arts. 142 e 144 da Constituição Federal ou integrantes do sistema prisional ou da Força Nacional de Segurança Pública, no exercício da função ou em decorrência dela, ou contra seu cônjuge, companheiro ou parente consanguíneo até terceiro grau, em razão dessa condição;
  - rule: A pena da lesão dolosa é aumentada de um terço a dois terços se a vítima é autoridade ou agente dos arts. 142 e 144 da Constituição Federal, integrante do sistema prisional ou da Força Nacional de Segurança Pública, no exercício da função ou em decorrência dela, ou contra seu cônjuge, companheiro ou parente consanguíneo até terceiro grau, em razão dessa condição.
  - conditions: vítima autoridade ou agente dos arts. 142 e 144 da Constituição Federal, do sistema prisional ou da Força Nacional, no exercício da função ou em decorrência dela | vítima cônjuge, companheiro ou parente consanguíneo até terceiro grau, em razão dessa condição
  - period/amount:  1/3 (um terço) a 2/3 (dois terços)
**CP:129** `p12/II/a` (penaltyChange)
  - words: a vítima for pessoa com deficiência ou com doença que acarrete condição limitante ou de vulnerabilidade física ou mental; ou
  - rule: A pena da lesão dolosa em instituição de ensino é aumentada de dois terços até o dobro se a vítima é pessoa com deficiência ou com doença que acarrete condição limitante ou de vulnerabilidade física ou mental.
  - conditions: vítima pessoa com deficiência ou com doença que acarrete condição limitante ou de vulnerabilidade física ou mental
  - period/amount:  2/3 (dois terços) ao dobro
**CP:129** `p12/II/b` (penaltyChange)
  - words: o autor for ascendente, padrasto ou madrasta, tio, irmão, cônjuge, companheiro, tutor, curador, preceptor ou empregador da vítima ou por qualquer outro título tiver autoridade sobre ela ou, ainda, for professor ou funcionário da instituição de ensino.
  - rule: A pena da lesão dolosa em instituição de ensino é aumentada de dois terços até o dobro se o autor é ascendente, padrasto ou madrasta, tio, irmão, cônjuge, companheiro, tutor, curador, preceptor ou empregador da vítima, ou quem tenha autoridade sobre ela, ou é professor ou funcionário da instituição de ensino.
  - conditions: autor ascendente, padrasto ou madrasta, tio, irmão, cônjuge, companheiro, tutor, curador, preceptor ou empregador da vítima, ou quem tenha autoridade sobre ela | autor professor ou funcionário da instituição de ensino
  - period/amount:  2/3 (dois terços) ao dobro
**CP:133** `caput` (crime) [Abandono de incapaz]
  - words: Abandonar pessoa que está sob seu cuidado, guarda, vigilância ou autoridade, e, por qualquer motivo, incapaz de defender-se dos riscos resultantes do abandono:
  - rule: Abandonar pessoa que está sob seu cuidado, guarda, vigilância ou autoridade, e, por qualquer motivo, incapaz de defender-se dos riscos resultantes do abandono, é crime punido com reclusão de dois a cinco anos.
  - conditions: vítima sob cuidado, guarda, vigilância ou autoridade do agente | vítima incapaz de defender-se dos riscos do abandono
  - period/amount:  reclusão, de 2 (dois) a 5 (cinco) anos
**CP:133** `p3/III` (penaltyChange)
  - words: se a vítima é maior de 60 (sessenta) anos
  - rule: As penas do abandono de incapaz aumentam-se de um terço se a vítima é maior de 60 anos.
  - conditions: vítima maior de 60 (sessenta) anos
  - period/amount:  de um terço
**CP:136** `caput` (crime) [Maus-tratos]
  - words: Expor a perigo a vida ou a saúde de pessoa sob sua autoridade, guarda ou vigilância, para fim de educação, ensino, tratamento ou custódia, quer privando-a de alimentação ou cuidados indispensáveis, quer sujeitando-a a trabalho excessivo ou inadequado, quer abusando de meios de correção ou disciplina:
  - rule: Expor a perigo a vida ou a saúde de pessoa sob sua autoridade, guarda ou vigilância, para fim de educação, ensino, tratamento ou custódia, privando-a de alimentação ou cuidados indispensáveis, sujeitando-a a trabalho excessivo ou inadequado, ou abusando de meios de correção ou disciplina, é maus-tratos, punido com reclusão de dois a cinco anos.
  - conditions: pessoa sob autoridade, guarda ou vigilância do agente | fim de educação, ensino, tratamento ou custódia | privação de alimentação ou cuidados indispensáveis, trabalho excessivo ou inadequado, ou abuso de meios de correção ou disciplina
  - period/amount:  reclusão, de 2 (dois) a 5 (cinco) anos
**CP:136** `p3` (penaltyChange)
  - words: Aumenta-se a pena de um terço, se o crime é praticado contra pessoa menor de 14 (catorze) anos.
  - rule: A pena dos maus-tratos aumenta-se de um terço se o crime é praticado contra pessoa menor de 14 anos.
  - conditions: vítima menor de 14 (catorze) anos
  - period/amount:  de um terço
**CP:138** `p3` (permission) [Exceção da verdade]
  - words: Admite-se a prova da verdade, salvo:
  - rule: Admite-se a prova da verdade do fato imputado na calúnia, salvo nas hipóteses dos incisos I a III.
  - exceptions: crime de ação privada sem condenação irrecorrível do ofendido | imputação ao Presidente da República ou a chefe de governo estrangeiro (art. 141, I) | crime de ação pública do qual o ofendido foi absolvido por sentença irrecorrível
**CP:140** `caput` (crime) [Injúria]
  - words: Injuriar alguém, ofendendo-lhe a dignidade ou o decoro:
  - rule: Injuriar alguém, ofendendo-lhe a dignidade ou o decoro, é crime punido com detenção de um a seis meses, ou multa.
  - conditions: ofensa à dignidade ou ao decoro da vítima
  - period/amount:  detenção, de um a seis meses, ou multa
**CP:141** `IV` (penaltyChange)
  - words: contra criança, adolescente, pessoa maior de 60 (sessenta) anos ou pessoa com deficiência, exceto na hipótese prevista no § 3º do art. 140 deste Código.
  - rule: As penas dos crimes contra a honra aumentam-se de um terço se o crime é cometido contra criança, adolescente, pessoa maior de 60 anos ou pessoa com deficiência, exceto na hipótese do § 3º do art. 140.
  - conditions: vítima criança, adolescente, pessoa maior de 60 anos ou pessoa com deficiência
  - exceptions: hipótese prevista no § 3º do art. 140
  - period/amount:  de um terço
**CP:142** `pu` (crime)
  - words: Nos casos dos ns. I e III, responde pela injúria ou pela difamação quem lhe dá publicidade.
  - rule: Nos casos dos incisos I e III, responde pela injúria ou pela difamação quem lhe dá publicidade.
  - conditions: casos dos incisos I e III | quem dá publicidade
**CP:145** `caput` (procedure)
  - words: Nos crimes previstos neste Capítulo somente se procede mediante queixa, salvo quando, no caso do art. 140, § 2º, da violência resulta lesão corporal.
  - rule: Nos crimes contra a honra deste Capítulo somente se procede mediante queixa, salvo quando, no caso do art. 140, § 2º, a violência resulta lesão corporal.
  - exceptions: violência do art. 140, § 2º que resulta lesão corporal
**CP:145** `pu` (procedure)
  - words: Procede-se mediante requisição do Ministro da Justiça, no caso do inciso I do caput do art. 141 deste Código, e mediante representação do ofendido, no caso do inciso II do mesmo artigo, bem como no caso do § 3o do art. 140 deste Código.
  - rule: Procede-se mediante requisição do Ministro da Justiça no caso do inciso I do caput do art. 141, e mediante representação do ofendido no caso do inciso II do mesmo artigo e no caso do § 3º do art. 140.
  - conditions: crime do inciso I do art. 141 (requisição) | crime do inciso II do art. 141 (representação) | crime do § 3º do art. 140 (representação)
**CP:146** `caput` (crime) [Constrangimento ilegal]
  - words: Constranger alguém, mediante violência ou grave ameaça, ou depois de lhe haver reduzido, por qualquer outro meio, a capacidade de resistência, a não fazer o que a lei permite, ou a fazer o que ela não manda:
  - rule: Constranger alguém, mediante violência ou grave ameaça, ou depois de lhe reduzir, por qualquer outro meio, a capacidade de resistência, a não fazer o que a lei permite ou a fazer o que ela não manda, é constrangimento ilegal, punido com detenção de três meses a um ano, ou multa.
  - conditions: mediante violência ou grave ameaça | depois de reduzir por qualquer outro meio a capacidade de resistência | a não fazer o que a lei permite ou a fazer o que ela não manda
  - period/amount:  detenção, de três meses a um ano, ou multa
**CP:147** `p2` (procedure)
  - words: Somente se procede mediante representação, exceto na hipótese prevista no § 1º deste artigo.
  - rule: A ameaça procede-se somente mediante representação, exceto na hipótese do § 1º.
  - exceptions: hipótese prevista no § 1º (ameaça contra a mulher por razões da condição do sexo feminino)
**CP:147-A** `caput` (crime) [Perseguição]
  - words: Perseguir alguém, reiteradamente e por qualquer meio, ameaçando-lhe a integridade física ou psicológica, restringindo-lhe a capacidade de locomoção ou, de qualquer forma, invadindo ou perturbando sua esfera de liberdade ou privacidade.
  - rule: Perseguir alguém, reiteradamente e por qualquer meio, ameaçando-lhe a integridade física ou psicológica, restringindo-lhe a capacidade de locomoção ou, de qualquer forma, invadindo ou perturbando sua esfera de liberdade ou privacidade, é crime de perseguição, punido com reclusão de seis meses a dois anos, e multa.
  - conditions: reiteradamente | ameaça à integridade física ou psicológica, restrição da locomoção, ou invasão ou perturbação da esfera de liberdade ou privacidade
  - period/amount:  reclusão, de 6 (seis) meses a 2 (dois) anos, e multa
**CP:147-C** `caput` (crime)
  - words: Ameaçar alguém, por palavra, escrito ou gesto, ou qualquer outro meio simbólico, de causar-lhe mal injusto e grave, no contexto da atuação ou para a consecução das condutas previstas no art. 2º da lei que institui o marco legal do combate ao crime organizado no Brasil:
  - rule: Ameaçar alguém de causar-lhe mal injusto e grave, no contexto da atuação ou para a consecução das condutas do art. 2º da lei do marco legal do combate ao crime organizado, é crime punido com reclusão de um a três anos.
  - conditions: no contexto da atuação ou para a consecução das condutas do art. 2º da lei do marco legal do combate ao crime organizado
  - period/amount:  reclusão, de 1 (um) a 3 (três) anos
**CP:148** `p1/I` (crime)
  - words: se a vítima é ascendente, descendente, cônjuge ou companheiro do agente ou maior de 60 (sessenta) anos;
  - rule: A privação de liberdade mediante sequestro ou cárcere privado é punida com reclusão de dois a cinco anos se a vítima é ascendente, descendente, cônjuge ou companheiro do agente ou maior de 60 anos.
  - conditions: vítima ascendente, descendente, cônjuge ou companheiro do agente, ou maior de 60 (sessenta) anos
  - period/amount:  reclusão, de dois a cinco anos
**CP:148** `p1/III` (crime)
  - words: se a privação da liberdade dura mais de quinze dias.
  - rule: A privação de liberdade mediante sequestro ou cárcere privado é punida com reclusão de dois a cinco anos se a privação dura mais de quinze dias.
  - conditions: privação da liberdade dura mais de quinze dias
  - period/amount:  reclusão, de dois a cinco anos
**CP:148** `p1/IV` (crime)
  - words: se o crime é praticado contra menor de 18 (dezoito) anos;
  - rule: A privação de liberdade mediante sequestro ou cárcere privado é punida com reclusão de dois a cinco anos se o crime é praticado contra menor de 18 anos.
  - conditions: vítima menor de 18 (dezoito) anos
  - period/amount:  reclusão, de dois a cinco anos
**CP:148** `p3` (crime)
  - words: Se cometido por integrante de organização criminosa ultraviolenta, grupo paramilitar ou milícia privada, no contexto da atuação ou para a consecução das condutas previstas no art. 2º da lei que institui o marco legal do combate ao crime organizado no Brasil:
  - rule: Privar alguém de liberdade, mediante sequestro ou cárcere privado, por integrante de organização criminosa ultraviolenta, grupo paramilitar ou milícia privada, no contexto da atuação ou para a consecução das condutas do art. 2º da lei do marco legal do combate ao crime organizado, é punido com reclusão de doze a vinte anos.
  - conditions: cometido por integrante de organização criminosa ultraviolenta, grupo paramilitar ou milícia privada | no contexto da atuação ou para a consecução das condutas do art. 2º da lei do marco legal do combate ao crime organizado
  - period/amount:  reclusão, de 12 (doze) a 20 (vinte) anos
**CP:149-A** `caput` (crime) [Tráfico de Pessoas]
  - words: Agenciar, aliciar, recrutar, transportar, transferir, comprar, alojar ou acolher pessoa, mediante grave ameaça, violência, coação, fraude ou abuso, com a finalidade de:
  - rule: Agenciar, aliciar, recrutar, transportar, transferir, comprar, alojar ou acolher pessoa, mediante grave ameaça, violência, coação, fraude ou abuso, com as finalidades dos incisos I a V, é tráfico de pessoas, punido com reclusão de quatro a oito anos, e multa.
  - conditions: mediante grave ameaça, violência, coação, fraude ou abuso | com as finalidades dos incisos I a V
  - period/amount:  reclusão, de 4 (quatro) a 8 (oito) anos, e multa
**CP:149-A** `I` (crime)
  - words: remover-lhe órgãos, tecidos ou partes do corpo;
  - rule: Incorre no tráfico de pessoas do caput quem o pratica com a finalidade de remover órgãos, tecidos ou partes do corpo da vítima.
  - conditions: finalidade de remover órgãos, tecidos ou partes do corpo
  - period/amount:  reclusão, de 4 (quatro) a 8 (oito) anos, e multa
**CP:149-A** `II` (crime)
  - words: submetê-la a trabalho em condições análogas à de escravo;
  - rule: Incorre no tráfico de pessoas do caput quem o pratica com a finalidade de submeter a vítima a trabalho em condições análogas à de escravo.
  - conditions: finalidade de submeter a vítima a trabalho em condições análogas à de escravo
  - period/amount:  reclusão, de 4 (quatro) a 8 (oito) anos, e multa
**CP:149-A** `III` (crime)
  - words: submetê-la a qualquer tipo de servidão;
  - rule: Incorre no tráfico de pessoas do caput quem o pratica com a finalidade de submeter a vítima a qualquer tipo de servidão.
  - conditions: finalidade de submeter a vítima a qualquer tipo de servidão
  - period/amount:  reclusão, de 4 (quatro) a 8 (oito) anos, e multa
**CP:149-A** `IV` (crime)
  - words: adoção ilegal; ou
  - rule: Incorre no tráfico de pessoas do caput quem o pratica com a finalidade de adoção ilegal.
  - conditions: finalidade de adoção ilegal
  - period/amount:  reclusão, de 4 (quatro) a 8 (oito) anos, e multa
**CP:149-A** `V` (crime)
  - words: exploração sexual.
  - rule: Incorre no tráfico de pessoas do caput quem o pratica com a finalidade de exploração sexual.
  - conditions: finalidade de exploração sexual
  - period/amount:  reclusão, de 4 (quatro) a 8 (oito) anos, e multa
**CP:149-A** `p1/III` (penaltyChange)
  - words: o agente se prevalecer de relações de parentesco, domésticas, de coabitação, de hospitalidade, de dependência econômica, de autoridade ou de superioridade hierárquica inerente ao exercício de emprego, cargo ou função; ou
  - rule: A pena do tráfico de pessoas é aumentada de um terço até a metade se o agente se prevalece de relações de parentesco, domésticas, de coabitação, de hospitalidade, de dependência econômica, de autoridade ou de superioridade hierárquica inerente ao exercício de emprego, cargo ou função.
  - conditions: prevalecimento de relações de parentesco, domésticas, de coabitação, de hospitalidade, de dependência econômica, de autoridade ou de superioridade hierárquica
  - period/amount:  de um terço até a metade
**CP:150** `p3/I` (exemption)
  - words: durante o dia, com observância das formalidades legais, para efetuar prisão ou outra diligência;
  - rule: Não constitui crime a entrada ou permanência em casa alheia durante o dia, com observância das formalidades legais, para efetuar prisão ou outra diligência.
  - conditions: durante o dia | com observância das formalidades legais | para efetuar prisão ou outra diligência
**CP:150** `p4/III` (definition)
  - words: compartimento não aberto ao público, onde alguém exerce profissão ou atividade.
  - rule: Compreende-se na expressão 'casa' o compartimento não aberto ao público, onde alguém exerce profissão ou atividade.
  - conditions: compartimento não aberto ao público, onde alguém exerce profissão ou atividade
  - scope: para o crime de violação de domicílio (art. 150)
**CP:150** `p5/I` (definition)
  - words: hospedaria, estalagem ou qualquer outra habitação coletiva, enquanto aberta, salvo a restrição do n.º II do parágrafo anterior;
  - rule: Não se compreendem na expressão 'casa' a hospedaria, a estalagem ou qualquer outra habitação coletiva, enquanto aberta, salvo a restrição do n.º II do § 4º.
  - conditions: hospedaria, estalagem ou outra habitação coletiva, enquanto aberta
  - exceptions: salvo a restrição do n.º II do § 4º (aposento ocupado de habitação coletiva)
  - scope: para o crime de violação de domicílio (art. 150)
**CP:151** `p4` (procedure)
  - words: Somente se procede mediante representação, salvo nos casos do § 1º, IV, e do § 3º.
  - rule: Os crimes do artigo somente se procedem mediante representação, salvo nos casos do § 1º, IV, e do § 3º.
  - exceptions: casos do § 1º, IV | casos do § 3º
**CP:154-A** `caput` (crime) [Invasão de dispositivo informático]
  - words: Invadir dispositivo informático de uso alheio, conectado ou não à rede de computadores, com o fim de obter, adulterar ou destruir dados ou informações sem autorização expressa ou tácita do usuário do dispositivo ou de instalar vulnerabilidades para obter vantagem ilícita:
  - rule: Invadir dispositivo informático de uso alheio, conectado ou não à rede de computadores, com o fim de obter, adulterar ou destruir dados ou informações, ou de instalar vulnerabilidades para obter vantagem ilícita, é crime, punido com a pena da linha 'pena' do art. 154-A.
  - conditions: dispositivo informático de uso alheio | fim de obter, adulterar ou destruir dados ou informações, ou de instalar vulnerabilidades para obter vantagem ilícita
  - exceptions: autorização expressa ou tácita do usuário do dispositivo
**CP:154-A** `p4` (penaltyChange)
  - words: Na hipótese do § 3o, aumenta-se a pena de um a dois terços se houver divulgação, comercialização ou transmissão a terceiro, a qualquer título, dos dados ou informações obtidos.
  - rule: Na hipótese do § 3º, a pena aumenta-se de um a dois terços se houver divulgação, comercialização ou transmissão a terceiro, a qualquer título, dos dados ou informações obtidos.
  - conditions: hipótese do § 3º | divulgação, comercialização ou transmissão a terceiro dos dados ou informações obtidos
  - period/amount:  de um a dois terços
**CP:154-A** `p5` (penaltyChange)
  - words: Aumenta-se a pena de um terço à metade se o crime for praticado contra:
  - rule: Aumenta-se a pena de um terço à metade se o crime é praticado contra as pessoas indicadas nos incisos I a IV do § 5º.
  - conditions: crime praticado contra as autoridades ou dirigentes dos incisos I a IV
  - period/amount:  de um terço à metade
**CP:155** `p9` (crime)
  - words: A pena é de reclusão de 4 (quatro) a 10 (dez) anos e multa, se a subtração, para si ou para outrem, de coisa alheia móvel é cometida por integrante de organização criminosa ultraviolenta, grupo paramilitar ou milícia privada, no contexto da atuação ou para a consecução das condutas previstas no art. 2º da lei que institui o marco legal do combate ao crime organizado no Brasil.
  - rule: Furto de coisa alheia móvel praticado por integrante de organização criminosa ultraviolenta, grupo paramilitar ou milícia privada, no contexto da atuação ou para a consecução das condutas do art. 2º de lei de marco legal do crime organizado, é punido com reclusão de 4 a 10 anos e multa.
  - conditions: agente integrante de organização criminosa ultraviolenta, grupo paramilitar ou milícia privada | no contexto da atuação ou para a consecução das condutas do art. 2º da lei do marco legal do combate ao crime organizado
**CP:155** `p11/I` (penaltyChange)
  - words: com destruição, rompimento de obstáculo à subtração da coisa ou dano de qualquer natureza;
  - rule: Na hipótese do § 10 (furto de combustíveis), a pena é aumentada de 1/3 se o crime é praticado com destruição, rompimento de obstáculo à subtração da coisa ou dano de qualquer natureza.
  - conditions: hipótese do § 10 (furto de combustíveis) | crime praticado com destruição, rompimento de obstáculo à subtração da coisa ou dano de qualquer natureza
  - period/amount:  de 1/3 (um terço)
**CP:155** `p11/II` (penaltyChange)
  - words: mediante o concurso de 2 (duas) ou mais pessoas;
  - rule: Na hipótese do § 10 (furto de combustíveis), a pena é aumentada de 1/3 se o crime é praticado mediante o concurso de 2 (duas) ou mais pessoas.
  - conditions: hipótese do § 10 (furto de combustíveis) | crime praticado mediante o concurso de 2 (duas) ou mais pessoas
  - period/amount:  de 1/3 (um terço)
**CP:155** `p11/III` (penaltyChange)
  - words: com abuso de confiança ou valendo-se de vínculo atual ou passado com o ente lesado; ou
  - rule: Na hipótese do § 10 (furto de combustíveis), a pena é aumentada de 1/3 se o crime é praticado com abuso de confiança ou valendo-se de vínculo atual ou passado com o ente lesado.
  - conditions: hipótese do § 10 (furto de combustíveis) | crime praticado com abuso de confiança ou valendo-se de vínculo atual ou passado com o ente lesado
  - period/amount:  de 1/3 (um terço)
**CP:155** `p11/IV` (penaltyChange)
  - words: por ocupante de cargo, de emprego ou de função pública.
  - rule: Na hipótese do § 10 (furto de combustíveis), a pena é aumentada de 1/3 se o crime é praticado por ocupante de cargo, de emprego ou de função pública.
  - conditions: hipótese do § 10 (furto de combustíveis) | crime praticado por ocupante de cargo, de emprego ou de função pública
  - period/amount:  de 1/3 (um terço)
**CP:155** `p12/I` (penaltyChange)
  - words: suspensão ou paralisação das atividades do estabelecimento;
  - rule: Na hipótese do § 10 (furto de combustíveis), a pena é aumentada de 2/3 se do crime resulta suspensão ou paralisação das atividades do estabelecimento.
  - conditions: hipótese do § 10 (furto de combustíveis) | do crime resulta suspensão ou paralisação das atividades do estabelecimento
  - period/amount:  de 2/3 (dois terços)
**CP:155** `p12/II` (penaltyChange)
  - words: desabastecimento;
  - rule: Na hipótese do § 10 (furto de combustíveis), a pena é aumentada de 2/3 se do crime resulta desabastecimento.
  - conditions: hipótese do § 10 (furto de combustíveis) | do crime resulta desabastecimento
  - period/amount:  de 2/3 (dois terços)
**CP:155** `p12/III` (penaltyChange)
  - words: incêndio;
  - rule: Na hipótese do § 10 (furto de combustíveis), a pena é aumentada de 2/3 se do crime resulta incêndio.
  - conditions: hipótese do § 10 (furto de combustíveis) | do crime resulta incêndio
  - period/amount:  de 2/3 (dois terços)
**CP:155** `p12/IV` (penaltyChange)
  - words: poluição efetiva ou potencial ao meio ambiente;
  - rule: Na hipótese do § 10 (furto de combustíveis), a pena é aumentada de 2/3 se do crime resulta poluição efetiva ou potencial ao meio ambiente.
  - conditions: hipótese do § 10 (furto de combustíveis) | do crime resulta poluição efetiva ou potencial ao meio ambiente
  - period/amount:  de 2/3 (dois terços)
**CP:155** `p12/V` (penaltyChange)
  - words: lesão corporal grave; ou
  - rule: Na hipótese do § 10 (furto de combustíveis), a pena é aumentada de 2/3 se do crime resulta lesão corporal grave.
  - conditions: hipótese do § 10 (furto de combustíveis) | do crime resulta lesão corporal grave
  - period/amount:  de 2/3 (dois terços)
**CP:155** `p12/VI` (penaltyChange)
  - words: morte.
  - rule: Na hipótese do § 10 (furto de combustíveis), a pena é aumentada de 2/3 se do crime resulta morte.
  - conditions: hipótese do § 10 (furto de combustíveis) | do crime resulta morte
  - period/amount:  de 2/3 (dois terços)
**CP:157** `caput` (crime) [Roubo]
  - words: Subtrair coisa móvel alheia, para si ou para outrem, mediante grave ameaça ou violência a pessoa, ou depois de havê-la, por qualquer meio, reduzido à impossibilidade de resistência:
  - rule: Subtrair coisa móvel alheia, para si ou para outrem, mediante grave ameaça ou violência a pessoa, ou depois de havê-la reduzido à impossibilidade de resistência, é roubo, punido com a pena da linha 'pena' do art. 157.
  - conditions: subtração de coisa móvel alheia | grave ameaça ou violência a pessoa, ou redução da vítima à impossibilidade de resistência por qualquer meio
**CP:157** `p1` (crime)
  - words: Na mesma pena incorre quem, logo depois de subtraída a coisa, emprega violência contra pessoa ou grave ameaça, a fim de assegurar a impunidade do crime ou a detenção da coisa para si ou para terceiro.
  - rule: Incorre na mesma pena do roubo quem, logo depois de subtraída a coisa, emprega violência contra pessoa ou grave ameaça para assegurar a impunidade do crime ou a detenção da coisa para si ou para terceiro.
  - conditions: logo depois de subtraída a coisa | fim de assegurar a impunidade do crime ou a detenção da coisa para si ou para terceiro
**CP:157** `p2-A/III` (penaltyChange)
  - words: se do crime previsto no inciso XI do § 2º deste artigo resulta:
  - rule: Aumenta-se a pena de 2/3 se do crime previsto no inciso XI do § 2º resulta uma das consequências das alíneas a a d.
  - conditions: resultado do crime previsto no inciso XI do § 2º
  - period/amount:  de 2/3 (dois terços)
**CP:157** `p2-A/III/a` (penaltyChange)
  - words: suspensão ou paralisação das atividades do estabelecimento;
  - rule: Resultado de suspensão ou paralisação das atividades do estabelecimento, no caso do inciso XI do § 2º, aumenta a pena de 2/3.
  - conditions: resultado de suspensão ou paralisação das atividades do estabelecimento
  - period/amount:  de 2/3 (dois terços)
**CP:157** `p5` (crime)
  - words: Se o crime previsto no inciso II do § 3º deste artigo é cometido por integrante de organização criminosa ultraviolenta, grupo paramilitar ou milícia privada, no contexto da atuação ou para a consecução das condutas previstas no art. 2º da lei que institui o marco legal do combate ao crime organizado no Brasil, e da violência resulta morte:
  - rule: Roubo do § 3º, inciso II, cometido por integrante de organização criminosa ultraviolenta, grupo paramilitar ou milícia privada, no contexto da atuação ou para a consecução das condutas do marco legal do combate ao crime organizado, e do qual resulta morte, é punido com reclusão de 20 a 40 anos e multa (linha 'p5/pena').
  - conditions: crime do inciso II do § 3º | agente integrante de organização criminosa ultraviolenta, grupo paramilitar ou milícia privada | no contexto da atuação ou para a consecução das condutas previstas no art. 2º da lei que institui o marco legal do combate ao crime organizado no Brasil | da violência resulta morte
**CP:159** `p1` (crime)
  - words: Se o seqüestro dura mais de 24 (vinte e quatro) horas, se o seqüestrado é menor de 18 (dezoito) ou maior de 60 (sessenta) anos, ou se o crime é cometido por bando ou quadrilha.
  - rule: Forma qualificada do seqüestro: se dura mais de 24 horas, se o seqüestrado é menor de 18 ou maior de 60 anos, ou se é cometido por bando ou quadrilha; a pena é a da linha 'p1/pena'.
  - conditions: seqüestro dura mais de 24 horas | ou seqüestrado menor de 18 ou maior de 60 anos | ou crime cometido por bando ou quadrilha
**CP:159** `p4` (penaltyChange)
  - words: Se o crime é cometido em concurso, o concorrente que o denunciar à autoridade, facilitando a libertação do seqüestrado, terá sua pena reduzida de um a dois terços.
  - rule: Se o crime é cometido em concurso, o concorrente que o denuncia à autoridade, facilitando a libertação do sequestrado, tem sua pena reduzida de um a dois terços.
  - conditions: crime cometido em concurso | denúncia à autoridade facilitando a libertação do sequestrado
  - period/amount:  de um a dois terços
**CP:165** `caput` (crime) [Dano em coisa de valor artístico, arqueológico ou histórico]
  - words: Destruir, inutilizar ou deteriorar coisa tombada pela autoridade competente em virtude de valor artístico, arqueológico ou histórico:
  - rule: Destruir, inutilizar ou deteriorar coisa tombada pela autoridade competente em virtude de valor artístico, arqueológico ou histórico é crime, punido com a pena da linha 'pena' do art. 165.
  - conditions: coisa tombada pela autoridade competente | tombamento em virtude de valor artístico, arqueológico ou histórico
**CP:166** `caput` (crime) [Alteração de local especialmente protegido]
  - words: Alterar, sem licença da autoridade competente, o aspecto de local especialmente protegido por lei:
  - rule: Alterar, sem licença da autoridade competente, o aspecto de local especialmente protegido por lei é crime, punido com a pena da linha 'pena' do art. 166.
  - conditions: local especialmente protegido por lei
  - exceptions: licença da autoridade competente
**CP:167** `caput` (procedure) [Ação penal]
  - words: Nos casos do art. 163, do inciso IV do seu parágrafo e do art. 164, somente se procede mediante queixa.
  - rule: Nos casos do art. 163, do inciso IV do seu parágrafo e do art. 164, somente se procede mediante queixa.
  - conditions: crimes dos arts. 163 e 164 e do inciso IV do parágrafo único do art. 163
**CP:168** `p1/II` (penaltyChange)
  - words: na qualidade de tutor, curador, síndico, liquidatário, inventariante, testamenteiro ou depositário judicial;
  - rule: A pena é aumentada de um terço quando o agente recebeu a coisa na qualidade de tutor, curador, síndico, liquidatário, inventariante, testamenteiro ou depositário judicial.
  - conditions: agente recebeu a coisa na qualidade de tutor, curador, síndico, liquidatário, inventariante, testamenteiro ou depositário judicial
  - period/amount:  de um terço
**CP:168-A** `caput` (crime) [Apropriação indébita previdenciária]
  - words: Deixar de repassar à previdência social as contribuições recolhidas dos contribuintes, no prazo e forma legal ou convencional:
  - rule: Deixar de repassar à previdência social as contribuições recolhidas dos contribuintes, no prazo e forma legal ou convencional, é apropriação indébita previdenciária, punida com a pena da linha 'pena' do art. 168-A.
  - conditions: contribuições recolhidas dos contribuintes | não repasse no prazo e forma legal ou convencional
**CP:168-A** `p3` (extinction)
  - words: É facultado ao juiz deixar de aplicar a pena ou aplicar somente a de multa se o agente for primário e de bons antecedentes, desde que:
  - rule: O juiz pode deixar de aplicar a pena, ou aplicar somente a de multa, se o agente é primário e de bons antecedentes, desde que se verifique uma das hipóteses dos incisos I e II do § 3º.
  - conditions: agente primário e de bons antecedentes | uma das hipóteses dos incisos I e II do § 3º
**CP:168-A** `p3/II` (extinction)
  - words: o valor das contribuições devidas, inclusive acessórios, seja igual ou inferior àquele estabelecido pela previdência social, administrativamente, como sendo o mínimo para o ajuizamento de suas execuções fiscais.
  - rule: É facultado ao juiz deixar de aplicar a pena ou aplicar somente a de multa se o agente for primário e de bons antecedentes e o valor das contribuições devidas, inclusive acessórios, for igual ou inferior ao mínimo que a previdência social estabelece administrativamente para o ajuizamento de suas execuções fiscais.
  - conditions: agente primário e de bons antecedentes | valor das contribuições devidas, inclusive acessórios, igual ou inferior ao mínimo para execução fiscal
**CP:168-A** `p4` (extinction)
  - words: A faculdade prevista no § 3o deste artigo não se aplica aos casos de parcelamento de contribuições cujo valor, inclusive dos acessórios, seja superior àquele estabelecido, administrativamente, como sendo o mínimo para o ajuizamento de suas execuções fiscais.
  - rule: A faculdade de deixar de aplicar a pena do § 3º não se aplica aos casos de parcelamento de contribuições cujo valor, inclusive dos acessórios, seja superior ao mínimo para o ajuizamento de execuções fiscais.
  - exceptions: parcelamento de contribuições com valor superior ao mínimo para execução fiscal
**CP:169** `pu/II` (crime) [Apropriação de coisa achada]
  - words: quem acha coisa alheia perdida e dela se apropria, total ou parcialmente, deixando de restituí-la ao dono ou legítimo possuidor ou de entregá-la à autoridade competente, dentro no prazo de quinze dias.
  - rule: Incorre na mesma pena quem acha coisa alheia perdida e dela se apropria, total ou parcialmente, deixando de restituí-la ao dono ou legítimo possuidor ou de entregá-la à autoridade competente, dentro do prazo de quinze dias (apropriação de coisa achada).
  - conditions: achado de coisa alheia perdida | não restituição ao dono ou legítimo possuidor, nem entrega à autoridade competente
  - period/amount: quinze dias
**CP:170** `caput` (penaltyChange)
  - words: Nos crimes previstos neste Capítulo, aplica-se o disposto no art. 155, § 2º.
  - rule: Nos crimes do Capítulo V, aplica-se o privilégio do § 2º do art. 155 (pequeno valor e primariedade do agente).
  - conditions: crime previsto no Capítulo V do Título II (apropriação indébita, arts. 168 a 169)
**CP:171** `p2/VII` (crime) [Cessão de conta laranja]
  - words: cede, gratuita ou onerosamente, conta bancária para que nela transitem recursos destinados ao financiamento de atividade criminosa ou que dela sejam fruto.
  - rule: Nas mesmas penas incorre quem cede, gratuita ou onerosamente, conta bancária para que nela transitem recursos destinados ao financiamento de atividade criminosa ou que dela sejam fruto (cessão de conta laranja).
  - conditions: cessão de conta bancária para trânsito de recursos de atividade criminosa
**CP:171** `p3` (penaltyChange)
  - words: A pena aumenta-se de um terço, se o crime é cometido em detrimento de entidade de direito público ou de instituto de economia popular, assistência social ou beneficência.
  - rule: A pena aumenta-se de um terço se o estelionato é cometido em detrimento de entidade de direito público ou de instituto de economia popular, assistência social ou beneficência.
  - conditions: crime cometido em detrimento de entidade de direito público ou de instituto de economia popular, assistência social ou beneficência
  - period/amount:  de um terço
**CP:172** `caput` (crime) [Duplicata simulada]
  - words: Emitir fatura, duplicata ou nota de venda que não corresponda à mercadoria vendida, em quantidade ou qualidade, ou ao serviço prestado.
  - rule: Emitir fatura, duplicata ou nota de venda que não corresponda à mercadoria vendida, em quantidade ou qualidade, ou ao serviço prestado é duplicata simulada, punida com a pena da linha 'pena' do art. 172.
  - conditions: fatura, duplicata ou nota de venda que não corresponda à mercadoria vendida, em quantidade ou qualidade, ou ao serviço prestado
**CP:173** `caput` (crime) [Abuso de incapazes]
  - words: Abusar, em proveito próprio ou alheio, de necessidade, paixão ou inexperiência de menor, ou da alienação ou debilidade mental de outrem, induzindo qualquer deles à prática de ato suscetível de produzir efeito jurídico, em prejuízo próprio ou de terceiro:
  - rule: Abusar, em proveito próprio ou alheio, de necessidade, paixão ou inexperiência de menor, ou da alienação ou debilidade mental de outrem, induzindo qualquer deles à prática de ato suscetível de produzir efeito jurídico, em prejuízo próprio ou de terceiro, é abuso de incapazes, punido com a pena da linha 'pena' do art. 173.
  - conditions: abuso de necessidade, paixão ou inexperiência de menor, ou de alienação ou debilidade mental de outrem | indução à prática de ato suscetível de produzir efeito jurídico em prejuízo próprio ou de terceiro
**CP:174** `caput` (crime) [Induzimento à especulação]
  - words: Abusar, em proveito próprio ou alheio, da inexperiência ou da simplicidade ou inferioridade mental de outrem, induzindo-o à prática de jogo ou aposta, ou à especulação com títulos ou mercadorias, sabendo ou devendo saber que a operação é ruinosa:
  - rule: Abusar, em proveito próprio ou alheio, da inexperiência ou da simplicidade ou inferioridade mental de outrem, induzindo-o à prática de jogo ou aposta, ou à especulação com títulos ou mercadorias, sabendo ou devendo saber que a operação é ruinosa, é induzimento à especulação, punido com a pena da linha 'pena' do art. 174.
  - conditions: abuso da inexperiência, simplicidade ou inferioridade mental de outrem | indução a jogo ou aposta, ou a especulação com títulos ou mercadorias | sabendo ou devendo saber que a operação é ruinosa
**CP:175** `caput` (crime) [Fraude no comércio]
  - words: Enganar, no exercício de atividade comercial, o adquirente ou consumidor:
  - rule: Enganar, no exercício de atividade comercial, o adquirente ou consumidor, nas formas dos incisos I e II, é fraude no comércio, punida com a pena da linha 'pena' do art. 175.
  - conditions: exercício de atividade comercial | adquirente ou consumidor enganado
**CP:175** `p1` (crime)
  - words: Alterar em obra que lhe é encomendada a qualidade ou o peso de metal ou substituir, no mesmo caso, pedra verdadeira por falsa ou por outra de menor valor; vender pedra falsa por verdadeira; vender, como precioso, metal de ou outra qualidade:
  - rule: Alterar em obra encomendada a qualidade ou o peso de metal, substituir pedra verdadeira por falsa ou de menor valor, vender pedra falsa por verdadeira ou vender como precioso metal de outra qualidade, é crime punido com a pena da linha 'p1/pena'.
  - conditions: alterar, em obra que lhe é encomendada, a qualidade ou o peso de metal, ou substituir nela pedra verdadeira por falsa ou de menor valor | ou vender pedra falsa por verdadeira | ou vender, como precioso, metal de outra qualidade
**CP:180** `p1` (crime) [Receptação qualificada]
  - words: Adquirir, receber, transportar, conduzir, ocultar, ter em depósito, desmontar, montar, remontar, vender, expor à venda, ou de qualquer forma utilizar, em proveito próprio ou alheio, no exercício de atividade comercial ou industrial, coisa que deve saber ser produto de crime:
  - rule: Receptação qualificada: quem adquire, recebe, transporta, conduz, oculta, tem em depósito, desmonta, monta, remonta, vende, expõe à venda ou de qualquer forma utiliza, em proveito próprio ou alheio, no exercício de atividade comercial ou industrial, coisa que deve saber ser produto de crime, é punido com a pena da linha 'p1/pena'.
  - conditions: no exercício de atividade comercial ou industrial | coisa que deve saber ser produto de crime
**CP:180-A** `caput` (crime) [Receptação de animal]
  - words: Adquirir, receber, transportar, conduzir, ocultar, ter em depósito ou vender, com a finalidade de produção ou de comercialização, semovente domesticável de produção, ainda que abatido ou dividido em partes, ou animal doméstico, que sabe ou deve saber ser produto de crime:
  - rule: Adquirir, receber, transportar, conduzir, ocultar, ter em depósito ou vender, com a finalidade de produção ou de comercialização, semovente domesticável de produção, ainda que abatido ou dividido em partes, ou animal doméstico, que sabe ou deve saber ser produto de crime, é receptação de animal, punida com a pena da linha 'pena' do art. 180-A.
  - conditions: com a finalidade de produção ou de comercialização | semovente domesticável de produção, ainda que abatido ou dividido em partes, ou animal doméstico | sabe ou deve saber ser produto de crime
**CP:182** `I` (procedure)
  - words: do cônjuge desquitado ou judicialmente separado;
  - rule: Nos crimes do Título II em prejuízo do cônjuge desquitado ou judicialmente separado, somente se procede mediante representação.
  - conditions: prejuízo do cônjuge desquitado ou judicialmente separado
**CP:183** `III` (other)
  - words: se o crime é praticado contra pessoa com idade igual ou superior a 60 (sessenta) anos.
  - rule: Os arts. 181 e 182 não se aplicam quando o crime é praticado contra pessoa com idade igual ou superior a 60 anos.
  - conditions: vítima com idade igual ou superior a 60 anos
**CP:184** `p4` (exemption)
  - words: O disposto nos §§ 1o, 2o e 3o não se aplica quando se tratar de exceção ou limitação ao direito de autor ou os que lhe são conexos, em conformidade com o previsto na Lei nº 9.610, de 19 de fevereiro de 1998, nem a cópia de obra intelectual ou fonograma, em um só exemplar, para uso privado do copista, sem intuito de lucro direto ou indireto.
  - rule: Os §§ 1º, 2º e 3º não se aplicam às exceções ou limitações ao direito de autor previstas na Lei nº 9.610/1998, nem à cópia de obra intelectual ou fonograma, em um só exemplar, para uso privado do copista, sem intuito de lucro direto ou indireto.
  - conditions: exceção ou limitação ao direito de autor ou aos que lhe são conexos, conforme a Lei nº 9.610/1998 | ou cópia de obra intelectual ou fonograma, em um só exemplar, para uso privado do copista, sem intuito de lucro direto ou indireto
**CP:186** `III` (procedure)
  - words: ação penal pública incondicionada, nos crimes cometidos em desfavor de entidades de direito público, autarquia, empresa pública, sociedade de economia mista ou fundação instituída pelo Poder Público;
  - rule: Procede-se mediante ação penal pública incondicionada nos crimes cometidos em desfavor de entidades de direito público, autarquia, empresa pública, sociedade de economia mista ou fundação instituída pelo Poder Público.
  - conditions: crime cometido em desfavor de entidade de direito público, autarquia, empresa pública, sociedade de economia mista ou fundação instituída pelo Poder Público
**CP:203** `p2` (penaltyChange)
  - words: A pena é aumentada de um sexto a um terço se a vítima é menor de dezoito anos, idosa, gestante, indígena ou portadora de deficiência física ou mental.
  - rule: A pena é aumentada de um sexto a um terço se a vítima é menor de dezoito anos, idosa, gestante, indígena ou portadora de deficiência física ou mental.
  - conditions: vítima menor de dezoito anos, idosa, gestante, indígena ou portadora de deficiência física ou mental
  - period/amount:  de um sexto a um terço
**CP:207** `caput` (crime) [Aliciamento de trabalhadores de um local para outro do território nacional]
  - words: Aliciar trabalhadores, com o fim de levá-los de uma para outra localidade do território nacional:
  - rule: Aliciar trabalhadores, com o fim de levá-los de uma para outra localidade do território nacional, é crime punido com detenção de um a três anos, e multa.
  - conditions: fim de levá-los de uma para outra localidade do território nacional
**CP:207** `p1` (crime)
  - words: Incorre na mesma pena quem recrutar trabalhadores fora da localidade de execução do trabalho, dentro do território nacional, mediante fraude ou cobrança de qualquer quantia do trabalhador, ou, ainda, não assegurar condições do seu retorno ao local de origem.
  - rule: Incorre na mesma pena quem recrutar trabalhadores fora da localidade de execução do trabalho, dentro do território nacional, mediante fraude ou cobrança de qualquer quantia do trabalhador, ou, ainda, não assegurar condições do seu retorno ao local de origem.
  - conditions: recrutamento fora da localidade de execução do trabalho, dentro do território nacional | mediante fraude ou cobrança de quantia do trabalhador, ou sem assegurar condições de retorno ao local de origem
**CP:207** `p2` (penaltyChange)
  - words: A pena é aumentada de um sexto a um terço se a vítima é menor de dezoito anos, idosa, gestante, indígena ou portadora de deficiência física ou mental.
  - rule: A pena é aumentada de um sexto a um terço se a vítima é menor de dezoito anos, idosa, gestante, indígena ou portadora de deficiência física ou mental.
  - conditions: vítima menor de dezoito anos, idosa, gestante, indígena ou portadora de deficiência física ou mental
  - period/amount:  de um sexto a um terço
**CP:213** `p1` (crime)
  - words: Se da conduta resulta lesão corporal de natureza grave ou se a vítima é menor de 18 (dezoito) ou maior de 14 (catorze) anos:
  - rule: Se da conduta resulta lesão corporal de natureza grave, ou se a vítima é menor de 18 ou maior de 14 anos (redação do texto), o estupro é punido com reclusão de 8 a 12 anos (linha 'Pena' de § 1º).
  - conditions: resulta lesão corporal de natureza grave | vítima menor de 18 anos ou maior de 14 anos, conforme a redação
**CP:216-A** `caput` (crime) [Assédio sexual]
  - words: Constranger alguém com o intuito de obter vantagem ou favorecimento sexual, prevalecendo-se o agente da sua condição de superior hierárquico ou ascendência inerentes ao exercício de emprego, cargo ou função.
  - rule: Constranger alguém, com o intuito de obter vantagem ou favorecimento sexual, prevalecendo-se da condição de superior hierárquico ou de ascendência inerente ao exercício de emprego, cargo ou função, é crime de assédio sexual, punido com detenção de um a dois anos.
  - conditions: intuito de obter vantagem ou favorecimento sexual | prevalecimento da condição de superior hierárquico ou de ascendência inerente ao exercício de emprego, cargo ou função
**CP:216-A** `p2` (penaltyChange)
  - words: A pena é aumentada em até um terço se a vítima é menor de 18 (dezoito) anos.
  - rule: A pena é aumentada em até um terço se a vítima é menor de 18 anos.
  - conditions: vítima menor de 18 anos
  - period/amount:  em até um terço
**CP:217-A** `caput` (crime) [Estupro de vulnerável]
  - words: Ter conjunção carnal ou praticar outro ato libidinoso com menor de 14 (catorze) anos:
  - rule: Ter conjunção carnal ou praticar outro ato libidinoso com menor de 14 anos é crime de estupro de vulnerável, punido com reclusão de 10 a 18 anos, e multa (linha 'Pena').
  - conditions: vítima menor de 14 anos
**CP:217-A** `p1` (crime)
  - words: Incorre na mesma pena quem pratica as ações descritas no caput com alguém que, por enfermidade ou deficiência mental, não tem o necessário discernimento para a prática do ato, ou que, por qualquer outra causa, não pode oferecer resistência.
  - rule: Incorre na mesma pena quem pratica as ações descritas no caput com alguém que, por enfermidade ou deficiência mental, não tem o necessário discernimento para a prática do ato, ou que, por qualquer outra causa, não pode oferecer resistência.
  - conditions: vítima sem o necessário discernimento por enfermidade ou deficiência mental | vítima que, por qualquer outra causa, não pode oferecer resistência
**CP:218** `caput` (crime) [Corrupção de menores]
  - words: Induzir alguém menor de 14 (catorze) anos a satisfazer a lascívia de outrem:
  - rule: Induzir alguém menor de 14 anos a satisfazer a lascívia de outrem é crime de corrupção de menores, punido com reclusão de 6 a 14 anos, e multa (linha 'Pena').
  - conditions: vítima menor de 14 anos
**CP:218-A** `caput` (crime) [Satisfação de lascívia mediante presença de criança ou adolescente]
  - words: Praticar, na presença de alguém menor de 14 (catorze) anos, ou induzi-lo a presenciar, conjunção carnal ou outro ato libidinoso, a fim de satisfazer lascívia própria ou de outrem:
  - rule: Praticar, na presença de alguém menor de 14 anos, ou induzi-lo a presenciar, conjunção carnal ou outro ato libidinoso, a fim de satisfazer lascívia própria ou de outrem, é crime de satisfação de lascívia mediante presença de criança ou adolescente, punido com reclusão de 5 a 12 anos, e multa.
  - conditions: presença ou indução a presenciar de vítima menor de 14 anos | fim de satisfazer lascívia própria ou de outrem
**CP:218-B** `caput` (crime) [Favorecimento da prostituição ou de outra forma de exploração sexual de criança ou adolescente ou de vulnerável.]
  - words: Submeter, induzir ou atrair à prostituição ou outra forma de exploração sexual alguém menor de 18 (dezoito) anos ou que, por enfermidade ou deficiência mental, não tem o necessário discernimento para a prática do ato, facilitá-la, impedir ou dificultar que a abandone:
  - rule: Submeter, induzir ou atrair à prostituição ou outra forma de exploração sexual alguém menor de 18 anos, ou que não tem o necessário discernimento por enfermidade ou deficiência mental, facilitar essa exploração, ou impedir ou dificultar que a vítima a abandone, é crime punido com reclusão de 7 a 16 anos, e multa.
  - conditions: vítima menor de 18 anos, ou sem o necessário discernimento por enfermidade ou deficiência mental | submeter, induzir ou atrair à prostituição ou outra forma de exploração sexual; facilitá-la; impedir ou dificultar que a vítima a abandone
**CP:218-B** `p2/I` (crime)
  - words: quem pratica conjunção carnal ou outro ato libidinoso com alguém menor de 18 (dezoito) e maior de 14 (catorze) anos na situação descrita no caput deste artigo;
  - rule: Quem pratica conjunção carnal ou outro ato libidinoso com alguém menor de 18 e maior de 14 anos na situação descrita no caput incorre nas mesmas penas do caput.
  - conditions: vítima menor de 18 e maior de 14 anos | situação descrita no caput
**CP:218-B** `p3` (effect)
  - words: Na hipótese do inciso II do § 2o, constitui efeito obrigatório da condenação a cassação da licença de localização e de funcionamento do estabelecimento.
  - rule: Na hipótese do § 2º, II, a cassação da licença de localização e de funcionamento do estabelecimento é efeito obrigatório da condenação.
  - conditions: hipótese do inciso II do § 2º (proprietário, gerente ou responsável pelo local)
**CP:218-C** `p2` (exemption) [Exclusão de ilicitude]
  - words: Não há crime quando o agente pratica as condutas descritas no caput deste artigo em publicação de natureza jornalística, científica, cultural ou acadêmica com a adoção de recurso que impossibilite a identificação da vítima, ressalvada sua prévia autorização, caso seja maior de 18 (dezoito) anos.
  - rule: Não há crime quando o agente pratica as condutas do caput em publicação de natureza jornalística, científica, cultural ou acadêmica com a adoção de recurso que impossibilite a identificação da vítima; esse recurso é dispensado se a vítima, maior de 18 anos, autorizou previamente a identificação.
  - conditions: publicação de natureza jornalística, científica, cultural ou acadêmica | adoção de recurso que impossibilite a identificação da vítima, ressalvada a prévia autorização da vítima maior de 18 anos
**CP:226** `I` (penaltyChange)
  - words: de quarta parte, se o crime é cometido com o concurso de 2 (duas) ou mais pessoas;
  - rule: A pena é aumentada de um quarto se o crime é cometido com o concurso de duas ou mais pessoas.
  - conditions: concurso de 2 ou mais pessoas
  - period/amount:  de um quarto (quarta parte)
**CP:226** `II` (penaltyChange)
  - words: de metade, se o agente é ascendente, padrasto ou madrasta, tio, irmão, cônjuge, companheiro, tutor, curador, preceptor ou empregador da vítima ou por qualquer outro título tiver autoridade sobre ela;
  - rule: A pena é aumentada de metade se o agente é ascendente, padrasto ou madrasta, tio, irmão, cônjuge, companheiro, tutor, curador, preceptor ou empregador da vítima, ou por qualquer outro título tiver autoridade sobre ela.
  - conditions: agente ascendente, padrasto ou madrasta, tio, irmão, cônjuge, companheiro, tutor, curador, preceptor ou empregador da vítima, ou com autoridade sobre ela por outro título
  - period/amount:  de metade
**CP:226** `IV/a` (penaltyChange) [Estupro coletivo]
  - words: mediante concurso de 2 (dois) ou mais agentes;
  - rule: A pena é aumentada de 1/3 (um terço) a 2/3 (dois terços) se o crime é praticado mediante concurso de 2 ou mais agentes (estupro coletivo).
  - conditions: concurso de 2 ou mais agentes
  - period/amount:  de 1/3 (um terço) a 2/3 (dois terços)
**CP:227** `p1` (crime)
  - words: Se a vítima é maior de 14 (catorze) e menor de 18 (dezoito) anos, ou se o agente é seu ascendente, descendente, cônjuge ou companheiro, irmão, tutor ou curador ou pessoa a quem esteja confiada para fins de educação, de tratamento ou de guarda:
  - rule: Se a vítima é maior de 14 e menor de 18 anos, ou se o agente é seu ascendente, descendente, cônjuge ou companheiro, irmão, tutor ou curador, ou pessoa a quem esteja confiada para fins de educação, de tratamento ou de guarda, a pena é de reclusão de dois a cinco anos (linha 'Pena' de § 1º).
  - conditions: vítima maior de 14 e menor de 18 anos | agente ascendente, descendente, cônjuge ou companheiro, irmão, tutor ou curador, ou pessoa a quem a vítima esteja confiada para educação, tratamento ou guarda
**CP:230** `p1` (crime)
  - words: Se a vítima é menor de 18 (dezoito) e maior de 14 (catorze) anos ou se o crime é cometido por ascendente, padrasto, madrasta, irmão, enteado, cônjuge, companheiro, tutor ou curador, preceptor ou empregador da vítima, ou por quem assumiu, por lei ou outra forma, obrigação de cuidado, proteção ou vigilância:
  - rule: Se a vítima é menor de 18 e maior de 14 anos, ou se o crime é cometido por ascendente, padrasto, madrasta, irmão, enteado, cônjuge, companheiro, tutor ou curador, preceptor ou empregador da vítima, ou por quem assumiu obrigação de cuidado, proteção ou vigilância, a pena é de reclusão de três a seis anos, e multa (linha 'Pena' de § 1º).
  - conditions: vítima menor de 18 e maior de 14 anos | crime cometido por ascendente, padrasto, madrasta, irmão, enteado, cônjuge, companheiro, tutor ou curador, preceptor ou empregador da vítima, ou por quem assumiu obrigação de cuidado, proteção ou vigilância
**CP:234-B** `p1` (duty)
  - words: O sistema de consulta processual tornará de acesso público o nome completo do réu, seu número de inscrição no Cadastro de Pessoas Físicas (CPF) e a tipificação penal do fato a partir da condenação em primeira instância pelos crimes tipificados nos arts. 213, 216-B, 217-A, 218-B, 227, 228, 229 e 230 deste Código, inclusive com os dados da pena ou da medida de segurança imposta, ressalvada a possibilidade de o juiz fundamentadamente determinar a manutenção do sigilo.
  - rule: O sistema de consulta processual deve tornar de acesso público o nome completo do réu, seu CPF e a tipificação penal do fato, a partir da condenação em primeira instância pelos crimes dos arts. 213, 216-B, 217-A, 218-B, 227, 228, 229 e 230, com os dados da pena ou da medida de segurança imposta.
  - conditions: condenação em primeira instância pelos crimes dos arts. 213, 216-B, 217-A, 218-B, 227, 228, 229 e 230
  - exceptions: ressalvada a possibilidade de o juiz fundamentadamente determinar a manutenção do sigilo
**CP:237** `caput` (crime) [Conhecimento prévio de impedimento]
  - words: Contrair casamento, conhecendo a existência de impedimento que lhe cause a nulidade absoluta:
  - rule: Contrair casamento, conhecendo a existência de impedimento que cause nulidade absoluta, é crime punido com detenção de três meses a um ano.
  - conditions: conhecimento de impedimento que cause nulidade absoluta
**CP:238** `caput` (crime) [Simulação de autoridade para celebração de casamento]
  - words: Atribuir-se falsamente autoridade para celebração de casamento:
  - rule: Atribuir-se falsamente autoridade para celebração de casamento é crime punido com detenção de um a três anos, se o fato não constitui crime mais grave.
  - conditions: atribuição falsa de autoridade para celebração de casamento
  - exceptions: se o fato constitui crime mais grave
**CP:244** `caput` (crime) [Abandono material]
  - words: Deixar, sem justa causa, de prover a subsistência do cônjuge, ou de filho menor de 18 (dezoito) anos ou inapto para o trabalho, ou de ascendente inválido ou maior de 60 (sessenta) anos, não lhes proporcionando os recursos necessários ou faltando ao pagamento de pensão alimentícia judicialmente acordada, fixada ou majorada; deixar, sem justa causa, de socorrer descendente ou ascendente, gravemente enfermo:
  - rule: Deixar, sem justa causa, de prover a subsistência do cônjuge, de filho menor de 18 anos ou inapto para o trabalho, ou de ascendente inválido ou maior de 60 anos, não lhes proporcionando os recursos necessários, ou faltando ao pagamento de pensão alimentícia judicialmente acordada, fixada ou majorada, é crime de abandono material, punido com detenção de um a quatro anos e multa (linha 'Pena').
  - conditions: sem justa causa | não prover a subsistência do cônjuge, de filho menor ou inapto, ou de ascendente inválido ou maior de 60 anos, ou faltar ao pagamento de pensão alimentícia judicialmente fixada
**CP:245** `caput` (crime) [Entrega de filho menor a pessoa inidônea]
  - words: Entregar filho menor de 18 (dezoito) anos a pessoa em cuja companhia saiba ou deva saber que o menor fica moral ou materialmente em perigo:
  - rule: Entregar filho menor de 18 anos a pessoa em cuja companhia saiba ou deva saber que o menor fica moral ou materialmente em perigo é crime punido com detenção de um a dois anos.
  - conditions: filho menor de 18 anos | saiba ou deva saber que o menor fica moral ou materialmente em perigo
**CP:245** `p1` (crime)
  - words: A pena é de 1 (um) a 4 (quatro) anos de reclusão, se o agente pratica delito para obter lucro, ou se o menor é enviado para o exterior.
  - rule: A pena da entrega de filho menor a pessoa inidônea é de reclusão de um a quatro anos se o agente pratica o delito para obter lucro, ou se o menor é enviado para o exterior.
  - conditions: agente pratica delito para obter lucro | menor enviado para o exterior
  - period/amount:  de um a quatro anos de reclusão
**CP:245** `p2` (crime)
  - words: Incorre, também, na pena do parágrafo anterior quem, embora excluído o perigo moral ou material, auxilia a efetivação de ato destinado ao envio de menor para o exterior, com o fito de obter lucro.
  - rule: Incorre na pena do § 1º quem, embora excluído o perigo moral ou material, auxilia a efetivação de ato destinado ao envio de menor para o exterior, com o fito de obter lucro.
  - conditions: perigo moral ou material excluído | auxílio à efetivação de ato destinado ao envio de menor para o exterior | fito de obter lucro
**CP:246** `caput` (crime) [Abandono intelectual]
  - words: Deixar, sem justa causa, de prover à instrução primária de filho em idade escolar:
  - rule: Deixar, sem justa causa, de prover à instrução primária de filho em idade escolar é crime punido com detenção de quinze dias a um mês, ou multa.
  - conditions: sem justa causa | filho em idade escolar
**CP:247** `I` (crime)
  - words: freqüente casa de jogo ou mal-afamada, ou conviva com pessoa viciosa ou de má vida;
  - rule: Permitir que menor de dezoito anos, sujeito a seu poder ou confiado à sua guarda ou vigilância, frequente casa de jogo ou mal-afamada, ou conviva com pessoa viciosa ou de má vida, é crime punido com detenção de um a três meses, ou multa (linha 'Pena' do caput).
  - conditions: menor sob seu poder ou confiado à sua guarda ou vigilância | frequentar casa de jogo ou mal-afamada, ou conviver com pessoa viciosa ou de má vida
**CP:247** `II` (crime)
  - words: freqüente espetáculo capaz de pervertê-lo ou de ofender-lhe o pudor, ou participe de representação de igual natureza;
  - rule: Permitir que menor de dezoito anos, sujeito a seu poder ou confiado à sua guarda ou vigilância, frequente espetáculo capaz de pervertê-lo ou de ofender-lhe o pudor, ou participe de representação de igual natureza, é crime punido com detenção de um a três meses, ou multa (linha 'Pena' do caput).
  - conditions: menor sob seu poder ou confiado à sua guarda ou vigilância | frequentar espetáculo capaz de pervertê-lo ou de ofender-lhe o pudor, ou participar de representação de igual natureza
**CP:247** `III` (crime)
  - words: resida ou trabalhe em casa de prostituição;
  - rule: Permitir que menor de dezoito anos, sujeito a seu poder ou confiado à sua guarda ou vigilância, resida ou trabalhe em casa de prostituição, é crime punido com detenção de um a três meses, ou multa (linha 'Pena' do caput).
  - conditions: menor sob seu poder ou confiado à sua guarda ou vigilância | residir ou trabalhar em casa de prostituição
**CP:247** `IV` (crime)
  - words: mendigue ou sirva a mendigo para excitar a comiseração pública:
  - rule: Permitir que menor de dezoito anos, sujeito a seu poder ou confiado à sua guarda ou vigilância, mendigue ou sirva a mendigo para excitar a comiseração pública, é crime punido com detenção de um a três meses, ou multa (linha 'Pena' do caput).
  - conditions: menor sob seu poder ou confiado à sua guarda ou vigilância | mendigar ou servir a mendigo para excitar a comiseração pública
**CP:248** `caput` (crime) [Induzimento a fuga, entrega arbitrária ou sonegação de incapazes]
  - words: Induzir menor de dezoito anos, ou interdito, a fugir do lugar em que se acha por determinação de quem sobre ele exerce autoridade, em virtude de lei ou de ordem judicial; confiar a outrem sem ordem do pai, do tutor ou do curador algum menor de dezoito anos ou interdito, ou deixar, sem justa causa, de entregá-lo a quem legitimamente o reclame:
  - rule: Induzir menor de dezoito anos, ou interdito, a fugir do lugar em que se acha por determinação de quem sobre ele exerce autoridade, em virtude de lei ou de ordem judicial, é crime de induzimento a fuga, punido com detenção de um mês a um ano, ou multa.
  - conditions: menor de dezoito anos ou interdito | fuga do lugar por determinação de quem exerce autoridade em virtude de lei ou de ordem judicial
**CP:248** `caput` (crime) [Induzimento a fuga, entrega arbitrária ou sonegação de incapazes]
  - words: Induzir menor de dezoito anos, ou interdito, a fugir do lugar em que se acha por determinação de quem sobre ele exerce autoridade, em virtude de lei ou de ordem judicial; confiar a outrem sem ordem do pai, do tutor ou do curador algum menor de dezoito anos ou interdito, ou deixar, sem justa causa, de entregá-lo a quem legitimamente o reclame:
  - rule: Confiar a outrem, sem ordem do pai, do tutor ou do curador, menor de dezoito anos ou interdito é crime de entrega arbitrária, punido com detenção de um mês a um ano, ou multa.
  - conditions: sem ordem do pai, do tutor ou do curador | menor de dezoito anos ou interdito
**CP:249** `caput` (crime) [Subtração de incapazes]
  - words: Subtrair menor de dezoito anos ou interdito ao poder de quem o tem sob sua guarda em virtude de lei ou de ordem judicial:
  - rule: Subtrair menor de dezoito anos ou interdito ao poder de quem o tem sob sua guarda, em virtude de lei ou de ordem judicial, é crime punido com detenção de dois meses a dois anos, se o fato não constitui elemento de outro crime.
  - conditions: subtração de menor de dezoito anos ou interdito ao poder de quem o tem sob guarda por lei ou ordem judicial
  - exceptions: se o fato constitui elemento de outro crime
**CP:249** `p2` (extinction)
  - words: No caso de restituição do menor ou do interdito, se este não sofreu maus-tratos ou privações, o juiz pode deixar de aplicar pena.
  - rule: Se o menor ou o interdito é restituído e não sofreu maus-tratos ou privações, o juiz pode deixar de aplicar pena.
  - conditions: restituição do menor ou do interdito | não ter sofrido maus-tratos ou privações
**CP:250** `caput` (crime) [Incêndio]
  - words: Causar incêndio, expondo a perigo a vida, a integridade física ou o patrimônio de outrem:
  - rule: Causar incêndio, expondo a perigo a vida, a integridade física ou o patrimônio de outrem, é crime punido com reclusão de três a seis anos, e multa (linha 'Pena').
  - conditions: expor a perigo a vida, a integridade física ou o patrimônio de outrem
**CP:251** `p2` (penaltyChange) [Aumento de pena]
  - words: As penas aumentam-se de um terço, se ocorre qualquer das hipóteses previstas no § 1º, I, do artigo anterior, ou é visada ou atingida qualquer das coisas enumeradas no nº II do mesmo parágrafo.
  - rule: As penas aumentam-se de um terço se ocorre qualquer das hipóteses do § 1º, I, do artigo anterior (vantagem pecuniária), ou se é visada ou atingida qualquer das coisas enumeradas no nº II do mesmo parágrafo do artigo anterior.
  - conditions: ocorrência de hipótese do art. 250 § 1º I (vantagem pecuniária) | visada ou atingida qualquer das coisas enumeradas no art. 250 § 1º II
  - period/amount:  de um terço
**CP:253** `caput` (crime) [Fabrico, fornecimento, aquisição posse ou transporte de explosivos ou gás tóxico, ou asfixiante]
  - words: Fabricar, fornecer, adquirir, possuir ou transportar, sem licença da autoridade, substância ou engenho explosivo, gás tóxico ou asfixiante, ou material destinado à sua fabricação:
  - rule: Fabricar, fornecer, adquirir, possuir ou transportar, sem licença da autoridade, substância ou engenho explosivo, gás tóxico ou asfixiante, ou material destinado à sua fabricação, é crime punido com detenção de seis meses a dois anos, e multa.
  - conditions: sem licença da autoridade
**CP:254** `caput` (crime) [Inundação]
  - words: Causar inundação, expondo a perigo a vida, a integridade física ou o patrimônio de outrem:
  - rule: Causar inundação, expondo a perigo a vida, a integridade física ou o patrimônio de outrem, é crime punido com reclusão de três a seis anos, e multa, no caso de dolo, ou com detenção de seis meses a dois anos, no caso de culpa.
  - conditions: expor a perigo a vida, a integridade física ou o patrimônio de outrem | dolo ou culpa
**CP:255** `caput` (crime) [Perigo de inundação]
  - words: Remover, destruir ou inutilizar, em prédio próprio ou alheio, expondo a perigo a vida, a integridade física ou o patrimônio de outrem, obstáculo natural ou obra destinada a impedir inundação:
  - rule: Remover, destruir ou inutilizar, em prédio próprio ou alheio, obstáculo natural ou obra destinada a impedir inundação, expondo a perigo a vida, a integridade física ou o patrimônio de outrem, é crime punido com reclusão de um a três anos, e multa.
  - conditions: remoção, destruição ou inutilização de obstáculo natural ou obra destinada a impedir inundação | expor a perigo a vida, a integridade física ou o patrimônio de outrem
**CP:256** `caput` (crime) [Desabamento ou desmoronamento]
  - words: Causar desabamento ou desmoronamento, expondo a perigo a vida, a integridade física ou o patrimônio de outrem:
  - rule: Causar desabamento ou desmoronamento, expondo a perigo a vida, a integridade física ou o patrimônio de outrem, é crime punido com reclusão de um a quatro anos, e multa.
  - conditions: expor a perigo a vida, a integridade física ou o patrimônio de outrem
**CP:257** `caput` (crime) [Subtração, ocultação ou inutilização de material de salvamento]
  - words: Subtrair, ocultar ou inutilizar, por ocasião de incêndio, inundação, naufrágio, ou outro desastre ou calamidade, aparelho, material ou qualquer meio destinado a serviço de combate ao perigo, de socorro ou salvamento; ou impedir ou dificultar serviço de tal natureza:
  - rule: Subtrair, ocultar ou inutilizar, por ocasião de incêndio, inundação, naufrágio, ou outro desastre ou calamidade, aparelho, material ou qualquer meio destinado a serviço de combate ao perigo, de socorro ou salvamento, é crime punido com reclusão de dois a cinco anos, e multa.
  - conditions: por ocasião de incêndio, inundação, naufrágio ou outro desastre ou calamidade | subtração, ocultação ou inutilização de aparelho, material ou meio de combate ao perigo, socorro ou salvamento
**CP:257** `caput` (crime) [Subtração, ocultação ou inutilização de material de salvamento]
  - words: Subtrair, ocultar ou inutilizar, por ocasião de incêndio, inundação, naufrágio, ou outro desastre ou calamidade, aparelho, material ou qualquer meio destinado a serviço de combate ao perigo, de socorro ou salvamento; ou impedir ou dificultar serviço de tal natureza:
  - rule: Impedir ou dificultar serviço de combate ao perigo, de socorro ou salvamento, por ocasião de incêndio, inundação, naufrágio ou outro desastre ou calamidade, é crime punido com reclusão de dois a cinco anos, e multa.
  - conditions: por ocasião de incêndio, inundação, naufrágio ou outro desastre ou calamidade | impedir ou dificultar serviço de combate ao perigo, de socorro ou salvamento
**CP:259** `caput` (crime) [Difusão de doença ou praga]
  - words: Difundir doença ou praga que possa causar dano a floresta, plantação ou animais de utilidade econômica:
  - rule: Difundir doença ou praga que possa causar dano a floresta, plantação ou animais de utilidade econômica é crime punido com reclusão de dois a cinco anos, e multa.
  - conditions: doença ou praga que possa causar dano a floresta, plantação ou animais de utilidade econômica
**CP:265** `caput` (crime) [Atentado contra a segurança de serviço de utilidade pública]
  - words: Atentar contra a segurança ou o funcionamento de serviço de água, luz, força ou calor, ou qualquer outro de utilidade pública:
  - rule: Atentar contra a segurança ou o funcionamento de serviço de água, luz, força ou calor, ou qualquer outro de utilidade pública, é crime punido com reclusão de um a cinco anos, e multa.
  - conditions: atentado contra a segurança ou o funcionamento de serviço de utilidade pública
**CP:266** `p1` (crime)
  - words: Incorre na mesma pena quem interrompe serviço telemático ou de informação de utilidade pública, ou impede ou dificulta-lhe o restabelecimento.
  - rule: Incorre na mesma pena quem interrompe serviço telemático ou de informação de utilidade pública, ou impede ou dificulta-lhe o restabelecimento.
  - conditions: interrupção de serviço telemático ou de informação de utilidade pública | impedimento ou dificultação do restabelecimento
**CP:266** `p2/I` (penaltyChange)
  - words: por ocasião de calamidade pública;
  - rule: Aplicam-se as penas em dobro se o crime é cometido por ocasião de calamidade pública.
  - conditions: por ocasião de calamidade pública
  - period/amount:  em dobro
**CP:269** `caput` (crime) [Omissão de notificação de doença]
  - words: Deixar o médico de denunciar à autoridade pública doença cuja notificação é compulsória:
  - rule: Deixar o médico de denunciar à autoridade pública doença cuja notificação é compulsória é crime punido com detenção de seis meses a dois anos, e multa.
  - conditions: médico | doença de notificação compulsória não denunciada à autoridade pública
**CP:273** `p1-B/III` (crime)
  - words: sem as características de identidade e qualidade admitidas para a sua comercialização;
  - rule: Pratica o crime quem realiza as ações do § 1º em relação a produto sem as características de identidade e qualidade admitidas para a sua comercialização, sujeito às penas deste artigo.
  - conditions: produto sem as características de identidade e qualidade admitidas para sua comercialização
**CP:273** `p1-B/IV` (crime)
  - words: com redução de seu valor terapêutico ou de sua atividade;
  - rule: Pratica o crime quem realiza as ações do § 1º em relação a produto com redução de seu valor terapêutico ou de sua atividade, sujeito às penas deste artigo.
  - conditions: produto com redução de seu valor terapêutico ou de sua atividade
**CP:273** `p1-B/VI` (crime)
  - words: adquiridos de estabelecimento sem licença da autoridade sanitária competente.
  - rule: Pratica o crime quem realiza as ações do § 1º em relação a produto adquirido de estabelecimento sem licença da autoridade sanitária competente, sujeito às penas deste artigo.
  - conditions: produto adquirido de estabelecimento sem licença da autoridade sanitária competente
**CP:275** `caput` (crime) [Invólucro ou recipiente com falsa indicação]
  - words: Inculcar, em invólucro ou recipiente de produtos alimentícios, terapêuticos ou medicinais, a existência de substância que não se encontra em seu conteúdo ou que nele existe em quantidade menor que a mencionada:
  - rule: Inculcar, em invólucro ou recipiente de produtos alimentícios, terapêuticos ou medicinais, a existência de substância que não se encontra em seu conteúdo, ou que nele existe em quantidade menor que a mencionada, é crime punido com reclusão de um a cinco anos, e multa.
  - conditions: substância que não se encontra no conteúdo do invólucro ou recipiente | substância que nele existe em quantidade menor que a mencionada
**CP:276** `caput` (crime) [Produto ou substância nas condições dos dois artigos anteriores]
  - words: Vender, expor à venda, ter em depósito para vender ou, de qualquer forma, entregar a consumo produto nas condições dos arts. 274 e 275.
  - rule: Vender, expor à venda, ter em depósito para vender ou, de qualquer forma, entregar a consumo produto nas condições dos arts. 274 e 275 é crime punido com reclusão de um a cinco anos, e multa.
  - conditions: produto nas condições dos arts. 274 e 275
**CP:285** `caput` (penaltyChange) [Forma qualificada]
  - words: Aplica-se o disposto no art. 258 aos crimes previstos neste Capítulo, salvo quanto ao definido no art. 267.
  - rule: Aplica-se o disposto no art. 258 aos crimes previstos neste Capítulo, salvo quanto ao definido no art. 267.
  - conditions: crimes previstos no Capítulo III do Título VIII (saúde pública)
  - exceptions: quanto ao crime definido no art. 267
**CP:286** `pu` (crime)
  - words: Incorre na mesma pena quem incita, publicamente, animosidade entre as Forças Armadas, ou delas contra os poderes constitucionais, as instituições civis ou a sociedade.
  - rule: Incorre na mesma pena quem incita, publicamente, animosidade entre as Forças Armadas, ou delas contra os poderes constitucionais, as instituições civis ou a sociedade.
  - conditions: incitação pública de animosidade entre as Forças Armadas, ou delas contra os poderes constitucionais, as instituições civis ou a sociedade
**CP:288-A** `caput` (crime) [Constituição de milícia privada]
  - words: Constituir, organizar, integrar, manter ou custear organização paramilitar, milícia particular, grupo ou esquadrão com a finalidade de praticar qualquer dos crimes previstos neste Código:
  - rule: Constituir, organizar, integrar, manter ou custear organização paramilitar, milícia particular, grupo ou esquadrão com a finalidade de praticar qualquer dos crimes previstos neste Código é crime punido com reclusão de quatro a oito anos.
  - conditions: finalidade de praticar qualquer dos crimes previstos neste Código
**CP:289** `p2` (crime)
  - words: Quem, tendo recebido de boa-fé, como verdadeira, moeda falsa ou alterada, a restitui à circulação, depois de conhecer a falsidade, é punido com detenção, de seis meses a dois anos, e multa.
  - rule: Quem, tendo recebido de boa-fé, como verdadeira, moeda falsa ou alterada, a restitui à circulação depois de conhecer a falsidade é punido com detenção de seis meses a dois anos e multa.
  - conditions: recebida de boa-fé, como verdadeira | restituída à circulação depois de conhecer a falsidade
**CP:293** `p1/III` (crime)
  - words: importa, exporta, adquire, vende, expõe à venda, mantém em depósito, guarda, troca, cede, empresta, fornece, porta ou, de qualquer forma, utiliza em proveito próprio ou alheio, no exercício de atividade comercial ou industrial, produto ou mercadoria:
  - rule: Incorre na mesma pena do caput quem, no exercício de atividade comercial ou industrial, importa, exporta, adquire, vende, expõe à venda, mantém em depósito, guarda, troca, cede, empresta, fornece, porta ou utiliza produto ou mercadoria nas hipóteses das alíneas a e b.
  - conditions: no exercício de atividade comercial ou industrial
**CP:293** `p4` (crime)
  - words: Quem usa ou restitui à circulação, embora recebido de boa-fé, qualquer dos papéis falsificados ou alterados, a que se referem este artigo e o seu § 2º, depois de conhecer a falsidade ou alteração, incorre na pena de detenção, de seis meses a dois anos, ou multa.
  - rule: Quem usa ou restitui à circulação, recebido de boa-fé, papel falsificado ou alterado do caput ou do § 2º, depois de conhecer a falsidade, é punido com detenção de seis meses a dois anos ou multa.
  - conditions: recebido de boa-fé | depois de conhecer a falsidade ou alteração
**CP:306** `pu` (crime)
  - words: Se a marca ou sinal falsificado é o que usa a autoridade pública para o fim de fiscalização sanitária, ou para autenticar ou encerrar determinados objetos, ou comprovar o cumprimento de formalidade legal:
  - rule: Se a marca ou sinal falsificado é o que a autoridade pública usa para fiscalização sanitária, para autenticar ou encerrar determinados objetos, ou para comprovar o cumprimento de formalidade legal, falsificá-lo (fabricando-o ou alterando-o) ou usá-lo, falsificado por outrem, é punido com reclusão ou detenção de um a três anos e multa (linha "Pena" do parágrafo único).
  - conditions: marca ou sinal que a autoridade pública usa para fiscalização sanitária, para autenticar ou encerrar determinados objetos, ou para comprovar o cumprimento de formalidade legal
**CP:311** `p3` (crime)
  - words: Praticar as condutas de que tratam os incisos II ou III do § 2º deste artigo no exercício de atividade comercial ou industrial:
  - rule: Praticar as condutas dos incisos II ou III do § 2º no exercício de atividade comercial ou industrial é crime, punido com reclusão de quatro a oito anos e multa (linha "Pena" do § 3º).
  - conditions: no exercício de atividade comercial ou industrial
**CP:311-A** `caput` (crime) [Fraudes em certames de interesse público]
  - words: Utilizar ou divulgar, indevidamente, com o fim de beneficiar a si ou a outrem, ou de comprometer a credibilidade do certame, conteúdo sigiloso de:
  - rule: Utilizar ou divulgar indevidamente conteúdo sigiloso de concurso público, avaliação ou exame públicos, processo seletivo para ingresso no ensino superior, ou exame ou processo seletivo previsto em lei, com o fim de beneficiar a si ou a outrem, ou de comprometer a credibilidade do certame, é crime, punido com reclusão de um a quatro anos e multa (linha "Pena").
  - conditions: com o fim de beneficiar a si ou a outrem, ou de comprometer a credibilidade do certame
**CP:312** `p1` (crime)
  - words: Aplica-se a mesma pena, se o funcionário público, embora não tendo a posse do dinheiro, valor ou bem, o subtrai, ou concorre para que seja subtraído, em proveito próprio ou alheio, valendo-se de facilidade que lhe proporciona a qualidade de funcionário.
  - rule: Aplica-se a mesma pena ao funcionário público que, sem a posse do bem, o subtrai ou concorre para sua subtração, em proveito próprio ou alheio, valendo-se de facilidade que o cargo lhe proporciona.
  - conditions: sem a posse do bem | valendo-se de facilidade que lhe proporciona a qualidade de funcionário
**CP:313-B** `caput` (crime) [Modificação ou alteração não autorizada de sistema de informações]
  - words: Modificar ou alterar, o funcionário, sistema de informações ou programa de informática sem autorização ou solicitação de autoridade competente:
  - rule: O funcionário que modifica ou altera sistema de informações ou programa de informática sem autorização ou solicitação de autoridade competente é punido com detenção de três meses a dois anos e multa (linha "Pena").
  - conditions: sem autorização ou solicitação de autoridade competente
**CP:320** `caput` (crime) [Condescendência criminosa]
  - words: Deixar o funcionário, por indulgência, de responsabilizar subordinado que cometeu infração no exercício do cargo ou, quando lhe falte competência, não levar o fato ao conhecimento da autoridade competente:
  - rule: O funcionário que, por indulgência, deixa de responsabilizar subordinado que cometeu infração no exercício do cargo, ou, sem competência para tanto, deixa de levar o fato à autoridade competente, é punido com detenção de quinze dias a um mês ou multa (linha "Pena") (condescendência criminosa).
  - conditions: por indulgência | subordinado que cometeu infração no exercício do cargo | quando lhe falte competência, não levar o fato à autoridade competente
**CP:321** `caput` (crime) [Advocacia administrativa]
  - words: Patrocinar, direta ou indiretamente, interesse privado perante a administração pública, valendo-se da qualidade de funcionário:
  - rule: O funcionário que patrocina, direta ou indiretamente, interesse privado perante a administração pública, valendo-se da qualidade de funcionário, é punido com detenção de um a três meses ou multa (linha "Pena") (advocacia administrativa).
  - conditions: valendo-se da qualidade de funcionário
**CP:334** `p1/III` (crime)
  - words: vende, expõe à venda, mantém em depósito ou, de qualquer forma, utiliza em proveito próprio ou alheio, no exercício de atividade comercial ou industrial, mercadoria de procedência estrangeira que introduziu clandestinamente no País ou importou fraudulentamente ou que sabe ser produto de introdução clandestina no território nacional ou de importação fraudulenta por parte de outrem;
  - rule: Incorre na mesma pena do caput quem, no exercício de atividade comercial ou industrial, vende, expõe à venda, mantém em depósito ou utiliza mercadoria de procedência estrangeira que introduziu clandestinamente no País, ou importou fraudulentamente, ou que sabe ser produto de introdução clandestina ou importação fraudulenta.
  - conditions: no exercício de atividade comercial ou industrial | mercadoria introduzida clandestinamente ou importada fraudulentamente, ou que sabe ser produto dessa introdução ou importação
**CP:334** `p1/IV` (crime)
  - words: adquire, recebe ou oculta, em proveito próprio ou alheio, no exercício de atividade comercial ou industrial, mercadoria de procedência estrangeira, desacompanhada de documentação legal ou acompanhada de documentos que sabe serem falsos.
  - rule: Incorre na mesma pena do caput quem, no exercício de atividade comercial ou industrial, adquire, recebe ou oculta mercadoria de procedência estrangeira desacompanhada de documentação legal ou acompanhada de documentos que sabe falsos.
  - conditions: no exercício de atividade comercial ou industrial | mercadoria desacompanhada de documentação legal, ou acompanhada de documentos que sabe falsos
**CP:334-A** `p1/IV` (crime)
  - words: vende, expõe à venda, mantém em depósito ou, de qualquer forma, utiliza em proveito próprio ou alheio, no exercício de atividade comercial ou industrial, mercadoria proibida pela lei brasileira;
  - rule: Incorre na mesma pena do caput quem, no exercício de atividade comercial ou industrial, vende, expõe à venda, mantém em depósito ou utiliza mercadoria proibida pela lei brasileira.
  - conditions: no exercício de atividade comercial ou industrial
**CP:334-A** `p1/V` (crime)
  - words: adquire, recebe ou oculta, em proveito próprio ou alheio, no exercício de atividade comercial ou industrial, mercadoria proibida pela lei brasileira.
  - rule: Incorre na mesma pena do caput quem, no exercício de atividade comercial ou industrial, adquire, recebe ou oculta mercadoria proibida pela lei brasileira.
  - conditions: no exercício de atividade comercial ou industrial
**CP:335** `caput` (crime) [Impedimento, perturbação ou fraude de concorrência]
  - words: Impedir, perturbar ou fraudar concorrência pública ou venda em hasta pública, promovida pela administração federal, estadual ou municipal, ou por entidade paraestatal; afastar ou procurar afastar concorrente ou licitante, por meio de violência, grave ameaça, fraude ou oferecimento de vantagem:
  - rule: Impedir, perturbar ou fraudar concorrência pública ou venda em hasta pública promovida pela administração ou por entidade paraestatal é crime, punido com detenção de seis meses a dois anos ou multa, além da pena correspondente à violência (linha "Pena").
  - conditions: concorrência pública ou venda em hasta pública promovida pela administração federal, estadual ou municipal, ou por entidade paraestatal
**CP:337-A** `p2` (extinction)
  - words: É facultado ao juiz deixar de aplicar a pena ou aplicar somente a de multa se o agente for primário e de bons antecedentes, desde que:
  - rule: O juiz pode deixar de aplicar a pena, ou aplicar somente a de multa, ao agente primário e de bons antecedentes, desde que se cumpra a condição do inciso II.
  - conditions: agente primário e de bons antecedentes | condição do inciso II (valor igual ou inferior ao mínimo para execução fiscal)
**CP:337-A** `p2/II` (extinction)
  - words: o valor das contribuições devidas, inclusive acessórios, seja igual ou inferior àquele estabelecido pela previdência social, administrativamente, como sendo o mínimo para o ajuizamento de suas execuções fiscais.
  - rule: Para o juiz deixar de aplicar a pena ou aplicar somente a multa (§ 2º), o valor das contribuições devidas, com acessórios, deve ser igual ou inferior ao mínimo que a previdência fixa administrativamente para ajuizar execuções fiscais.
  - conditions: valor das contribuições devidas, inclusive acessórios, igual ou inferior ao mínimo administrativo para ajuizamento de execuções fiscais
**CP:337-A** `p3` (penaltyChange)
  - words: Se o empregador não é pessoa jurídica e sua folha de pagamento mensal não ultrapassa R$ 1.510,00 (um mil, quinhentos e dez reais), o juiz poderá reduzir a pena de um terço até a metade ou aplicar apenas a de multa.
  - rule: Se o empregador não é pessoa jurídica e sua folha de pagamento mensal não ultrapassa R$ 1.510,00, o juiz pode reduzir a pena de um terço até a metade ou aplicar apenas a de multa.
  - conditions: empregador não é pessoa jurídica | folha de pagamento mensal não ultrapassa R$ 1.510,00
  - period/amount:  de um terço até a metade
**CP:337-L** `caput` (crime) [Fraude em licitação ou contrato]
  - words: Fraudar, em prejuízo da Administração Pública, licitação ou contrato dela decorrente, mediante:
  - rule: Fraudar, em prejuízo da Administração Pública, licitação ou contrato dela decorrente, mediante as modalidades dos incisos I a V, é crime (fraude em licitação ou contrato), punido com a pena da linha 'Pena'.
  - conditions: em prejuízo da Administração Pública | mediante uma das modalidades dos incisos I a V
**CP:337-L** `I` (crime)
  - words: entrega de mercadoria ou prestação de serviços com qualidade ou em quantidade diversas das previstas no edital ou nos instrumentos contratuais;
  - rule: Fraudar licitação ou contrato dela decorrente, em prejuízo da Administração Pública, mediante entrega de mercadoria ou prestação de serviços com qualidade ou quantidade diversas das previstas no edital ou nos instrumentos contratuais; punido com a pena do caput.
  - conditions: entrega de mercadoria ou prestação de serviços com qualidade ou quantidade diversas das previstas no edital ou nos instrumentos contratuais
**CP:337-L** `II` (crime)
  - words: fornecimento, como verdadeira ou perfeita, de mercadoria falsificada, deteriorada, inservível para consumo ou com prazo de validade vencido;
  - rule: Fraudar licitação ou contrato dela decorrente, em prejuízo da Administração Pública, mediante fornecimento, como verdadeira ou perfeita, de mercadoria falsificada, deteriorada, inservível para consumo ou com prazo de validade vencido; punido com a pena do caput.
  - conditions: fornecimento, como verdadeira ou perfeita, de mercadoria falsificada, deteriorada, inservível para consumo ou com prazo de validade vencido
**CP:337-L** `IV` (crime)
  - words: alteração da substância, qualidade ou quantidade da mercadoria ou do serviço fornecido;
  - rule: Fraudar licitação ou contrato dela decorrente, em prejuízo da Administração Pública, mediante alteração da substância, qualidade ou quantidade da mercadoria ou do serviço fornecido; punido com a pena do caput.
  - conditions: alteração da substância, qualidade ou quantidade da mercadoria ou do serviço fornecido
**CP:337-O** `caput` (crime) [Omissão grave de dado ou de informação por projetista]
  - words: Omitir, modificar ou entregar à Administração Pública levantamento cadastral ou condição de contorno em relevante dissonância com a realidade, em frustração ao caráter competitivo da licitação ou em detrimento da seleção da proposta mais vantajosa para a Administração Pública, em contratação para a elaboração de projeto básico, projeto executivo ou anteprojeto, em diálogo competitivo ou em procedimento de manifestação de interesse:
  - rule: Omitir, modificar ou entregar à Administração Pública levantamento cadastral ou condição de contorno em relevante dissonância com a realidade, em frustração ao caráter competitivo da licitação ou em detrimento da seleção da proposta mais vantajosa, em contratação para projeto básico, projeto executivo, anteprojeto, diálogo competitivo ou procedimento de manifestação de interesse, é crime, punido com a pena da linha 'Pena'.
  - conditions: relevante dissonância com a realidade | em frustração ao caráter competitivo da licitação ou em detrimento da seleção da proposta mais vantajosa | em contratação para projeto básico, projeto executivo, anteprojeto, diálogo competitivo ou procedimento de manifestação de interesse
**CP:342** `p1` (penaltyChange)
  - words: As penas aumentam-se de um sexto a um terço, se o crime é praticado mediante suborno ou se cometido com o fim de obter prova destinada a produzir efeito em processo penal, ou em processo civil em que for parte entidade da administração pública direta ou indireta.
  - rule: As penas do falso testemunho ou falsa perícia aumentam-se de um sexto a um terço se o crime é praticado mediante suborno, ou com o fim de obter prova destinada a produzir efeito em processo penal ou em processo civil em que seja parte entidade da administração pública direta ou indireta.
  - conditions: crime praticado mediante suborno | fim de obter prova destinada a produzir efeito em processo penal ou em processo civil com parte entidade da administração pública
  - period/amount:  de um sexto a um terço
**CP:343** `pu` (penaltyChange)
  - words: As penas aumentam-se de um sexto a um terço, se o crime é cometido com o fim de obter prova destinada a produzir efeito em processo penal ou em processo civil em que for parte entidade da administração pública direta ou indireta.
  - rule: As penas do crime do caput aumentam-se de um sexto a um terço se o crime é cometido com o fim de obter prova destinada a produzir efeito em processo penal, ou em processo civil em que seja parte entidade da administração pública direta ou indireta.
  - conditions: fim de obter prova destinada a produzir efeito em processo penal, ou em processo civil com parte entidade da administração pública
  - period/amount:  de um sexto a um terço
**CP:344** `caput` (crime) [Coação no curso do processo]
  - words: Usar de violência ou grave ameaça, com o fim de favorecer interesse próprio ou alheio, contra autoridade, parte, ou qualquer outra pessoa que funciona ou é chamada a intervir em processo judicial, policial ou administrativo, ou em juízo arbitral:
  - rule: Usar de violência ou grave ameaça, com o fim de favorecer interesse próprio ou alheio, contra autoridade, parte ou pessoa que funciona ou é chamada a intervir em processo judicial, policial ou administrativo, ou em juízo arbitral, é crime (coação no curso do processo), punido com a pena da linha 'Pena'.
  - conditions: com o fim de favorecer interesse próprio ou alheio | contra autoridade, parte ou pessoa que funciona ou é chamada a intervir no processo ou no juízo arbitral
**CP:344** `pu` (penaltyChange)
  - words: A pena aumenta-se de 1/3 (um terço) até a metade se o processo envolver crime contra a dignidade sexual.
  - rule: A pena do crime de coação no curso do processo aumenta-se de um terço até a metade se o processo envolver crime contra a dignidade sexual.
  - conditions: processo que envolva crime contra a dignidade sexual
  - period/amount:  de 1/3 (um terço) até a metade
**CP:355** `caput` (crime) [Patrocínio infiel]
  - words: Trair, na qualidade de advogado ou procurador, o dever profissional, prejudicando interesse, cujo patrocínio, em juízo, lhe é confiado:
  - rule: Trair, na qualidade de advogado ou procurador, o dever profissional, prejudicando interesse cujo patrocínio em juízo lhe é confiado, é crime (patrocínio infiel), punido com a pena da linha 'Pena'.
  - conditions: na qualidade de advogado ou procurador | prejudicar interesse cujo patrocínio, em juízo, lhe é confiado
**CP:356** `caput` (crime) [Sonegação de papel ou objeto de valor probatório]
  - words: Inutilizar, total ou parcialmente, ou deixar de restituir autos, documento ou objeto de valor probatório, que recebeu na qualidade de advogado ou procurador:
  - rule: Inutilizar, total ou parcialmente, ou deixar de restituir autos, documento ou objeto de valor probatório que recebeu na qualidade de advogado ou procurador é crime (sonegação de papel ou objeto de valor probatório), punido com a pena da linha 'Pena'.
  - conditions: bem recebido na qualidade de advogado ou procurador
**CP:359** `caput` (crime) [Desobediência a decisão judicial sobre perda ou suspensão de direito]
  - words: Exercer função, atividade, direito, autoridade ou múnus, de que foi suspenso ou privado por decisão judicial:
  - rule: Exercer função, atividade, direito, autoridade ou múnus de que foi suspenso ou privado por decisão judicial é crime (desobediência a decisão judicial sobre perda ou suspensão de direito), punido com a pena da linha 'Pena'.
  - conditions: exercício de função, atividade, direito, autoridade ou múnus de que foi suspenso ou privado por decisão judicial
**CP:359-C** `caput` (crime) [Assunção de obrigação no último ano do mandato ou legislatura]
  - words: Ordenar ou autorizar a assunção de obrigação, nos dois últimos quadrimestres do último ano do mandato ou legislatura, cuja despesa não possa ser paga no mesmo exercício financeiro ou, caso reste parcela a ser paga no exercício seguinte, que não tenha contrapartida suficiente de disponibilidade de caixa:
  - rule: Ordenar ou autorizar a assunção de obrigação, nos dois últimos quadrimestres do último ano do mandato ou legislatura, cuja despesa não possa ser paga no mesmo exercício financeiro, ou que, havendo parcela para o exercício seguinte, não tenha contrapartida suficiente de disponibilidade de caixa, é crime, punido com a pena da linha 'Pena'.
  - conditions: despesa que não possa ser paga no mesmo exercício financeiro | parcela para o exercício seguinte sem contrapartida suficiente de disponibilidade de caixa
  - period/amount: nos dois últimos quadrimestres do último ano do mandato ou legislatura
**CP:359-E** `caput` (crime) [Prestação de garantia graciosa]
  - words: Prestar garantia em operação de crédito sem que tenha sido constituída contragarantia em valor igual ou superior ao valor da garantia prestada, na forma da lei:
  - rule: Prestar garantia em operação de crédito sem que tenha sido constituída contragarantia, em valor igual ou superior ao da garantia prestada, na forma da lei, é crime (prestação de garantia graciosa), punido com a pena da linha 'Pena'.
  - conditions: sem contragarantia constituída, na forma da lei, em valor igual ou superior ao valor da garantia prestada
**CP:359-F** `caput` (crime) [Não cancelamento de restos a pagar]
  - words: Deixar de ordenar, de autorizar ou de promover o cancelamento do montante de restos a pagar inscrito em valor superior ao permitido em lei:
  - rule: Deixar de ordenar, de autorizar ou de promover o cancelamento de restos a pagar inscritos em valor superior ao permitido em lei é crime (não cancelamento de restos a pagar), punido com a pena da linha 'Pena'.
  - conditions: restos a pagar inscritos em valor superior ao permitido em lei
**CP:359-J** `caput` (crime) [Atentado à integridade nacional]
  - words: Praticar violência ou grave ameaça com a finalidade de desmembrar parte do território nacional para constituir país independente:
  - rule: Praticar violência ou grave ameaça com a finalidade de desmembrar parte do território nacional para constituir país independente é crime (atentado à integridade nacional), punido com a pena da linha 'Pena'.
  - conditions: com a finalidade de desmembrar parte do território nacional para constituir país independente
**CP:359-K** `p1` (crime)
  - words: Incorre na mesma pena quem presta auxílio a espião, conhecendo essa circunstância, para subtraí-lo à ação da autoridade pública.
  - rule: Incorre na mesma pena quem presta auxílio a espião, conhecendo essa circunstância, para subtraí-lo à ação da autoridade pública.
  - conditions: conhecimento de que o auxiliado é espião | auxílio para subtraí-lo à ação da autoridade pública
**CP:359-K** `p4` (exemption)
  - words: Não constitui crime a comunicação, a entrega ou a publicação de informações ou de documentos com o fim de expor a prática de crime ou a violação de direitos humanos.
  - rule: Não constitui crime a comunicação, a entrega ou a publicação de informações ou de documentos com o fim de expor a prática de crime ou a violação de direitos humanos.
  - conditions: com o fim de expor a prática de crime ou a violação de direitos humanos
**CP:359-T** `caput` (exemption)
  - words: Não constitui crime previsto neste Título a manifestação crítica aos poderes constitucionais nem a atividade jornalística ou a reivindicação de direitos e garantias constitucionais por meio de passeatas, de reuniões, de greves, de aglomerações ou de qualquer outra forma de manifestação política com propósitos sociais.
  - rule: Não constitui crime, neste Título, a manifestação crítica aos poderes constitucionais, nem a atividade jornalística, nem a reivindicação de direitos e garantias constitucionais por meio de manifestação política com propósitos sociais, como passeatas, reuniões, greves ou aglomerações.
  - conditions: manifestação crítica aos poderes constitucionais | atividade jornalística | reivindicação de direitos e garantias constitucionais por meio de manifestação política com propósitos sociais
**CP:360** `caput` (other) [DISPOSIÇÕES FINAIS]
  - words: Ressalvada a legislação especial sobre os crimes contra a existência, a segurança e a integridade do Estado e contra a guarda e o emprego da economia popular, os crimes de imprensa e os de falência, os de responsabilidade do Presidente da República e dos Governadores ou Interventores, e os crimes militares, revogam-se as disposições em contrário.
  - rule: Cláusula revogatória: revogam-se as disposições em contrário, ressalvada a legislação especial sobre crimes contra a existência, a segurança e a integridade do Estado e contra a guarda e o emprego da economia popular, os crimes de imprensa e de falência, os crimes de responsabilidade do Presidente da República e dos Governadores ou Interventores e os crimes militares.
  - exceptions: legislação especial sobre crimes contra a existência, a segurança e a integridade do Estado, e contra a guarda e o emprego da economia popular | crimes de imprensa e os de falência | crimes de responsabilidade do Presidente da República e dos Governadores ou Interventores | crimes militares
**L7492:1** `caput` (definition)
  - words: Considera-se instituição financeira, para efeito desta lei, a pessoa jurídica de direito público ou privado, que tenha como atividade principal ou acessória, cumulativamente ou não, a captação, intermediação ou aplicação de recursos financeiros de terceiros, em moeda nacional ou estrangeira, ou a custódia, emissão, distribuição, negociação, intermediação ou administração de valores mobiliários.
  - rule: Para efeito desta lei, considera-se instituição financeira a pessoa jurídica, de direito público ou privado, que tenha como atividade principal ou acessória, cumulativamente ou não, a captação, intermediação ou aplicação de recursos financeiros de terceiros, em moeda nacional ou estrangeira, ou a custódia, emissão, distribuição, negociação, intermediação ou administração de valores mobiliários.
  - conditions: atividade principal ou acessória, cumulativamente ou não, de captação, intermediação ou aplicação de recursos financeiros de terceiros, em moeda nacional ou estrangeira | ou de custódia, emissão, distribuição, negociação, intermediação ou administração de valores mobiliários
  - scope: para efeito desta lei
**L7492:1** `pu/II` (definition)
  - words: a pessoa natural que exerça quaisquer das atividades referidas neste artigo, ainda que de forma eventual.
  - rule: Equipara-se à instituição financeira a pessoa natural que exerça quaisquer das atividades referidas no art. 1º, ainda que de forma eventual.
  - conditions: exercício de quaisquer das atividades referidas neste artigo | exercício ainda que de forma eventual
  - scope: para efeito desta lei
**L7492:5** `caput` (crime)
  - words: Apropriar-se, quaisquer das pessoas mencionadas no art. 25 desta lei, de dinheiro, título, valor ou qualquer outro bem móvel de que tem a posse, ou desviá-lo em proveito próprio ou alheio:
  - rule: Apropriar-se de dinheiro, título, valor ou outro bem móvel de que tem a posse, ou desviá-lo em proveito próprio ou alheio, é crime quando praticado por pessoa do art. 25, punido com reclusão de dois a seis anos e multa (linha 'Pena').
  - conditions: praticado por pessoa mencionada no art. 25 desta lei | bem móvel de que tem a posse
**L7492:7** `II` (crime)
  - words: sem registro prévio de emissão junto à autoridade competente, em condições divergentes das constantes do registro ou irregularmente registrados;
  - rule: Emitir, oferecer ou negociar, de qualquer modo, títulos ou valores mobiliários sem registro prévio de emissão junto à autoridade competente, em condições divergentes das constantes do registro ou irregularmente registrados, é crime punido com a pena do caput.
  - conditions: sem registro prévio de emissão junto à autoridade competente | ou em condições divergentes das constantes do registro | ou irregularmente registrados
**L7492:7** `IV` (crime)
  - words: sem autorização prévia da autoridade competente, quando legalmente exigida:
  - rule: Emitir, oferecer ou negociar, de qualquer modo, títulos ou valores mobiliários sem autorização prévia da autoridade competente, quando legalmente exigida, é crime punido com a pena do caput.
  - conditions: sem autorização prévia da autoridade competente, quando legalmente exigida
**L7492:11** `caput` (crime)
  - words: Manter ou movimentar recurso ou valor paralelamente à contabilidade exigida pela legislação:
  - rule: Manter ou movimentar recurso ou valor paralelamente à contabilidade exigida pela legislação é crime, punido com reclusão de um a cinco anos e multa (linha 'Pena').
  - conditions: paralelamente à contabilidade exigida pela legislação
**L7492:12** `caput` (crime)
  - words: Deixar, o ex-administrador de instituição financeira, de apresentar, ao interventor, liqüidante, ou síndico, nos prazos e condições estabelecidas em lei as informações, declarações ou documentos de sua responsabilidade:
  - rule: Deixar o ex-administrador de instituição financeira de apresentar ao interventor, liquidante ou síndico, nos prazos e condições estabelecidos em lei, as informações, declarações ou documentos de sua responsabilidade é crime, punido com reclusão de um a quatro anos e multa (linha 'Pena').
  - conditions: prazos e condições estabelecidos em lei
**L7492:13** `caput` (crime)
  - words: Desviar bem alcançado pela indisponibilidade legal resultante de intervenção, liqüidação extrajudicial ou falência de instituição financeira.
  - rule: Desviar bem alcançado pela indisponibilidade legal resultante de intervenção, liquidação extrajudicial ou falência de instituição financeira é crime, punido com reclusão de dois a seis anos e multa (linha 'Pena').
  - conditions: bem alcançado pela indisponibilidade legal resultante de intervenção, liquidação extrajudicial ou falência de instituição financeira
**L7492:17** `caput` (crime)
  - words: Tomar ou receber crédito, na qualidade de qualquer das pessoas mencionadas no art. 25, ou deferir operações de crédito vedadas, observado o disposto no art. 34 da Lei no 4.595, de 31 de dezembro de 1964:
  - rule: Tomar ou receber crédito, na qualidade de pessoa do art. 25, ou deferir operações de crédito vedadas, observado o art. 34 da Lei nº 4.595/1964, é crime, punido com reclusão de dois a seis anos e multa (linha 'Pena').
  - conditions: tomar ou receber crédito na qualidade de pessoa mencionada no art. 25 | ou deferir operações de crédito vedadas | observado o disposto no art. 34 da Lei nº 4.595/1964
**L7492:20** `caput` (crime)
  - words: Aplicar, em finalidade diversa da prevista em lei ou contrato, recursos provenientes de financiamento concedido por instituição financeira oficial ou por instituição credenciada para repassá-lo:
  - rule: Aplicar, em finalidade diversa da prevista em lei ou contrato, recursos de financiamento concedido por instituição financeira oficial ou por instituição credenciada para repassá-lo é crime, punido com reclusão de dois a seis anos e multa (linha 'Pena').
  - conditions: finalidade diversa da prevista em lei ou contrato | financiamento de instituição financeira oficial ou credenciada para repasse
**L7492:25** `p2` (penaltyChange)
  - words: Nos crimes previstos nesta Lei, cometidos em quadrilha ou co-autoria, o co-autor ou partícipe que através de confissão espontânea revelar à autoridade policial ou judicial toda a trama delituosa terá a sua pena reduzida de um a dois terços.
  - rule: Nos crimes desta lei cometidos em quadrilha ou co-autoria, o co-autor ou partícipe que, por confissão espontânea, revelar à autoridade policial ou judicial toda a trama delituosa tem a pena reduzida de um a dois terços.
  - conditions: crime previsto nesta lei | cometido em quadrilha ou co-autoria | confissão espontânea que revele à autoridade policial ou judicial toda a trama delituosa
  - period/amount:  de um a dois terços
**L7492:26** `pu` (procedure)
  - words: Sem prejuízo do disposto no art. 268 do Código de Processo Penal, aprovado pelo Decreto-lei nº 3.689, de 3 de outubro de 1941, será admitida a assistência da Comissão de Valores Mobiliários - CVM, quando o crime tiver sido praticado no âmbito de atividade sujeita à disciplina e à fiscalização dessa Autarquia, e do Banco Central do Brasil quando, fora daquela hipótese, houver sido cometido na órbita de atividade sujeita à sua disciplina e fiscalização.
  - rule: Sem prejuízo do art. 268 do Código de Processo Penal, admite-se a assistência da CVM quando o crime for praticado em atividade por ela disciplinada e fiscalizada, e do Banco Central quando, fora dessa hipótese, for cometido em atividade por ele disciplinada e fiscalizada.
  - conditions: crime praticado no âmbito de atividade sujeita à disciplina e fiscalização da CVM | ou, fora dessa hipótese, no âmbito de atividade sujeita à disciplina e fiscalização do Banco Central
  - exceptions: sem prejuízo do disposto no art. 268 do Código de Processo Penal
**L7492:27** `caput` (procedure)
  - words: Quando a denúncia não for intentada no prazo legal, o ofendido poderá representar ao Procurador-Geral da República, para que este a ofereça, designe outro órgão do Ministério Público para oferecê-la ou determine o arquivamento das peças de informação recebidas.
  - rule: Não intentada a denúncia no prazo legal, o ofendido pode representar ao Procurador-Geral da República, que pode oferecê-la, designar outro órgão do Ministério Público para oferecê-la ou determinar o arquivamento das peças de informação recebidas.
  - conditions: denúncia não intentada no prazo legal
**L7492:30** `caput` (power)
  - words: Sem prejuízo do disposto no art. 312 do Código de Processo Penal, aprovado pelo Decreto-lei nº 3.689, de 3 de outubro de 1941, a prisão preventiva do acusado da prática de crime previsto nesta lei poderá ser decretada em razão da magnitude da lesão causada.
  - rule: A prisão preventiva do acusado da prática de crime desta lei pode ser decretada em razão da magnitude da lesão causada, sem prejuízo do disposto no art. 312 do Código de Processo Penal.
  - conditions: acusado da prática de crime previsto nesta lei | magnitude da lesão causada
  - exceptions: sem prejuízo do disposto no art. 312 do Código de Processo Penal
**L6385:27-E** `caput` (crime) [Exercício Irregular de Cargo, Profissão, Atividade ou Função]
  - words: Exercer, ainda que a título gratuito, no mercado de valores mobiliários, a atividade de administrador de carteira, de assessor de investimento, de auditor independente, de analista de valores mobiliários, de agente fiduciário ou qualquer outro cargo, profissão, atividade ou função, sem estar, para esse fim, autorizado ou registrado na autoridade administrativa competente, quando exigido por lei ou regulamento:
  - rule: Exercer, ainda que a título gratuito, no mercado de valores mobiliários, atividade de administrador de carteira, assessor de investimento, auditor independente, analista de valores mobiliários, agente fiduciário ou outro cargo, profissão, atividade ou função, sem autorização ou registro na autoridade competente, quando exigido por lei ou regulamento, é crime, punido com detenção de seis meses a dois anos e multa (linha 'Pena').
  - conditions: exercício no mercado de valores mobiliários, ainda que a título gratuito | sem estar autorizado ou registrado na autoridade administrativa competente | quando exigido por lei ou regulamento
**L8176:1-A** `caput` (crime)
  - words: Constitui crime contra a ordem econômica adquirir, receber, transportar ou contratar serviço de transporte, conduzir, ocultar, ter em depósito ou contratar serviço de armazenagem, vender, expor à venda, distribuir ou de qualquer forma utilizar ou manter em unidades produtoras, em tanques de armazenamento de bases e terminais terrestres e aquaviários, em dutos, em vagões de ferrovias, em caminhões-tanques, em embarcações ou em aeronaves, no exercício de atividade comercial ou industrial, petróleo e derivados, gás natural e suas frações recuperáveis, álcool etílico hidratado carburante e demais combustíveis fluidos carburantes, inclusive biocombustíveis, e óleos lubrificantes, em proveito próprio ou alheio, que sabe ser produto de crime.
  - rule: Adquirir, receber, transportar ou contratar serviço de transporte, conduzir, ocultar, ter em depósito ou contratar serviço de armazenagem, vender, expor à venda, distribuir ou de qualquer forma utilizar ou manter em unidades produtoras, tanques de armazenamento de bases e terminais terrestres e aquaviários, dutos, vagões de ferrovias, caminhões-tanques, embarcações ou aeronaves, no exercício de atividade comercial ou industrial, petróleo e derivados, gás natural e suas frações recuperáveis, álcool etílico hidratado carburante e demais combustíveis fluidos carburantes, inclusive biocombustíveis, e óleos lubrificantes, em proveito próprio ou alheio, sabendo ser produto de crime, é crime contra a ordem econômica, punido com reclusão de três a oito anos e multa (linha 'Pena').
  - conditions: no exercício de atividade comercial ou industrial | em proveito próprio ou alheio | sabendo ser produto de crime
**L8176:1-C** `caput` (effect)
  - words: Nos crimes previstos nos arts. 1º-A e 1º-B desta Lei, a condenação terá como efeito a perda do cargo, da função ou do emprego público, com a inabilitação para o seu exercício pelo dobro do prazo da pena aplicada.
  - rule: Nos crimes dos arts. 1º-A e 1º-B, a condenação tem como efeito a perda do cargo, da função ou do emprego público, com inabilitação para o seu exercício pelo dobro do prazo da pena aplicada.
  - conditions: crimes dos arts. 1º-A e 1º-B | cargo, função ou emprego público
  - period/amount: inabilitação pelo dobro do prazo da pena aplicada
**L9613:1** `p1` (crime)
  - words: Incorre na mesma pena quem, para ocultar ou dissimular a utilização de bens, direitos ou valores provenientes de infração penal:
  - rule: Quem, para ocultar ou dissimular a utilização de bens, direitos ou valores provenientes de infração penal, pratica uma das condutas dos incisos incorre na mesma pena do caput.
  - conditions: finalidade de ocultar ou dissimular a utilização de bens provenientes de infração penal
**L9613:1** `p1/I` (crime)
  - words: os converte em ativos lícitos;
  - rule: Incorre na mesma pena do caput quem, para ocultar ou dissimular a utilização de bens, direitos ou valores provenientes de infração penal, os converte em ativos lícitos.
  - conditions: finalidade de ocultar ou dissimular a utilização de bens provenientes de infração penal
**L9613:1** `p1/II` (crime)
  - words: os adquire, recebe, troca, negocia, dá ou recebe em garantia, guarda, tem em depósito, movimenta ou transfere;
  - rule: Incorre na mesma pena do caput quem, para ocultar ou dissimular a utilização de bens, direitos ou valores provenientes de infração penal, os adquire, recebe, troca, negocia, dá ou recebe em garantia, guarda, tem em depósito, movimenta ou transfere.
  - conditions: finalidade de ocultar ou dissimular a utilização de bens provenientes de infração penal
**L9613:1** `p1/III` (crime)
  - words: importa ou exporta bens com valores não correspondentes aos verdadeiros.
  - rule: Incorre na mesma pena do caput quem, para ocultar ou dissimular a utilização de bens, direitos ou valores provenientes de infração penal, importa ou exporta bens com valores não correspondentes aos verdadeiros.
  - conditions: finalidade de ocultar ou dissimular a utilização de bens provenientes de infração penal
**L9613:1** `p2/I` (crime)
  - words: utiliza, na atividade econômica ou financeira, bens, direitos ou valores provenientes de infração penal;
  - rule: Incorre, ainda, na mesma pena do caput quem utiliza, na atividade econômica ou financeira, bens, direitos ou valores provenientes de infração penal.
  - conditions: uso na atividade econômica ou financeira
**L9613:1** `p2/II` (crime)
  - words: participa de grupo, associação ou escritório tendo conhecimento de que sua atividade principal ou secundária é dirigida à prática de crimes previstos nesta Lei.
  - rule: Incorre, ainda, na mesma pena do caput quem participa de grupo, associação ou escritório tendo conhecimento de que sua atividade principal ou secundária é dirigida à prática de crimes previstos nesta Lei.
  - conditions: conhecimento de que a atividade do grupo, associação ou escritório é dirigida à prática de crimes desta Lei
**L9613:1** `p5` (penaltyChange)
  - words: A pena poderá ser reduzida de um a dois terços e ser cumprida em regime aberto ou semiaberto, facultando-se ao juiz deixar de aplicá-la ou substituí-la, a qualquer tempo, por pena restritiva de direitos, se o autor, coautor ou partícipe colaborar espontaneamente com as autoridades, prestando esclarecimentos que conduzam à apuração das infrações penais, à identificação dos autores, coautores e partícipes, ou à localização dos bens, direitos ou valores objeto do crime.
  - rule: A pena pode ser reduzida de um a dois terços e cumprida em regime aberto ou semiaberto; o juiz pode também substituí-la, a qualquer tempo, por pena restritiva de direitos, se o autor, coautor ou partícipe colaborar espontaneamente com as autoridades.
  - conditions: colaboração espontânea com as autoridades | esclarecimentos que conduzam à apuração das infrações, à identificação dos autores, coautores e partícipes ou à localização dos bens, direitos ou valores objeto do crime
  - period/amount: a qualquer tempo (para a substituição por pena restritiva de direitos) de um a dois terços
**L9613:1** `p5` (extinction)
  - words: A pena poderá ser reduzida de um a dois terços e ser cumprida em regime aberto ou semiaberto, facultando-se ao juiz deixar de aplicá-la ou substituí-la, a qualquer tempo, por pena restritiva de direitos, se o autor, coautor ou partícipe colaborar espontaneamente com as autoridades, prestando esclarecimentos que conduzam à apuração das infrações penais, à identificação dos autores, coautores e partícipes, ou à localização dos bens, direitos ou valores objeto do crime.
  - rule: O juiz pode deixar de aplicar a pena ao autor, coautor ou partícipe que colabora espontaneamente com as autoridades, nos termos do parágrafo.
  - conditions: colaboração espontânea com as autoridades que conduza à apuração, identificação ou localização de bens
**L9613:2** `III/a` (power)
  - words: quando praticados contra o sistema financeiro e a ordem econômico-financeira, ou em detrimento de bens, serviços ou interesses da União, ou de suas entidades autárquicas ou empresas públicas;
  - rule: A Justiça Federal é competente para os crimes desta Lei praticados contra o sistema financeiro e a ordem econômico-financeira, ou em detrimento de bens, serviços ou interesses da União, de suas entidades autárquicas ou empresas públicas.
  - conditions: crimes praticados contra o sistema financeiro e a ordem econômico-financeira | ou em detrimento de bens, serviços ou interesses da União ou de suas entidades autárquicas ou empresas públicas
**L9613:2** `p1` (effect)
  - words: A denúncia será instruída com indícios suficientes da existência da infração penal antecedente, sendo puníveis os fatos previstos nesta Lei, ainda que desconhecido ou isento de pena o autor, ou extinta a punibilidade da infração penal antecedente.
  - rule: Os fatos desta Lei são puníveis ainda que o autor da infração penal antecedente seja desconhecido ou isento de pena, ou que a punibilidade da antecedente esteja extinta.
  - conditions: autor da infração antecedente desconhecido ou isento de pena | ou punibilidade da infração antecedente extinta
**L9613:4** `p2` (duty)
  - words: O juiz determinará a liberação total ou parcial dos bens, direitos e valores quando comprovada a licitude de sua origem, mantendo-se a constrição dos bens, direitos e valores necessários e suficientes à reparação dos danos e ao pagamento de prestações pecuniárias, multas e custas decorrentes da infração penal.
  - rule: O juiz determina a liberação total ou parcial dos bens, direitos e valores quando comprovada a licitude de sua origem, mantendo a constrição dos bens necessários e suficientes à reparação dos danos e ao pagamento de prestações pecuniárias, multas e custas.
  - conditions: licitude de sua origem comprovada
  - exceptions: constrição mantida sobre os bens necessários e suficientes à reparação dos danos e ao pagamento de prestações pecuniárias, multas e custas decorrentes da infração penal
**L9613:4-A** `p5/II` (effect)
  - words: em caso de sentença absolutória extintiva de punibilidade, colocado à disposição do réu pela instituição financeira, acrescido da remuneração da conta judicial.
  - rule: Em caso de sentença absolutória extintiva de punibilidade, o valor depositado é colocado à disposição do réu pela instituição financeira, acrescido da remuneração da conta judicial.
  - conditions: sentença absolutória extintiva de punibilidade
**L9613:4-A** `p8` (procedure)
  - words: Feito o depósito a que se refere o § 4o deste artigo, os autos da alienação serão apensados aos do processo principal.
  - rule: Feito o depósito do § 4º, os autos da alienação são apensados aos do processo principal.
  - conditions: depósito do § 4º feito
**L9613:7** `II` (effect)
  - words: a interdição do exercício de cargo ou função pública de qualquer natureza e de diretor, de membro de conselho de administração ou de gerência das pessoas jurídicas referidas no art. 9º, pelo dobro do tempo da pena privativa de liberdade aplicada.
  - rule: Além dos efeitos do Código Penal, é efeito da condenação a interdição do exercício de cargo ou função pública de qualquer natureza e de diretor, membro de conselho de administração ou gerente das pessoas jurídicas do art. 9º, pelo dobro do tempo da pena privativa de liberdade aplicada.
  - conditions: pessoas jurídicas referidas no art. 9º
  - period/amount:  pelo dobro do tempo da pena privativa de liberdade aplicada
**L9613:8** `caput` (duty)
  - words: O juiz determinará, na hipótese de existência de tratado ou convenção internacional e por solicitação de autoridade estrangeira competente, medidas assecuratórias sobre bens, direitos ou valores oriundos de crimes descritos no art. 1o praticados no estrangeiro.
  - rule: Havendo tratado ou convenção internacional e solicitação de autoridade estrangeira competente, o juiz determina medidas assecuratórias sobre bens, direitos ou valores oriundos de crimes do art. 1º praticados no estrangeiro.
  - conditions: existência de tratado ou convenção internacional | solicitação de autoridade estrangeira competente
**L9613:8** `p1` (procedure)
  - words: Aplica-se o disposto neste artigo, independentemente de tratado ou convenção internacional, quando o governo do país da autoridade solicitante prometer reciprocidade ao Brasil.
  - rule: O disposto no art. 8º aplica-se, sem tratado ou convenção, quando o governo do país da autoridade solicitante prometer reciprocidade ao Brasil.
  - conditions: promessa de reciprocidade pelo governo do país da autoridade solicitante
**L9613:8** `p2` (effect)
  - words: Na falta de tratado ou convenção, os bens, direitos ou valores privados sujeitos a medidas assecuratórias por solicitação de autoridade estrangeira competente ou os recursos provenientes da sua alienação serão repartidos entre o Estado requerente e o Brasil, na proporção de metade, ressalvado o direito do lesado ou de terceiro de boa-fé.
  - rule: Na falta de tratado ou convenção, os bens privados sujeitos a medidas assecuratórias por solicitação estrangeira, ou os recursos da sua alienação, são repartidos entre o Estado requerente e o Brasil, na proporção de metade.
  - conditions: falta de tratado ou convenção | bens privados sujeitos a medidas assecuratórias por solicitação de autoridade estrangeira
  - exceptions: direito do lesado ou de terceiro de boa-fé
  - period/amount:  na proporção de metade
**L9613:9** `caput` (definition)
  - words: Sujeitam-se às obrigações referidas nos arts. 10 e 11 as pessoas físicas e jurídicas que tenham, em caráter permanente ou eventual, como atividade principal ou acessória, cumulativamente ou não:
  - rule: Sujeitam-se às obrigações dos arts. 10 e 11 as pessoas físicas e jurídicas que tenham, em caráter permanente ou eventual, como atividade principal ou acessória, cumulativamente ou não, as atividades dos incisos I a III.
  - conditions: caráter permanente ou eventual | atividade principal ou acessória, cumulativamente ou não
  - scope: para as obrigações dos arts. 10 e 11
**L9613:10** `I` (duty)
  - words: identificarão seus clientes e manterão cadastro atualizado, nos termos de instruções emanadas das autoridades competentes;
  - rule: As pessoas do art. 9º devem identificar seus clientes e manter cadastro atualizado, nos termos de instruções emanadas das autoridades competentes.
  - conditions: nos termos de instruções emanadas das autoridades competentes
**L9613:10** `II` (duty)
  - words: manterão registro de toda transação em moeda nacional ou estrangeira, títulos e valores mobiliários, títulos de crédito, metais, ativos virtuais, ou qualquer ativo passível de ser convertido em dinheiro, que ultrapassar limite fixado pela autoridade competente e nos termos de instruções por esta expedidas;
  - rule: As pessoas do art. 9º devem manter registro de toda transação em moeda, títulos e valores mobiliários, títulos de crédito, metais, ativos virtuais ou qualquer ativo passível de conversão em dinheiro que ultrapasse o limite fixado pela autoridade competente, nos termos das instruções desta.
  - conditions: transação que ultrapasse limite fixado pela autoridade competente
**L9613:10** `p3` (duty)
  - words: O registro referido no inciso II deste artigo será efetuado também quando a pessoa física ou jurídica, seus entes ligados, houver realizado, em um mesmo mês-calendário, operações com uma mesma pessoa, conglomerado ou grupo que, em seu conjunto, ultrapassem o limite fixado pela autoridade competente.
  - rule: O registro do inciso II também deve ser feito quando a pessoa, seus entes ligados, realizar, em um mesmo mês-calendário, operações com uma mesma pessoa, conglomerado ou grupo que, em conjunto, ultrapassem o limite fixado pela autoridade competente.
  - conditions: operações com uma mesma pessoa, conglomerado ou grupo no mesmo mês-calendário | operações que, em conjunto, ultrapassem o limite fixado pela autoridade competente
  - period/amount: em um mesmo mês-calendário
**L9613:11** `I` (duty)
  - words: dispensarão especial atenção às operações que, nos termos de instruções emanadas das autoridades competentes, possam constituir-se em sérios indícios dos crimes previstos nesta Lei, ou com eles relacionar-se;
  - rule: As pessoas do art. 9º devem dispensar especial atenção às operações que, nos termos de instruções das autoridades competentes, possam constituir sérios indícios dos crimes desta Lei, ou com eles relacionar-se.
  - conditions: operações que possam constituir sérios indícios dos crimes desta Lei ou com eles relacionar-se | nos termos de instruções das autoridades competentes
**L9613:12** `caput` (penaltyChange)
  - words: Às pessoas referidas no art. 9º, bem como aos administradores das pessoas jurídicas, que deixem de cumprir as obrigações previstas nos arts. 10 e 11 serão aplicadas, cumulativamente ou não, pelas autoridades competentes, as seguintes sanções:
  - rule: Às pessoas do art. 9º e aos administradores das pessoas jurídicas que deixem de cumprir as obrigações dos arts. 10 e 11 são aplicadas, pelas autoridades competentes, cumulativamente ou não, as sanções administrativas dos incisos I a IV.
  - conditions: deixem de cumprir as obrigações dos arts. 10 e 11
**L9613:12** `I` (penaltyChange)
  - words: advertência;
  - rule: Advertência é sanção administrativa aplicável às pessoas do art. 9º e aos administradores que deixem de cumprir os arts. 10 e 11.
  - conditions: deixem de cumprir as obrigações dos arts. 10 e 11
**L9613:12** `II` (penaltyChange)
  - words: multa pecuniária variável não superior:
  - rule: Multa pecuniária variável, não superior ao dobro do valor da operação (alínea a), ao dobro do lucro real obtido ou presumível (alínea b) ou a R$ 20.000.000,00 (alínea c), é sanção administrativa aplicável às pessoas do art. 9º e aos administradores que deixem de cumprir os arts. 10 e 11.
  - conditions: deixem de cumprir as obrigações dos arts. 10 e 11
  - period/amount:  não superior ao dobro do valor da operação, ao dobro do lucro real obtido ou presumível, ou a R$ 20.000.000,00 (vinte milhões de reais)
**L9613:12** `II/a` (penaltyChange)
  - words: ao dobro do valor da operação;
  - rule: Multa pecuniária variável, não superior ao dobro do valor da operação, é sanção administrativa aplicável às pessoas do art. 9º e aos administradores que deixem de cumprir os arts. 10 e 11.
  - conditions: deixem de cumprir as obrigações dos arts. 10 e 11
  - period/amount:  ao dobro do valor da operação
**L9613:12** `II/b` (penaltyChange)
  - words: ao dobro do lucro real obtido ou que presumivelmente seria obtido pela realização da operação; ou
  - rule: Multa pecuniária variável, não superior ao dobro do lucro real obtido ou que presumivelmente seria obtido pela operação, é sanção administrativa aplicável às pessoas do art. 9º e aos administradores que deixem de cumprir os arts. 10 e 11.
  - conditions: deixem de cumprir as obrigações dos arts. 10 e 11
  - period/amount:  ao dobro do lucro real obtido ou que presumivelmente seria obtido pela operação
**L9613:12** `II/c` (penaltyChange)
  - words: ao valor de R$ 20.000.000,00 (vinte milhões de reais);
  - rule: Multa pecuniária variável, não superior a R$ 20.000.000,00 (vinte milhões de reais), é sanção administrativa aplicável às pessoas do art. 9º e aos administradores que deixem de cumprir os arts. 10 e 11.
  - conditions: deixem de cumprir as obrigações dos arts. 10 e 11
  - period/amount:  R$ 20.000.000,00 (vinte milhões de reais)
**L9613:12** `III` (penaltyChange)
  - words: inabilitação temporária, pelo prazo de até dez anos, para o exercício do cargo de administrador das pessoas jurídicas referidas no art. 9º;
  - rule: Inabilitação temporária, por até dez anos, para o exercício do cargo de administrador das pessoas jurídicas do art. 9º é sanção administrativa aplicável às pessoas do art. 9º e aos administradores que deixem de cumprir os arts. 10 e 11.
  - conditions: deixem de cumprir as obrigações dos arts. 10 e 11
  - period/amount: pelo prazo de até dez anos
**L9613:12** `IV` (penaltyChange)
  - words: cassação ou suspensão da autorização para o exercício de atividade, operação ou funcionamento.
  - rule: Cassação ou suspensão da autorização para o exercício de atividade, operação ou funcionamento é sanção administrativa aplicável às pessoas do art. 9º e aos administradores que deixem de cumprir os arts. 10 e 11.
  - conditions: deixem de cumprir as obrigações dos arts. 10 e 11
**L9613:12** `p1` (penaltyChange)
  - words: A pena de advertência será aplicada por irregularidade no cumprimento das instruções referidas nos incisos I e II do art. 10.
  - rule: A advertência é aplicada por irregularidade no cumprimento das instruções referidas nos incisos I e II do art. 10.
  - conditions: irregularidade no cumprimento das instruções referidas nos incisos I e II do art. 10
**L9613:12** `p2/I` (penaltyChange)
  - words: deixarem de sanar as irregularidades objeto de advertência, no prazo assinalado pela autoridade competente;
  - rule: A multa é aplicada quando as pessoas do art. 9º deixem de sanar, no prazo assinalado pela autoridade competente, as irregularidades objeto de advertência.
  - conditions: irregularidades objeto de advertência não sanadas
  - period/amount: no prazo assinalado pela autoridade competente
**L9613:14** `caput` (power)
  - words: É criado, no âmbito do Ministério da Fazenda, o Conselho de Controle de Atividades Financeiras - COAF, com a finalidade de disciplinar, aplicar penas administrativas, receber, examinar e identificar as ocorrências suspeitas de atividades ilícitas previstas nesta Lei, sem prejuízo da competência de outros órgãos e entidades.
  - rule: Cria-se o COAF, no âmbito do Ministério da Fazenda, com competência para disciplinar, aplicar penas administrativas, receber, examinar e identificar as ocorrências suspeitas de atividades ilícitas desta Lei, sem prejuízo da competência de outros órgãos e entidades.
  - exceptions: sem prejuízo da competência de outros órgãos e entidades
**L9613:14** `p1` (power)
  - words: As instruções referidas no art. 10 destinadas às pessoas mencionadas no art. 9º, para as quais não exista órgão próprio fiscalizador ou regulador, serão expedidas pelo COAF, competindo-lhe, para esses casos, a definição das pessoas abrangidas e a aplicação das sanções enumeradas no art. 12.
  - rule: O COAF expede as instruções do art. 10 para as pessoas do art. 9º que não tenham órgão próprio fiscalizador ou regulador, define essas pessoas e aplica-lhes as sanções do art. 12.
  - conditions: pessoas do art. 9º sem órgão próprio fiscalizador ou regulador
**L9613:14** `p3` (power)
  - words: O COAF poderá requerer aos órgãos da Administração Pública as informações cadastrais bancárias e financeiras de pessoas envolvidas em atividades suspeitas.
  - rule: O COAF pode requerer aos órgãos da Administração Pública as informações cadastrais bancárias e financeiras de pessoas envolvidas em atividades suspeitas.
  - conditions: pessoas envolvidas em atividades suspeitas
**L8137:1** `pu` (crime)
  - words: A falta de atendimento da exigência da autoridade, no prazo de 10 (dez) dias, que poderá ser convertido em horas em razão da maior ou menor complexidade da matéria ou da dificuldade quanto ao atendimento da exigência, caracteriza a infração prevista no inciso V.
  - rule: Deixar de atender, no prazo de 10 dias, à exigência da autoridade caracteriza a infração do inciso V (nota fiscal).
  - conditions: falta de atendimento da exigência da autoridade no prazo de 10 dias
  - period/amount: 10 dias
**L8137:1** `pu` (permission)
  - words: A falta de atendimento da exigência da autoridade, no prazo de 10 (dez) dias, que poderá ser convertido em horas em razão da maior ou menor complexidade da matéria ou da dificuldade quanto ao atendimento da exigência, caracteriza a infração prevista no inciso V.
  - rule: O prazo de dez dias para atender à exigência da autoridade pode ser convertido em horas, conforme a maior ou menor complexidade da matéria ou a dificuldade de atendimento.
  - conditions: complexidade da matéria ou dificuldade de atendimento
  - period/amount: 10 dias, convertíveis em horas
**L8137:7** `pu` (penaltyChange)
  - words: Nas hipóteses dos incisos II, III e IX pune-se a modalidade culposa, reduzindo-se a pena e a detenção de 1/3 (um terço) ou a de multa à quinta parte.
  - rule: Na modalidade culposa dos incisos II, III e IX, a pena de detenção é reduzida de um terço, ou a de multa à quinta parte.
  - conditions: modalidade culposa nas hipóteses dos incisos II, III e IX
  - period/amount:  detenção reduzida de 1/3 (um terço); multa reduzida à quinta parte
**L8137:8** `caput` (penaltyChange)
  - words: Nos crimes definidos nos arts. 1° a 3° desta lei, a pena de multa será fixada entre 10 (dez) e 360 (trezentos e sessenta) dias-multa, conforme seja necessário e suficiente para reprovação e prevenção do crime.
  - rule: Nos crimes dos arts. 1º a 3º, a pena de multa é fixada entre 10 e 360 dias-multa, conforme necessário e suficiente para reprovação e prevenção do crime.
  - conditions: crimes definidos nos arts. 1º a 3º
  - period/amount:  10 a 360 dias-multa
**L8137:10** `caput` (penaltyChange)
  - words: Caso o juiz, considerado o ganho ilícito e a situação econômica do réu, verifique a insuficiência ou excessiva onerosidade das penas pecuniárias previstas nesta lei, poderá diminuí-las até a décima parte ou elevá-las ao décuplo.
  - rule: Considerados o ganho ilícito e a situação econômica do réu, o juiz pode diminuir as penas pecuniárias desta lei até a décima parte, ou elevá-las ao décuplo, quando insuficientes ou excessivamente onerosas.
  - conditions: insuficiência ou excessiva onerosidade das penas pecuniárias | ganho ilícito e situação econômica do réu considerados
  - period/amount:  até a décima parte, ou ao décuplo
**L8137:12** `I` (penaltyChange)
  - words: ocasionar grave dano à coletividade;
  - rule: Ocasionar grave dano à coletividade é circunstância que pode agravar de um terço até a metade as penas dos arts. 1º, 2º e 4º a 7º.
  - conditions: grave dano à coletividade
  - period/amount:  de 1/3 até a metade
**L8137:12** `IV` (penaltyChange)
  - words: ser o crime relacionado a bens alcançados pelas imunidades tributárias dispostas no inciso VI do caput do art. 150 da Constituição Federal.
  - rule: Ser o crime relacionado a bens alcançados pelas imunidades tributárias do art. 150, VI, da Constituição Federal é circunstância que pode agravar de um terço até a metade as penas dos arts. 1º, 2º e 4º a 7º.
  - conditions: crime relacionado a bens alcançados pelas imunidades tributárias
  - period/amount:  de 1/3 até a metade
**L8137:16** `pu` (penaltyChange)
  - words: Nos crimes previstos nesta Lei, cometidos em quadrilha ou co-autoria, o co-autor ou partícipe que através de confissão espontânea revelar à autoridade policial ou judicial toda a trama delituosa terá a sua pena reduzida de um a dois terços.
  - rule: Nos crimes desta lei cometidos em quadrilha ou co-autoria, o co-autor ou partícipe que, por confissão espontânea, revela à autoridade toda a trama delituosa tem a pena reduzida de um a dois terços.
  - conditions: crime desta lei cometido em quadrilha ou co-autoria | confissão espontânea que revela à autoridade policial ou judicial toda a trama delituosa
  - period/amount:  reduzida de um a dois terços
**L1521:2** `IV` (crime)
  - words: negar ou deixar o fornecedor de serviços essenciais de entregar ao freguês a nota relativa à prestação de serviço, desde que a importância exceda de quinze cruzeiros, e com a indicação do preço, do nome e endereço do estabelecimento, do nome da firma ou responsável, da data e local da transação e do nome e residência do freguês;
  - rule: Negar ou deixar o fornecedor de serviços essenciais de entregar ao freguês a nota relativa à prestação de serviço, quando a importância exceder de quinze cruzeiros, com a indicação do preço, do nome e endereço do estabelecimento, do nome da firma ou responsável, da data e local da transação e do nome e residência do freguês, é crime contra a economia popular, punido com a pena da linha Pena deste artigo.
  - conditions: serviço essencial | importância da nota superior a quinze cruzeiros | nota com preço, nome e endereço do estabelecimento, firma ou responsável, data e local da transação e nome e residência do freguês
  - period/amount:  acima de quinze cruzeiros
**L1521:2** `VII` (crime)
  - words: negar ou deixar o vendedor de fornecer nota ou caderno de venda de gêneros de primeira necessidade, seja à vista ou a prazo, e cuja importância exceda de dez cruzeiros, ou de especificar na nota ou caderno - que serão isentos de selo - o preço da mercadoria vendida, o nome e o endereço do estabelecimento, a firma ou o responsável, a data e local da transação e o nome e residência do freguês;
  - rule: Negar ou deixar o vendedor de fornecer nota ou caderno de venda de gêneros de primeira necessidade, à vista ou a prazo, quando a importância exceder de dez cruzeiros, é crime contra a economia popular, punido com a pena da linha Pena deste artigo.
  - conditions: gêneros de primeira necessidade | importância superior a dez cruzeiros
  - period/amount:  acima de dez cruzeiros
**L1521:3** `X` (crime)
  - words: fraudar de qualquer modo escriturações, lançamentos, registros, relatórios, pareceres e outras informações devidas a sócios de sociedades civis ou comerciais, em que o capital seja fracionado em ações ou quotas de valor nominativo igual ou inferior a um mil cruzeiros com o fim de sonegar lucros, dividendos, percentagens, rateios ou bonificações, ou de desfalcar ou de desviar fundos de reserva ou reservas técnicas.
  - rule: Fraudar de qualquer modo escriturações, lançamentos, registros, relatórios, pareceres e outras informações devidas a sócios de sociedades civis ou comerciais cujo capital seja fracionado em ações ou quotas de valor nominativo igual ou inferior a um mil cruzeiros, com o fim de sonegar lucros, dividendos, percentagens, rateios ou bonificações, ou de desfalcar ou desviar fundos de reserva ou reservas técnicas, é crime contra a economia popular, punido com a pena da linha Pena deste artigo.
  - conditions: capital fracionado em ações ou quotas de valor nominativo igual ou inferior a um mil cruzeiros
**L1521:4** `b` (crime)
  - words: obter, ou estipular, em qualquer contrato, abusando da premente necessidade, inexperiência ou leviandade de outra parte, lucro patrimonial que exceda o quinto do valor corrente ou justo da prestação feita ou prometida.
  - rule: Obter ou estipular, em qualquer contrato, lucro patrimonial que exceda um quinto do valor corrente ou justo da prestação, abusando da premente necessidade, inexperiência ou leviandade da outra parte, é usura, crime contra a economia popular punido com a pena da linha Pena deste artigo.
  - conditions: abuso da premente necessidade, inexperiência ou leviandade da outra parte
  - period/amount:  lucro que exceda um quinto (1/5) do valor corrente ou justo
**L1521:4** `p2/IV/a` (penaltyChange)
  - words: por militar, funcionário público, ministro de culto religioso; por pessoa cuja condição econômico-social seja manifestamente superior à da vítima;
  - rule: O crime de usura é agravado quando cometido por militar, funcionário público ou ministro de culto religioso, ou por pessoa de condição econômico-social manifestamente superior à da vítima.
  - conditions: agente militar, funcionário público ou ministro de culto religioso | agente de condição econômico-social manifestamente superior à da vítima
**L1521:4** `p2/IV/b` (penaltyChange)
  - words: em detrimento de operário ou de agricultor; de menor de 18 (dezoito) anos ou de deficiente mental, interditado ou não.
  - rule: O crime de usura é agravado quando cometido em detrimento de operário ou agricultor, de menor de 18 anos ou de deficiente mental, interditado ou não.
  - conditions: vítima operário ou agricultor | vítima menor de 18 anos ou deficiente mental, interditado ou não
**L1521:6** `caput` (penaltyChange)
  - words: Verificado qualquer crime contra a economia popular ou contra a saúde pública ( Capítulo III do Título VIII do Código Penal ) e atendendo à gravidade do fato, sua repercussão e efeitos, o juiz, na sentença, declarará a interdição de direito, determinada no art. 69, IV, do Código Penal, de 6 (seis) meses a 1 (um) ano, assim como, mediante representação da autoridade policial, poderá decretar, dentro de 48 (quarenta e oito) horas, a suspensão provisória, pelo prazo de 15 (quinze) dias, do exercício da profissão ou atividade do infrator.
  - rule: Verificado crime contra a economia popular ou contra a saúde pública (Capítulo III do Título VIII do Código Penal), o juiz, atendendo à gravidade do fato, sua repercussão e efeitos, declara na sentença a interdição de direito do art. 69, IV, do Código Penal, de seis meses a um ano. (Na numeração de 1940, o art. 69, IV, era a incapacidade temporária para profissão ou atividade que dependa de habilitação especial, licença ou autorização do poder público, hoje art. 47, II; o art. 69 atual trata do concurso material e não tem incisos.)
  - conditions: crime contra a economia popular ou contra a saúde pública | gravidade do fato, repercussão e efeitos
  - period/amount:  de 6 meses a 1 ano
**L1521:6** `caput` (power)
  - words: Verificado qualquer crime contra a economia popular ou contra a saúde pública ( Capítulo III do Título VIII do Código Penal ) e atendendo à gravidade do fato, sua repercussão e efeitos, o juiz, na sentença, declarará a interdição de direito, determinada no art. 69, IV, do Código Penal, de 6 (seis) meses a 1 (um) ano, assim como, mediante representação da autoridade policial, poderá decretar, dentro de 48 (quarenta e oito) horas, a suspensão provisória, pelo prazo de 15 (quinze) dias, do exercício da profissão ou atividade do infrator.
  - rule: Mediante representação da autoridade policial, o juiz pode decretar, em 48 horas, a suspensão provisória do exercício da profissão ou atividade do infrator, por 15 dias.
  - conditions: representação da autoridade policial
  - period/amount: decretada em 48 horas; suspensão de 15 dias 15 dias
**L1521:11** `caput` (procedure)
  - words: No Distrito Federal, o processo das infrações penais relativas à economia popular caberá, indistintamente, a todas as varas criminais com exceção das 1ª e 20ª, observadas as disposições quanto aos crimes da competência do júri de que trata o art. 12.
  - rule: No Distrito Federal, o processo das infrações relativas à economia popular cabe, indistintamente, a todas as varas criminais, exceto a 1ª e a 20ª, observada a competência do júri.
  - exceptions: com exceção das 1ª e 20ª varas criminais | observadas as disposições quanto aos crimes da competência do júri (art. 12)
**L1521:18** `caput` (prohibition)
  - words: Além dos casos de suspeição e impedimento previstos em Lei, não poderá servir jurado da mesma atividade profissional do acusado.
  - rule: Além dos casos de suspeição e impedimento previstos em lei, não pode servir como jurado quem exerce a mesma atividade profissional do acusado.
  - conditions: jurado da mesma atividade profissional do acusado
**L12850:1** `p1` (definition)
  - words: Considera-se organização criminosa a associação de 4 (quatro) ou mais pessoas estruturalmente ordenada e caracterizada pela divisão de tarefas, ainda que informalmente, com objetivo de obter, direta ou indiretamente, vantagem de qualquer natureza, mediante a prática de infrações penais cujas penas máximas sejam superiores a 4 (quatro) anos, ou que sejam de caráter transnacional.
  - rule: Para os fins desta Lei, considera-se organização criminosa a associação de 4 ou mais pessoas, estruturalmente ordenada e com divisão de tarefas, ainda que informal, que visa obter, direta ou indiretamente, vantagem de qualquer natureza mediante infrações penais com penas máximas superiores a 4 anos ou de caráter transnacional.
  - conditions: associação de 4 ou mais pessoas | estruturalmente ordenada e com divisão de tarefas, ainda que informal | objetivo de obter vantagem de qualquer natureza, direta ou indiretamente | infrações com penas máximas superiores a 4 anos ou de caráter transnacional
  - period/amount:  4 (quatro) ou mais pessoas; penas máximas superiores a 4 (quatro) anos
  - scope: para os fins desta Lei
**L12850:2** `p4/I` (penaltyChange)
  - words: se há participação de criança ou adolescente ou se a organização criminosa é destinada ao cometimento dos crimes previstos na Lei nº 8.069, de 13 de julho de 1990 (Estatuto da Criança e do Adolescente);
  - rule: A pena é aumentada de um sexto a dois terços se há participação de criança ou adolescente ou se a organização criminosa é destinada ao cometimento dos crimes do Estatuto da Criança e do Adolescente.
  - conditions: participação de criança ou adolescente | organização destinada ao cometimento dos crimes previstos na Lei nº 8.069/1990
  - period/amount:  de 1/6 (um sexto) a 2/3 (dois terços)
**L12850:2** `p4/V` (penaltyChange)
  - words: se as circunstâncias do fato evidenciarem a transnacionalidade da organização.
  - rule: A pena é aumentada de um sexto a dois terços se as circunstâncias do fato evidenciarem a transnacionalidade da organização.
  - conditions: circunstâncias que evidenciam a transnacionalidade da organização
  - period/amount:  de 1/6 (um sexto) a 2/3 (dois terços)
**L12850:3** `p1` (exemption)
  - words: Havendo necessidade justificada de manter sigilo sobre a capacidade investigatória, poderá ser dispensada licitação para contratação de serviços técnicos especializados, aquisição ou locação de equipamentos destinados à polícia judiciária para o rastreamento e obtenção de provas previstas nos incisos II e V.
  - rule: Havendo necessidade justificada de sigilo sobre a capacidade investigatória, pode ser dispensada licitação para contratação de serviços técnicos especializados e para aquisição ou locação de equipamentos destinados à polícia judiciária, para o rastreamento e a obtenção das provas dos incisos II e V.
  - conditions: necessidade justificada de manter sigilo sobre a capacidade investigatória | provas dos incisos II e V (captação ambiental e interceptação)
**L12850:3** `p2` (exemption)
  - words: No caso do § 1º, fica dispensada a publicação de que trata o parágrafo único do art. 61 da Lei nº 8.666, de 21 de junho de 1993, devendo ser comunicado o órgão de controle interno da realização da contratação.
  - rule: No caso do § 1º, fica dispensada a publicação de que trata o parágrafo único do art. 61 da Lei nº 8.666, de 21 de junho de 1993, para a contratação.
  - conditions: contratação prevista no § 1º
**L12850:3-B** `p4` (permission)
  - words: O acordo de colaboração premiada poderá ser precedido de instrução, quando houver necessidade de identificação ou complementação de seu objeto, dos fatos narrados, sua definição jurídica, relevância, utilidade e interesse público.
  - rule: O acordo de colaboração premiada pode ser precedido de instrução, quando houver necessidade de identificação ou complementação de seu objeto, dos fatos narrados, de sua definição jurídica, relevância, utilidade e interesse público.
  - conditions: necessidade de identificação ou complementação de seu objeto, dos fatos narrados, sua definição jurídica, relevância, utilidade e interesse público
**L12850:4** `III` (extinction)
  - words: a prevenção de infrações penais decorrentes das atividades da organização criminosa;
  - rule: O juiz pode, a requerimento das partes, conceder perdão judicial a quem colaborou efetiva e voluntariamente com a investigação e com o processo criminal, se dessa colaboração advier a prevenção de infrações penais decorrentes das atividades da organização criminosa; basta este ou outro dos resultados dos incisos I a V do caput.
  - conditions: requerimento das partes | colaboração efetiva e voluntária com a investigação e com o processo criminal | da colaboração advém a prevenção de infrações penais decorrentes das atividades da organização criminosa (basta este ou outro dos resultados dos incisos I a V)
**L12850:4** `III` (penaltyChange)
  - words: a prevenção de infrações penais decorrentes das atividades da organização criminosa;
  - rule: O juiz pode, a requerimento das partes, reduzir em até 2/3 (dois terços) a pena privativa de liberdade de quem colaborou efetiva e voluntariamente com a investigação e com o processo criminal, ou substituí-la por restritiva de direitos, se dessa colaboração advier a prevenção de infrações penais decorrentes das atividades da organização criminosa; basta este ou outro dos resultados dos incisos I a V do caput.
  - conditions: requerimento das partes | colaboração efetiva e voluntária com a investigação e com o processo criminal | da colaboração advém a prevenção de infrações penais decorrentes das atividades da organização criminosa (basta este ou outro dos resultados dos incisos I a V)
  - period/amount:  até 2/3 (dois terços)
**L12850:4** `V` (extinction)
  - words: a localização de eventual vítima com a sua integridade física preservada.
  - rule: O juiz pode, a requerimento das partes, conceder perdão judicial a quem colaborou efetiva e voluntariamente com a investigação e com o processo criminal, se dessa colaboração advier a localização de eventual vítima com a sua integridade física preservada; basta este ou outro dos resultados dos incisos I a V do caput.
  - conditions: requerimento das partes | colaboração efetiva e voluntária com a investigação e com o processo criminal | da colaboração advém a localização de eventual vítima com a sua integridade física preservada (basta este ou outro dos resultados dos incisos I a V)
**L12850:4** `V` (penaltyChange)
  - words: a localização de eventual vítima com a sua integridade física preservada.
  - rule: O juiz pode, a requerimento das partes, reduzir em até 2/3 (dois terços) a pena privativa de liberdade de quem colaborou efetiva e voluntariamente com a investigação e com o processo criminal, ou substituí-la por restritiva de direitos, se dessa colaboração advier a localização de eventual vítima com a sua integridade física preservada; basta este ou outro dos resultados dos incisos I a V do caput.
  - conditions: requerimento das partes | colaboração efetiva e voluntária com a investigação e com o processo criminal | da colaboração advém a localização de eventual vítima com a sua integridade física preservada (basta este ou outro dos resultados dos incisos I a V)
  - period/amount:  até 2/3 (dois terços)
**L12850:4** `p4/I` (power)
  - words: não for o líder da organização criminosa;
  - rule: Nas mesmas hipóteses do caput do art. 4º, o Ministério Público pode deixar de oferecer denúncia se a proposta de acordo de colaboração se referir a infração de cuja existência não tenha prévio conhecimento e o colaborador não for o líder da organização criminosa (requisito cumulativo com o do inciso II: ser o primeiro a prestar efetiva colaboração).
  - conditions: hipóteses do caput do art. 4º | infração de cuja existência o Ministério Público não tenha prévio conhecimento | colaborador não é o líder da organização criminosa | cumulativamente, o colaborador é o primeiro a prestar efetiva colaboração (inciso II)
**L12850:4** `p4/II` (power)
  - words: for o primeiro a prestar efetiva colaboração nos termos deste artigo.
  - rule: Nas mesmas hipóteses do caput do art. 4º, o Ministério Público pode deixar de oferecer denúncia se a proposta de acordo de colaboração se referir a infração de cuja existência não tenha prévio conhecimento e o colaborador for o primeiro a prestar efetiva colaboração nos termos do art. 4º (requisito cumulativo com o do inciso I: não ser o líder da organização criminosa).
  - conditions: hipóteses do caput do art. 4º | infração de cuja existência o Ministério Público não tenha prévio conhecimento | colaborador é o primeiro a prestar efetiva colaboração | cumulativamente, o colaborador não é o líder da organização criminosa (inciso I)
**L12850:4** `p7` (duty)
  - words: Realizado o acordo na forma do § 6º deste artigo, serão remetidos ao juiz, para análise, o respectivo termo, as declarações do colaborador e cópia da investigação, devendo o juiz ouvir sigilosamente o colaborador, acompanhado de seu defensor, oportunidade em que analisará os seguintes aspectos na homologação:
  - rule: Realizado o acordo na forma do § 6º, o termo, as declarações do colaborador e a cópia da investigação são remetidos ao juiz, que deve ouvir sigilosamente o colaborador, acompanhado de seu defensor, e analisar os aspectos dos incisos I a IV na homologação.
  - conditions: acordo realizado na forma do § 6º
**L12850:4** `p7-A` (duty)
  - words: O juiz ou o tribunal deve proceder à análise fundamentada do mérito da denúncia, do perdão judicial e das primeiras etapas de aplicação da pena, nos termos do Decreto-Lei nº 2.848, de 7 de dezembro de 1940 (Código Penal) e do Decreto-Lei nº 3.689, de 3 de outubro de 1941 (Código de Processo Penal), antes de conceder os benefícios pactuados, exceto quando o acordo prever o não oferecimento da denúncia na forma dos §§ 4º e 4º-A deste artigo ou já tiver sido proferida sentença.
  - rule: O juiz ou o tribunal deve analisar de forma fundamentada o mérito da denúncia, o perdão judicial e as primeiras etapas de aplicação da pena antes de conceder os benefícios pactuados.
  - exceptions: acordo que prevê o não oferecimento da denúncia nos §§ 4º e 4º-A | sentença já proferida
**L12850:4** `p12` (permission)
  - words: Ainda que beneficiado por perdão judicial ou não denunciado, o colaborador poderá ser ouvido em juízo a requerimento das partes ou por iniciativa da autoridade judicial.
  - rule: Ainda que beneficiado por perdão judicial ou não denunciado, o colaborador pode ser ouvido em juízo a requerimento das partes ou por iniciativa da autoridade judicial.
  - conditions: requerimento das partes ou iniciativa da autoridade judicial
**L12850:9** `caput` (procedure)
  - words: Se a ação controlada envolver transposição de fronteiras, o retardamento da intervenção policial ou administrativa somente poderá ocorrer com a cooperação das autoridades dos países que figurem como provável itinerário ou destino do investigado, de modo a reduzir os riscos de fuga e extravio do produto, objeto, instrumento ou proveito do crime.
  - rule: Se a ação controlada envolver transposição de fronteiras, o retardamento só pode ocorrer com a cooperação das autoridades dos países que figurem como provável itinerário ou destino do investigado, para reduzir os riscos de fuga e extravio do produto, objeto, instrumento ou proveito do crime.
  - conditions: ação controlada envolve transposição de fronteiras | cooperação das autoridades dos países do provável itinerário ou destino
**L12850:10** `p2` (procedure)
  - words: Será admitida a infiltração se houver indícios de infração penal de que trata o art. 1º e se a prova não puder ser produzida por outros meios disponíveis.
  - rule: Admite-se a infiltração se houver indícios de infração penal do art. 1º e se a prova não puder ser produzida por outros meios disponíveis.
  - conditions: indícios de infração penal de que trata o art. 1º | prova não produzível por outros meios disponíveis
**L12850:10** `p3` (procedure)
  - words: A infiltração será autorizada pelo prazo de até 6 (seis) meses, sem prejuízo de eventuais renovações, desde que comprovada sua necessidade.
  - rule: A infiltração é autorizada pelo prazo de até 6 meses, sem prejuízo de eventuais renovações, desde que comprovada sua necessidade.
  - conditions: necessidade comprovada
  - period/amount: até 6 (seis) meses, com renovações
**L12850:10-A** `p3` (procedure)
  - words: Será admitida a infiltração se houver indícios de infração penal de que trata o art. 1º desta Lei e se as provas não puderem ser produzidas por outros meios disponíveis.
  - rule: Admite-se a infiltração virtual se houver indícios de infração penal do art. 1º desta Lei e se as provas não puderem ser produzidas por outros meios disponíveis.
  - conditions: indícios de infração penal de que trata o art. 1º desta Lei | provas não produzíveis por outros meios disponíveis
**L12850:10-A** `p4` (procedure)
  - words: A infiltração será autorizada pelo prazo de até 6 (seis) meses, sem prejuízo de eventuais renovações, mediante ordem judicial fundamentada e desde que o total não exceda a 720 (setecentos e vinte) dias e seja comprovada sua necessidade.
  - rule: A infiltração virtual é autorizada pelo prazo de até 6 meses, com renovações, mediante ordem judicial fundamentada, desde que o total não exceda 720 dias e seja comprovada sua necessidade.
  - conditions: ordem judicial fundamentada | necessidade comprovada
  - period/amount: até 6 (seis) meses, com renovações; total não superior a 720 (setecentos e vinte) dias
**L12850:10-C** `caput` (exemption)
  - words: Não comete crime o policial que oculta a sua identidade para, por meio da internet, colher indícios de autoria e materialidade dos crimes previstos no art. 1º desta Lei.
  - rule: O policial que oculta a sua identidade para, por meio da internet, colher indícios de autoria e materialidade dos crimes do art. 1º não comete crime.
  - conditions: oculta a identidade | por meio da internet | finalidade de colher indícios de autoria e materialidade dos crimes do art. 1º
**L12850:10-C** `pu` (effect)
  - words: O agente policial infiltrado que deixar de observar a estrita finalidade da investigação responderá pelos excessos praticados.
  - rule: O agente policial infiltrado que deixar de observar a estrita finalidade da investigação responde pelos excessos praticados.
  - conditions: deixa de observar a estrita finalidade da investigação
**L12850:11** `pu` (permission)
  - words: Os órgãos de registro e cadastro público poderão incluir nos bancos de dados próprios, mediante procedimento sigiloso e requisição da autoridade judicial, as informações necessárias à efetividade da identidade fictícia criada, nos casos de infiltração de agentes na internet.
  - rule: Os órgãos de registro e cadastro público podem incluir nos bancos de dados próprios, mediante procedimento sigiloso e requisição da autoridade judicial, as informações necessárias à efetividade da identidade fictícia criada, na infiltração de agentes na internet.
  - conditions: procedimento sigiloso | requisição da autoridade judicial | infiltração de agentes na internet
**L12850:13** `caput` (effect)
  - words: O agente que não guardar, em sua atuação, a devida proporcionalidade com a finalidade da investigação, responderá pelos excessos praticados.
  - rule: O agente que, em sua atuação, não guardar a devida proporcionalidade com a finalidade da investigação responde pelos excessos praticados.
  - conditions: falta de proporcionalidade com a finalidade da investigação
**L12850:13** `pu` (extinction)
  - words: Não é punível, no âmbito da infiltração, a prática de crime pelo agente infiltrado no curso da investigação, quando inexigível conduta diversa.
  - rule: No âmbito da infiltração, não é punível a prática de crime pelo agente infiltrado no curso da investigação quando inexigível conduta diversa.
  - conditions: no âmbito da infiltração, no curso da investigação | inexigibilidade de conduta diversa
**L12850:21-A** `p1` (crime)
  - words: Incorre nas penas deste artigo quem pratica as condutas nele previstas contra cônjuge, companheiro, filho ou parente consanguíneo até o terceiro grau, ou por afinidade, das pessoas relacionadas no caput deste artigo.
  - rule: Incorre nas penas do artigo quem pratica as condutas nele previstas contra cônjuge, companheiro, filho ou parente consanguíneo até o terceiro grau, ou por afinidade, das pessoas do caput.
  - conditions: condutas do caput praticadas contra cônjuge, companheiro, filho ou parente até o terceiro grau, ou por afinidade
**L12850:21-B** `p1` (crime)
  - words: Incorre nas penas deste artigo quem pratica as condutas nele previstas contra cônjuge, companheiro, filho ou parente consanguíneo até o terceiro grau, ou por afinidade, das pessoas relacionadas no caput deste artigo.
  - rule: Incorre nas penas do artigo quem pratica as condutas nele previstas contra cônjuge, companheiro, filho ou parente consanguíneo até o terceiro grau, ou por afinidade, das pessoas do caput.
  - conditions: condutas do caput praticadas contra cônjuge, companheiro, filho ou parente até o terceiro grau, ou por afinidade
**L12850:22** `pu` (duty)
  - words: A instrução criminal deverá ser encerrada em prazo razoável, o qual não poderá exceder a 120 (cento e vinte) dias quando o réu estiver preso, prorrogáveis em até igual período, por decisão fundamentada, devidamente motivada pela complexidade da causa ou por fato procrastinatório atribuível ao réu.
  - rule: A instrução criminal deve ser encerrada em prazo razoável, que não pode exceder 120 dias quando o réu estiver preso, prorrogáveis por igual período, por decisão fundamentada, pela complexidade da causa ou por fato procrastinatório atribuível ao réu.
  - conditions: réu preso | decisão fundamentada | complexidade da causa ou fato procrastinatório atribuível ao réu
  - period/amount: 120 (cento e vinte) dias quando o réu estiver preso, prorrogáveis em até igual período
**L12850:23** `caput` (power)
  - words: O sigilo da investigação poderá ser decretado pela autoridade judicial competente, para garantia da celeridade e da eficácia das diligências investigatórias, assegurando-se ao defensor, no interesse do representado, amplo acesso aos elementos de prova que digam respeito ao exercício do direito de defesa, devidamente precedido de autorização judicial, ressalvados os referentes às diligências em andamento.
  - rule: A autoridade judicial competente pode decretar o sigilo da investigação, para garantia da celeridade e da eficácia das diligências investigatórias.
  - conditions: garantia da celeridade e da eficácia das diligências
**L12846:3** `p2` (effect)
  - words: Os dirigentes ou administradores somente serão responsabilizados por atos ilícitos na medida da sua culpabilidade.
  - rule: Dirigentes e administradores só respondem por atos ilícitos na medida de sua culpabilidade.
  - conditions: culpabilidade do dirigente ou administrador
**L12846:5** `III` (definition)
  - words: comprovadamente, utilizar-se de interposta pessoa física ou jurídica para ocultar ou dissimular seus reais interesses ou a identidade dos beneficiários dos atos praticados;
  - rule: Ato lesivo à administração pública (art. 5º): utilizar-se, comprovadamente, de interposta pessoa física ou jurídica para ocultar ou dissimular seus reais interesses ou a identidade dos beneficiários dos atos praticados.
  - conditions: conduta comprovada | fim de ocultar ou dissimular interesses reais ou a identidade dos beneficiários
**L12846:6** `p4` (penaltyChange)
  - words: Na hipótese do inciso I do caput, caso não seja possível utilizar o critério do valor do faturamento bruto da pessoa jurídica, a multa será de R$ 6.000,00 (seis mil reais) a R$ 60.000.000,00 (sessenta milhões de reais).
  - rule: Se não for possível usar o critério do faturamento bruto do inciso I, a multa fica entre R$ 6.000,00 e R$ 60.000.000,00.
  - conditions: impossibilidade de usar o critério do faturamento bruto
  - period/amount:  de R$ 6.000,00 (seis mil reais) a R$ 60.000.000,00 (sessenta milhões de reais)
**L12846:10** `p4` (power)
  - words: O prazo previsto no § 3º poderá ser prorrogado, mediante ato fundamentado da autoridade instauradora.
  - rule: O prazo do § 3º pode ser prorrogado, por ato fundamentado da autoridade instauradora.
  - conditions: mediante ato fundamentado da autoridade instauradora
**L12846:14** `caput` (penaltyChange)
  - words: A personalidade jurídica poderá ser desconsiderada sempre que utilizada com abuso do direito para facilitar, encobrir ou dissimular a prática dos atos ilícitos previstos nesta Lei ou para provocar confusão patrimonial, sendo estendidos todos os efeitos das sanções aplicadas à pessoa jurídica aos seus administradores e sócios com poderes de administração, observados o contraditório e a ampla defesa.
  - rule: Quando desconsiderada a personalidade, estendem-se aos administradores e sócios com poderes de administração todos os efeitos das sanções aplicadas à pessoa jurídica, observados o contraditório e a ampla defesa.
  - conditions: desconsideração da personalidade jurídica
**L12846:17** `caput` (power)
  - words: A administração pública poderá também celebrar acordo de leniência com a pessoa jurídica responsável pela prática de ilícitos previstos na Lei nº 8.666, de 21 de junho de 1993, com vistas à isenção ou atenuação das sanções administrativas estabelecidas em seus arts. 86 a 88.
  - rule: A administração pública também pode celebrar acordo de leniência com a pessoa jurídica responsável por ilícitos da Lei nº 8.666/1993, para isentar ou atenuar as sanções administrativas dos arts. 86 a 88 dessa Lei.
  - conditions: ilícitos previstos na Lei nº 8.666 | isenção ou atenuação das sanções administrativas
**L12846:19** `p1/I` (penaltyChange)
  - words: ter sido a personalidade jurídica utilizada de forma habitual para facilitar ou promover a prática de atos ilícitos; ou
  - rule: A dissolução é determinada quando comprovado que a personalidade jurídica foi utilizada de forma habitual para facilitar ou promover a prática de atos ilícitos.
  - conditions: uso habitual da personalidade jurídica para facilitar ou promover atos ilícitos
**L12846:20** `caput` (power)
  - words: Nas ações ajuizadas pelo Ministério Público, poderão ser aplicadas as sanções previstas no art. 6º, sem prejuízo daquelas previstas neste Capítulo, desde que constatada a omissão das autoridades competentes para promover a responsabilização administrativa.
  - rule: Nas ações ajuizadas pelo Ministério Público podem ser aplicadas as sanções do art. 6º, sem prejuízo das previstas neste Capítulo, quando constatada a omissão das autoridades competentes para promover a responsabilização administrativa.
  - conditions: omissão das autoridades competentes para a responsabilização administrativa
**L12846:22** `p5` (procedure)
  - words: Os registros das sanções e acordos de leniência serão excluídos depois de decorrido o prazo previamente estabelecido no ato sancionador ou do cumprimento integral do acordo de leniência e da reparação do eventual dano causado, mediante solicitação do órgão ou entidade sancionadora.
  - rule: Os registros de sanções e acordos de leniência são excluídos, mediante solicitação do órgão sancionador, depois de decorrido o prazo do ato sancionador ou de cumprido integralmente o acordo e reparado o dano.
  - conditions: mediante solicitação do órgão ou entidade sancionadora
  - period/amount: depois de decorrido o prazo do ato sancionador, ou do cumprimento integral do acordo e da reparação do dano
**L9099:89** `caput` (power)
  - words: Nos crimes em que a pena mínima cominada for igual ou inferior a um ano, abrangidas ou não por esta Lei, o Ministério Público, ao oferecer a denúncia, poderá propor a suspensão do processo, por dois a quatro anos, desde que o acusado não esteja sendo processado ou não tenha sido condenado por outro crime, presentes os demais requisitos que autorizariam a suspensão condicional da pena ( art. 77 do Código Penal ).
  - rule: Nos crimes com pena mínima cominada igual ou inferior a 1 ano, o Ministério Público pode propor a suspensão do processo, por 2 a 4 anos, ao oferecer a denúncia, se o acusado não estiver sendo processado nem tiver sido condenado por outro crime, e estiverem presentes os requisitos da suspensão condicional da pena.
  - conditions: pena mínima cominada igual ou inferior a 1 ano | acusado não processado nem condenado por outro crime | presentes os requisitos da suspensão condicional da pena (art. 77 do CP)
  - period/amount: por 2 (dois) a 4 (quatro) anos
**L9099:89** `p1/I` (duty)
  - words: reparação do dano, salvo impossibilidade de fazê-lo;
  - rule: Como condição do período de prova, o acusado deve reparar o dano, salvo impossibilidade de fazê-lo.
  - exceptions: impossibilidade de reparar o dano
**L9099:89** `p3` (effect)
  - words: A suspensão será revogada se, no curso do prazo, o beneficiário vier a ser processado por outro crime ou não efetuar, sem motivo justificado, a reparação do dano.
  - rule: A suspensão é revogada se, no curso do prazo, o beneficiário for processado por outro crime ou não reparar o dano sem motivo justificado.
  - conditions: beneficiário processado por outro crime no curso do prazo | ou não reparação do dano, sem motivo justificado
**L9099:89** `p4` (power)
  - words: A suspensão poderá ser revogada se o acusado vier a ser processado, no curso do prazo, por contravenção, ou descumprir qualquer outra condição imposta.
  - rule: A suspensão pode ser revogada se o acusado for processado, no curso do prazo, por contravenção, ou descumprir qualquer outra condição imposta.
  - conditions: acusado processado por contravenção no curso do prazo | ou descumprimento de qualquer outra condição imposta
**L9099:89** `p5` (extinction)
  - words: Expirado o prazo sem revogação, o Juiz declarará extinta a punibilidade.
  - rule: Expirado o prazo sem revogação, o juiz declara extinta a punibilidade.
  - conditions: prazo da suspensão expirado sem revogação
  - period/amount: ao expirar o prazo da suspensão
**CPP:28-A** `caput` (power)
  - words: Não sendo caso de arquivamento e tendo o investigado confessado formal e circunstancialmente a prática de infração penal sem violência ou grave ameaça e com pena mínima inferior a 4 (quatro) anos, o Ministério Público poderá propor acordo de não persecução penal, desde que necessário e suficiente para reprovação e prevenção do crime, mediante as seguintes condições ajustadas cumulativa e alternativamente:
  - rule: Não sendo caso de arquivamento e confessada formal e circunstancialmente a infração, sem violência ou grave ameaça e com pena mínima inferior a 4 anos, o Ministério Público pode propor acordo de não persecução penal, com as condições dos incisos I a V, cumulativa e alternativamente.
  - conditions: não ser caso de arquivamento | confissão formal e circunstancial da infração | infração sem violência ou grave ameaça | pena mínima inferior a 4 anos | necessário e suficiente para reprovação e prevenção do crime
**CPP:28-A** `I` (duty)
  - words: reparar o dano ou restituir a coisa à vítima, exceto na impossibilidade de fazê-lo;
  - rule: Como condição do acordo, o investigado deve reparar o dano ou restituir a coisa à vítima.
  - exceptions: impossibilidade de reparar o dano ou restituir a coisa
**CPP:28-A** `p7` (power)
  - words: O juiz poderá recusar homologação à proposta que não atender aos requisitos legais ou quando não for realizada a adequação a que se refere o § 5º deste artigo.
  - rule: O juiz pode recusar homologação à proposta que não atenda aos requisitos legais ou em que não se realize a adequação do § 5º.
  - conditions: proposta que não atenda aos requisitos legais | ou não realizada a adequação do § 5º
**CPP:28-A** `p12` (exemption)
  - words: A celebração e o cumprimento do acordo de não persecução penal não constarão de certidão de antecedentes criminais, exceto para os fins previstos no inciso III do § 2º deste artigo.
  - rule: A celebração e o cumprimento do acordo não constam de certidão de antecedentes criminais, salvo para os fins do inciso III do § 2º.
  - exceptions: fins previstos no inciso III do § 2º
**CPP:313** `I` (permission)
  - words: nos crimes dolosos punidos com pena privativa de liberdade máxima superior a 4 (quatro) anos;
  - rule: Nos termos do art. 312 do CPP, admite-se a prisão preventiva nos crimes dolosos punidos com pena privativa de liberdade máxima superior a 4 anos.
  - conditions: crime doloso | pena privativa de liberdade máxima superior a 4 anos
**CPP:313** `II` (permission)
  - words: se tiver sido condenado por outro crime doloso, em sentença transitada em julgado, ressalvado o disposto no inciso I do caput do art. 64 do Decreto-Lei no 2.848, de 7 de dezembro de 1940 - Código Penal;
  - rule: Nos termos do art. 312 do CPP, admite-se a prisão preventiva se o agente tiver sido condenado por outro crime doloso, em sentença transitada em julgado, ressalvado o disposto no inciso I do caput do art. 64 do Código Penal.
  - conditions: condenação anterior por outro crime doloso, transitada em julgado
  - exceptions: condenação anterior que não prevalece nos termos do inciso I do caput do art. 64 do CP
**CPP:313** `V` (permission)
  - words: se o crime for cometido por integrante de organização criminosa ultraviolenta, grupo paramilitar ou milícia privada, no contexto da atuação ou para a consecução das condutas previstas no art. 2º da lei que institui o marco legal do combate ao crime organizado no Brasil.
  - rule: Nos termos do art. 312 do CPP, admite-se a prisão preventiva se o crime for cometido por integrante de organização criminosa ultraviolenta, grupo paramilitar ou milícia privada, no contexto da atuação ou para a consecução das condutas do art. 2º da lei que institui o marco legal do combate ao crime organizado.
  - conditions: integrante de organização criminosa ultraviolenta, grupo paramilitar ou milícia privada | no contexto da atuação ou para a consecução das condutas do art. 2º da lei do marco legal do combate ao crime organizado
**CPP:313** `VI` (permission)
  - words: nos crimes contra a dignidade sexual praticados contra criança ou adolescente ou os previstos nos arts. 240 a 241-D e 244-A da Lei nº 8.069, de 13 de julho de 1990 (Estatuto da Criança e do Adolescente).
  - rule: Nos termos do art. 312 do CPP, admite-se a prisão preventiva nos crimes contra a dignidade sexual praticados contra criança ou adolescente, ou nos previstos nos arts. 240 a 241-D e 244-A do Estatuto da Criança e do Adolescente (Lei nº 8.069/1990).
  - conditions: crimes contra a dignidade sexual praticados contra criança ou adolescente | ou crimes previstos nos arts. 240 a 241-D e 244-A do ECA
**CPP:313** `p1` (permission)
  - words: Também será admitida a prisão preventiva quando houver dúvida sobre a identidade civil da pessoa ou quando esta não fornecer elementos suficientes para esclarecê-la, devendo o preso ser colocado imediatamente em liberdade após a identificação, salvo se outra hipótese recomendar a manutenção da medida.
  - rule: Admite-se também a prisão preventiva quando houver dúvida sobre a identidade civil da pessoa ou quando ela não fornecer elementos suficientes para esclarecê-la.
  - conditions: dúvida sobre a identidade civil da pessoa | ou não fornecimento de elementos suficientes para esclarecê-la
