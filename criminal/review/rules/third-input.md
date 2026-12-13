# Third reading: faults the second reader added

Judge each fault from the words alone. Confirm it only if the words themselves show it as described; reject it if it is a misreading, normal drafting (a rule and its exception, a special rule beside a general one), a policy question, or a citation of a revoked unit (found by the program). Write data/faults-confirmations.json as a list of {"art", "path", "kind", "quote", "verdict": "confirmed" | "rejected", "reason"}, one entry per fault below, copying art, path, kind and quote exactly.

## 1. CPP:313 `V`: punctuation

- words: se o crime for cometido por integrante de organização criminosa ultraviolenta, grupo paramilitar ou milícia privada, no contexto da atuação ou para a consecução das condutas previstas no art. 2º da lei que institui o marco legal do combate ao crime organizado no Brasil.
- quote: "combate ao crime organizado no Brasil."
- claim: Inciso V ends with a full stop, as when it was the last inciso, but inciso VI (added later by Lei nº 15.487/2026) follows it in the same list, so V should end with ';'. The meaning is clear.
- other unit CPP:313 `VI`: nos crimes contra a dignidade sexual praticados contra criança ou adolescente ou os previstos nos arts. 240 a 241-D e 244-A da Lei nº 8.069, de 13 de julho de 1990 (Estatuto da Criança e do Adolescente).

## 2. CP:158 `p4`: missingWord

- words: Se os crimes previstos neste artigo são cometidos por integrante de organização criminosa, grupo paramilitar ou milícia privada, no contexto da atuação ou para a consecução das condutas previstas, aplica-se em triplo a respectiva pena.
- quote: "no contexto da atuação ou para a consecução das condutas previstas, aplica-se em triplo a respectiva pena."
- claim: 'para a consecução das condutas previstas' ends without saying where the conducts are provided for; every other unit inserted by Lei 15.358/2026 with the same formula (CP:155 § 9º, CP:157 §§ 4º e 5º, CP:159 § 5º, CP:180 § 8º) completes it with 'no art. 2º da lei que institui o marco legal do combate ao crime organizado no Brasil'. The meaning is clear by that parallel.
- other unit CP:157 `p4`: Se a violência ou grave ameaça é cometida por integrante de organização criminosa ultraviolenta, grupo paramilitar ou milícia privada, no contexto da atuação ou para a consecução das condutas previstas no art. 2º da lei que institui o marco legal do combate ao crime organizado no Brasil, aplica-se em triplo a pena prevista no caput deste artigo, desprezadas as demais causas de aumento.
- other unit CP:159 `p5`: Se os crimes previstos neste artigo são cometidos por integrante de organização criminosa ultraviolenta, grupo paramilitar ou milícia privada, no contexto da atuação ou para a consecução das condutas previstas no art. 2º da lei que institui o marco legal do combate ao crime organizado no Brasil, aumenta-se a respectiva pena em 2/3 (dois terços).

## 3. CP:226 `IV/a`: conflictingFigures

- words: mediante concurso de 2 (dois) ou mais agentes;
- quote: "mediante concurso de 2 (dois) ou mais agentes;"
- claim: The same circumstance, the crime committed by two or more people, carries two different increases in the same article: inciso I ("de quarta parte, se o crime é cometido com o concurso de 2 (duas) ou mais pessoas") and IV a) ("de 1/3 a 2/3, se o crime é praticado mediante concurso de 2 ou mais agentes"); every case of IV a) is also a case of I, and the law does not say which figure prevails.
- other unit CP:226 `I`: de quarta parte, se o crime é cometido com o concurso de 2 (duas) ou mais pessoas;

## 4. CP:272 `caput`: wrongWord

- words: Corromper, adulterar, falsificar ou alterar substância ou produto alimentício destinado a consumo, tornando-o nociva à saúde ou reduzindo-lhe o valor nutritivo:
- quote: "tornando-o nociva à saúde"
- claim: The adjective does not agree with its pronoun: "tornando-o nociva" should read "tornando-o nocivo" (o produto). The meaning is clear; Lei nº 9.677/1998 (data/source2/l9677.htm) prints "tornando-o nocivo à saúde", so "nociva" is the compilation's slip.

## 5. CP:335 `pu`: conflictingFigures

- words: Incorre na mesma pena quem se abstém de concorrer ou licitar, em razão da vantagem oferecida.
- quote: "se abstém de concorrer ou licitar, em razão da vantagem oferecida"
- claim: Art. 337-K, parágrafo único ("Incorre na mesma pena quem se abstém ou desiste de licitar em razão de vantagem oferecida") describes the same conduct as this paragraph ("se abstém de concorrer ou licitar, em razão da vantagem oferecida"). There it takes reclusão de três a cinco anos e multa; here it takes art. 335's detenção de seis meses a dois anos ou multa. One act carries two penalties, and both units are printed in force.
- other unit CP:337-K `pu`: Incorre na mesma pena quem se abstém ou desiste de licitar em razão de vantagem oferecida.

## 6. CP:54 `caput`: conflictingFigures

- words: As penas restritivas de direitos são aplicáveis, independentemente de cominação na parte especial, em substituição à pena privativa de liberdade, fixada em quantidade inferior a 1 (um) ano, ou nos crimes culposos.
- quote: "fixada em quantidade inferior a 1 (um) ano"
- claim: O art. 54 (redação de 1984) admite as restritivas de direitos em substituição à pena privativa 'fixada em quantidade inferior a 1 (um) ano' (ou nos crimes culposos), enquanto o art. 44, I (Lei nº 9.714/1998) admite a mesma substituição para pena 'não superior a quatro anos': dois limites diferentes para a mesma substituição; o art. 54 conserva o limite do antigo art. 44.
- other unit CP:44 `I`: aplicada pena privativa de liberdade não superior a quatro anos e o crime não for cometido com violência ou grave ameaça à pessoa ou, qualquer que seja a pena aplicada, se o crime for culposo;

## 7. CP:60 `p2`: conflictingFigures

- words: A pena privativa de liberdade aplicada, não superior a 6 (seis) meses, pode ser substituída pela de multa, observados os critérios dos incisos II e III do art. 44 deste Código.
- quote: "não superior a 6 (seis) meses, pode ser substituída pela de multa"
- claim: O § 2º do art. 60 (redação de 1984) admite substituir por multa a pena privativa 'não superior a 6 (seis) meses', enquanto o § 2º do art. 44 (Lei nº 9.714/1998) admite a substituição por multa 'na condenação igual ou inferior a um ano': dois limites diferentes para a mesma substituição por multa.
- other unit CP:44 `p2`: Na condenação igual ou inferior a um ano, a substituição pode ser feita por multa ou por uma pena restritiva de direitos; se superior a um ano, a pena privativa de liberdade pode ser substituída por uma pena restritiva de direitos e multa ou por duas restritivas de direitos.

## 8. CP:83 `I`: gap

- words: cumprida mais de um terço da pena se o condenado não for reincidente em crime doloso e tiver bons antecedentes;
- quote: "cumprida mais de um terço da pena se o condenado não for reincidente em crime doloso e tiver bons antecedentes"
- claim: Inciso I sets the minimum time (more than 1/3) only for a convict who is not a recidivist in a crime doloso AND has good antecedents; inciso II (more than 1/2) only for a recidivist in a crime doloso. A non-recidivist with bad antecedents falls under neither, so the words set no minimum time for him, though art. 83 plainly means every convict to serve a fraction before parole (courts fill the gap, some with 1/3, some with 1/2).
- other unit CP:83 `II`: cumprida mais da metade se o condenado for reincidente em crime doloso;

## 9. CP:92 `IV`: wrongWord

- words: a suspensão, pelo prazo de 180 (cento e oitenta) dias, da eficácia da inscrição no Cadastro Nacional da Pessoa Jurídica (CNPJ) do estabelecimento que, no exercício de atividade comercial ou industrial, for constituída ou utilizada com o fim de permitir, facilitar ou ocultar a prática dos crimes definidos no caput e no § 1º do art. 180 deste Código.
- quote: "do estabelecimento que, no exercício de atividade comercial ou industrial, for constituída ou utilizada"
- claim: The antecedent 'estabelecimento' is masculine, but the relative clause reads 'for constituída ou utilizada' (feminine, as if for 'empresa', the word § 3º uses); it should read 'constituído ou utilizado'. The meaning is still clear.

## 10. CP:92 `p2/II`: wrongWord

- words: vedadas a sua nomeação, designação ou diplomação em qualquer cargo, função pública ou mandato eletivo entre o trânsito em julgado da condenação até o efetivo cumprimento da pena;
- quote: "entre o trânsito em julgado da condenação até o efetivo cumprimento da pena"
- claim: 'entre ... até' mixes two constructions: 'entre' pairs with 'e' ('entre o trânsito em julgado ... e o efetivo cumprimento'), 'até' with 'desde/de'. The meaning (from the final judgment until the sentence is served) is still clear.

## 11. L12850:4 `p7-A`: wrongWord

- words: O juiz ou o tribunal deve proceder à análise fundamentada do mérito da denúncia, do perdão judicial e das primeiras etapas de aplicação da pena, nos termos do Decreto-Lei nº 2.848, de 7 de dezembro de 1940 (Código Penal) e do Decreto-Lei nº 3.689, de 3 de outubro de 1941 (Código de Processo Penal), antes de conceder os benefícios pactuados, exceto quando o acordo prever o não oferecimento da denúncia na forma dos §§ 4º e 4º-A deste artigo ou já tiver sido proferida sentença.
- quote: "exceto quando o acordo prever o não oferecimento da denúncia"
- claim: 'quando o acordo prever' uses the infinitive where the future subjunctive is required: the future subjunctive of 'prever' (conjugated like 'ver' -> 'vir') is 'previr' ('quando o acordo previr'). The meaning is clear.

## 12. L1521:16 `caput`: punctuation

- words: o Júri funcionará quando estiverem presentes, pelo menos quinze jurados.
- quote: "o Júri funcionará quando estiverem presentes, pelo menos quinze jurados."
- claim: O artigo começa com minúscula ('o Júri') e a vírgula separa o verbo 'estiverem presentes' do seu sujeito 'pelo menos quinze jurados' (ou abre um inciso 'pelo menos' que não fecha). Está assim no texto de 1951; o sentido é claro.

## 13. L1521:24 `caput`: punctuation

- words: O órgão do Ministério Público, o réu e o seu defensor, serão intimados do dia designado para o julgamento. Será julgado à revelia o réu sôlto que deixar de comparecer sem justa causa.
- quote: "O órgão do Ministério Público, o réu e o seu defensor, serão intimados"
- claim: A vírgula depois de 'defensor' separa o sujeito composto do verbo ('serão intimados'). O sentido é claro.

## 14. L1521:27 `caput`: wrongWord

- words: Qualificado a réu e sendo-lhe permitida qualquer declaração a bem da defesa, observada as formalidades processuais, aplicáveis e constantes da seção IV do cap. II do livro Il, tit. I do Código de Processo Penal, o juiz abrirá os debates, dando a palavra ao órgão do Ministério Público e ao assistente, se houver, para dedução da acusação e ao defensor para produzir a defesa.
- quote: "observada as formalidades processuais"
- claim: 'Observada' não concorda com 'as formalidades' (feminino plural): deve ser 'observadas as formalidades processuais'. Está assim no texto de 1951; o sentido é claro.

## 15. L1521:27 `caput`: wrongReference

- words: Qualificado a réu e sendo-lhe permitida qualquer declaração a bem da defesa, observada as formalidades processuais, aplicáveis e constantes da seção IV do cap. II do livro Il, tit. I do Código de Processo Penal, o juiz abrirá os debates, dando a palavra ao órgão do Ministério Público e ao assistente, se houver, para dedução da acusação e ao defensor para produzir a defesa.
- quote: "constantes da seção IV do cap. II do livro Il, tit. I do Código de Processo Penal"
- claim: A seção IV do capítulo II do título I do livro II do CPP existe, mas desde a Lei 11.689/2008 é 'Do Alistamento dos Jurados', que não pode ser a fonte das formalidades para qualificar o réu e abrir os debates em plenário; essas estão hoje nas seções XI ('Da Instrução em Plenário') e XII ('Dos Debates') do mesmo capítulo. O CPP, fora desses artigos, não está no corpus.

## 16. L1521:28 `caput`: punctuation

- words: O tempo, destinado à acusação e à defesa será de uma hora para cada uma. Havendo mais de um réu, o tempo será elevado ao dôbro, desde que assim seja requerido. Não haverá réplica nem tréplica.
- quote: "O tempo, destinado à acusação e à defesa será de uma hora para cada uma."
- claim: A vírgula depois de 'O tempo' abre um aposto ('destinado à acusação e à defesa') que não é fechado antes do verbo, separando o sujeito do predicado. Está assim no texto de 1951; o sentido é claro.

## 17. L1521:29 `pu`: wrongReference

- words: Em seguida, o Juiz, no caso de condenação, lavrará sentença tendo em vista as circunstâncias atenuantes ou agravantes existentes nos autos e levando em conta na aplicação da pena o disposto nos arts. 42 e 43 do Código Penal.
- quote: "levando em conta na aplicação da pena o disposto nos arts. 42 e 43 do Código Penal"
- claim: Em 1951 os arts. 42 e 43 do Código Penal eram 'Fixação da pena' e 'Critério especial na fixação da multa' (data/source2/cp1940-original.html). A Lei 7.209/1984 reescreveu a Parte Geral: o art. 42 é hoje a detração e o art. 43 enumera as penas restritivas de direitos, nenhum dos quais é regra de aplicação da pena na sentença. Os dispositivos pretendidos são hoje os arts. 59 e 60 (o art. 60 repete palavra por palavra o art. 43 de 1940).
- other unit CP:59 `caput`: O juiz, atendendo à culpabilidade, aos antecedentes, à conduta social, à personalidade do agente, aos motivos, às circunstâncias e conseqüências do crime, bem como ao comportamento da vítima, estabelecerá, conforme seja necessário e suficiente para reprovação e prevenção do crime:
- other unit CP:60 `caput`: Na fixação da pena de multa o juiz deve atender, principalmente, à situação econômica do réu.

## 18. L1521:8 `caput`: staleName

- words: Nos crimes contra a saúde pública, os exames periciais serão realizados, no Distrito Federal, pelas repartições da Secretaria-Geral da Saúde e Assistência e da Secretaria da Agricultura, Indústria e Comércio da Prefeitura ou pelo Gabinete de Exames Periciais do Departamento de Segurança Pública e nos Estados e Territórios pelos serviços congêneres, valendo qualquer dos laudos como corpo de delito.
- quote: "pelas repartições da Secretaria-Geral da Saúde e Assistência e da Secretaria da Agricultura, Indústria e Comércio da Prefeitura ou pelo Gabinete de Exames Periciais do Departamento de Segurança Pública"
- claim: Nomeia órgãos do antigo Distrito Federal (a cidade do Rio de Janeiro até 1960): a Prefeitura e suas Secretarias-Gerais de Saúde e Assistência e de Agricultura, Indústria e Comércio, e o Departamento (Federal) de Segurança Pública, que deu origem ao Departamento de Polícia Federal (Decreto-Lei 200/1967). Nenhum existe com esse nome: o Distrito Federal atual não tem Prefeitura (CF, art. 32, veda sua divisão em Municípios e lhe dá Governador).

## 19. L4729:1 `II`: punctuation

- words: inserir elementos inexatos ou omitir, rendimentos ou operações de qualquer natureza em documentos ou livros exigidos pelas leis fiscais, com a intenção de exonerar-se do pagamento de tributos devidos à Fazenda Pública;
- quote: "inserir elementos inexatos ou omitir, rendimentos ou operações"
- claim: A vírgula depois de 'omitir' separa o verbo do seu objeto ('rendimentos ou operações de qualquer natureza'). O sentido é claro.

## 20. L7492:23 `caput`: wrongWord

- words: Omitir, retardar ou praticar, o funcionário público, contra disposição expressa de lei, ato de ofício necessário ao regular funcionamento do sistema financeiro nacional, bem como a preservação dos interesses e valores da ordem econômico-financeira:
- quote: "bem como a preservação dos interesses"
- claim: Falta a crase: 'necessário ao regular funcionamento do sistema financeiro nacional, bem como à preservação dos interesses' ('necessário' rege a preposição 'a', como em 'ao regular funcionamento'); sem ela, 'a preservação' parece objeto de 'omitir, retardar ou praticar'. O sentido é claro.

## 21. L8137:20 `caput`: punctuation

- words: O § 1° do art. 316 do Decreto-Lei n° 2 848, de 7 de dezembro de 1940 Código Penal, passa a ter a seguinte redação: "Art. 316. § 1° Se o funcionário exige tributo ou contribuição social que sabe ou deveria saber indevido, ou, quando devido, emprega na cobrança meio vexatório ou gravoso, que a lei não autoriza; Pena - reclusão, de 3 (três) a 8 (oito) anos, e multa".
- quote: "Decreto-Lei n° 2 848, de 7 de dezembro de 1940 Código Penal"
- claim: 'N° 2 848' perdeu o ponto do número do Código ('2.848', como na lei publicada, data/source2/l8137-original.html; o erro da compilação fez a leitura automática tomar a citação por externa), e falta o travessão entre a data e o aposto 'Código Penal' (os arts. 15, 19 e 23 escrevem '1940 - Código Penal'). O sentido é claro.

## 22. L8137:21 `caput`: punctuation

- words: O art. 318 do Decreto-Lei n° 2.848, de 7 de dezembro de 1940 Código Penal, quanto à fixação da pena, passa a ter a seguinte redação: "Art. 318. Pena - reclusão, de 3 (três) a 8 (oito) anos, e multa".
- quote: "de 7 de dezembro de 1940 Código Penal, quanto à fixação da pena"
- claim: Falta o travessão (ou vírgula) entre a data do decreto-lei e o aposto 'Código Penal'; os arts. 15, 19 e 23 escrevem '1940 - Código Penal'. O sentido é claro.

## 23. L8137:7 `III`: wrongWord

- words: misturar gêneros e mercadorias de espécies diferentes, para vendê-los ou expô-los à venda como puros; misturar gêneros e mercadorias de qualidades desiguais para vendê-los ou expô-los à venda por preço estabelecido para os demais mais alto custo;
- quote: "por preço estabelecido para os demais mais alto custo"
- claim: 'Para os demais mais alto custo' não tem sentido: deve ser 'para os de mais alto custo' (os gêneros de custo mais alto), como na lei publicada (data/source2/l8137-original.html) e na Lei 1.521/1951, art. 2º, V ('por preço marcado para os de mais alto custo'). Erro da compilação; o sentido é claro.

## 24. L8137:7 `pu`: wrongWord

- words: Nas hipóteses dos incisos II, III e IX pune-se a modalidade culposa, reduzindo-se a pena e a detenção de 1/3 (um terço) ou a de multa à quinta parte.
- quote: "reduzindo-se a pena e a detenção de 1/3 (um terço) ou a de multa à quinta parte"
- claim: 'A pena e a detenção' deve ser 'a pena de detenção': a pena do art. 7º é detenção ou multa, e a frase as contrapõe ('a [pena] de detenção ... ou a de multa'); 'pena' e 'detenção' não são duas coisas a reduzir. Está assim na lei publicada (data/source2/l8137-original.html); o sentido é claro.

## 25. L8137:9 `III`: punctuation

- words: 50.000 (cinqüenta mil) até 1.000.000 (um milhão de BTN), nos crimes definidos no art. 7°.
- quote: "1.000.000 (um milhão de BTN)"
- claim: O parêntese fecha depois de 'BTN', pondo a unidade dentro do número por extenso: deve ser '1.000.000 (um milhão) de BTN', como no inciso I ('5.000.000 (cinco milhões) de BTN') e na lei publicada (data/source2/l8137-original.html). Erro da compilação; o sentido é claro.

## 26. L8176:4 `p2`: punctuation

- words: O Poder Executivo estabelecerá, no prazo de sessenta dias as normas que regulamentarão o Sistema Nacional de Estoques de Combustíveis e o Plano Anual de Estoques Estratégicos de Combustíveis.
- quote: "estabelecerá, no prazo de sessenta dias as normas"
- claim: A vírgula que abre o adjunto 'no prazo de sessenta dias' não é fechada antes do objeto 'as normas' ('estabelecerá, no prazo de sessenta dias, as normas'); o sentido é claro.

## 27. L8176:6 `caput`: punctuation

- words: Revogam-se as disposições em contrário, em especial o art. 18 da Lei n° 8.137, de 27 de dezembro de 1990, restaurando-se a numeração dos artigos do Decreto-Lei n° 2.848, de 7 de dezembro de 1940 Código Penal Brasileiro, alterado por aquele dispositivo.
- quote: "de 7 de dezembro de 1940 Código Penal Brasileiro"
- claim: Falta o sinal (travessão, vírgula ou parênteses) entre a data do Decreto-Lei nº 2.848 e o aposto 'Código Penal Brasileiro' (a Lei 8.137, art. 23, escreve 'de 1940 - Código Penal'); o sentido é claro.

## 28. L9099:89 `caput`: wrongWord

- words: Nos crimes em que a pena mínima cominada for igual ou inferior a um ano, abrangidas ou não por esta Lei, o Ministério Público, ao oferecer a denúncia, poderá propor a suspensão do processo, por dois a quatro anos, desde que o acusado não esteja sendo processado ou não tenha sido condenado por outro crime, presentes os demais requisitos que autorizariam a suspensão condicional da pena ( art. 77 do Código Penal ).
- quote: "abrangidas ou não por esta Lei"
- claim: 'abrangidas' (feminine plural) agrees with no noun of the sentence: its antecedent is 'crimes' (masculine plural), so it should read 'abrangidos ou não por esta Lei'. The meaning (crimes whether or not within this Law) is clear.

## 29. L9613:2 `I`: staleName

- words: obedecem às disposições relativas ao procedimento comum dos crimes punidos com reclusão, da competência do juiz singular;
- quote: "procedimento comum dos crimes punidos com reclusão"
- claim: Nomeia um rito que o CPP já não tem: desde a Lei nº 11.719/2008 o art. 394 do CPP divide o procedimento comum em ordinário, sumário e sumaríssimo pela pena máxima cominada, não mais pela espécie (reclusão ou detenção). O sentido segue claro: hoje é o procedimento comum ordinário (pena máxima da lavagem: 10 anos).

## 30. L9613:2 `II`: wrongWord

- words: independem do processo e julgamento das infrações penais antecedentes, ainda que praticados em outro país, cabendo ao juiz competente para os crimes previstos nesta Lei a decisão sobre a unidade de processo e julgamento;
- quote: "ainda que praticados em outro país"
- claim: 'praticados' (masculino) não concorda com 'infrações penais antecedentes' (feminino), a que se refere. A redação de 1998 dizia 'dos crimes antecedentes referidos no artigo anterior, ainda que praticados em outro país'; a Lei 12.683/2012 trocou o substantivo e manteve o particípio. Deve ser 'praticadas'; o sentido (antecedente cometido no exterior) é claro.

## 31. L9613:4-A `p5`: gap

- words: Mediante ordem da autoridade judicial, o valor do depósito, após o trânsito em julgado da sentença proferida na ação penal, será:
- quote: "o valor do depósito, após o trânsito em julgado da sentença proferida na ação penal, será:"
- claim: O § 5º destina o depósito após o trânsito em julgado de qualquer sentença da ação penal, mas os incisos só cobrem a condenatória (I) e a 'sentença absolutória extintiva de punibilidade' (II). A absolvição comum, sem extinção da punibilidade (p. ex. por falta de prova), não cai em nenhum dos dois, embora o parágrafo claramente queira devolver o valor ao réu absolvido; provável falta de 'ou' em 'absolutória [ou] extintiva de punibilidade'.
- other unit L9613:4-A `p5/I`: em caso de sentença condenatória, nos processos de competência da Justiça Federal, incorporado definitivamente ao patrimônio da União, e, nos processos de competência da Justiça Estadual e da Justiça do Distrito Federal, incorporado ao patrimônio do respectivo ente federativo;
- other unit L9613:4-A `p5/II`: em caso de sentença absolutória extintiva de punibilidade, colocado à disposição do réu pela instituição financeira, acrescido da remuneração da conta judicial.

## 32. L9613:4-A `p12`: wrongReference

- words: O juiz determinará ao registro público competente que emita documento de habilitação à circulação e utilização dos bens colocados sob o uso e custódia das entidades a que se refere o caput deste artigo.
- quote: "das entidades a que se refere o caput deste artigo"
- claim: O caput do art. 4º-A trata só da alienação antecipada decretada pelo juiz, de ofício, a requerimento do Ministério Público ou da parte; não menciona entidade alguma nem bens postos sob uso e custódia de entidades. A remissão existe mas não pode ser a pretendida; a Lei 9.613 não tem dispositivo que regule esse uso e custódia.
- other unit L9613:4-A `caput`: A alienação antecipada para preservação de valor de bens sob constrição será decretada pelo juiz, de ofício, a requerimento do Ministério Público ou por solicitação da parte interessada, mediante petição autônoma, que será autuada em apartado e cujos autos terão tramitação em separado em relação ao processo principal.
