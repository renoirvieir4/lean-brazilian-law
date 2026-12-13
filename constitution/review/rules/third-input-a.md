# Third reading: faults the second reader added

Judge each fault from the words alone. Confirm it only if the words themselves show it as described; reject it if it is a misreading, normal drafting (a rule and its exception, a special rule beside a general one), a policy question, or a citation of a revoked unit (found by the program). Write data/faults-confirmations-a.json as a list of {"art", "path", "kind", "quote", "verdict": "confirmed" | "rejected", "reason"}, one entry per fault below, copying art, path, kind and quote exactly.

## 1. CF:130-A `p2`: punctuation

- words: Compete ao Conselho Nacional do Ministério Público o controle da atuação administrativa e financeira do Ministério Público e do cumprimento dos deveres funcionais de seus membros, cabendo lhe:
- quote: "cabendo lhe:"
- claim: The enclitic 'cabendo-lhe' is printed without its hyphen ('cabendo lhe:'); every other occurrence in the Constitution (arts. 102, 103-B § 4º, 105, 111-A § 2º, 131) reads 'cabendo-lhe'. Meaning clear; the slip is in the official compiled text.

## 2. CF:135 `caput`: wrongReference

- words: Os servidores integrantes das carreiras disciplinadas nas Seções II e III deste Capítulo serão remunerados na forma do art. 39, § 4º.
- quote: "Seções II e III deste Capítulo"
- claim: Written by EC 19/1998 when Seção III was 'Da Advocacia e da Defensoria Pública'; EC 80/2014 split it, so Seção III is now 'Da Advocacia' (art. 133, the private lawyer, no career of servants) and the Defensoria's careers are in Seção IV (art. 134). 'Seção III' can no longer be the section meant; the one meant is Seção IV.
- other unit CF:134 `caput`: A Defensoria Pública é instituição permanente, essencial à função jurisdicional do Estado, incumbindo-lhe, como expressão e instrumento do regime democrático, fundamentalmente, a orientação jurídica, a promoção dos direitos humanos e a defesa, em todos os graus, judicial e extrajudicial, dos direitos individuais e coletivos, de forma integral e gratuita, aos necessitados, na forma do inciso LXXIV do art. 5º desta Constituição Federal.

## 3. CF:144 `p8-A/II/d`: wrongReference

- words: já tenham realizado a pactuação, prevista no inciso I deste parágrafo, que assegure a integração das ações de policiamento ostensivo e comunitário;
- quote: "já tenham realizado a pactuação, prevista no inciso I deste parágrafo,"
- claim: A alínea d chama a pactuação de 'prevista no inciso I deste parágrafo', mas o inciso I do § 8º-A prevê apenas a acreditação periódica pelo conselho estadual de segurança pública e defesa social, não pactuação alguma; nenhum inciso do § 8º-A prevê pactuação, de modo que o inciso I não pode ser a disposição pretendida e a remissão fica sem objeto. O texto publicado da EC 142/2026 tem a mesma redação.
- other unit CF:144 `p8-A/I`: será realizada a acreditação periódica pelo conselho estadual de segurança pública e defesa social, em conformidade com a padronização nacional prevista em lei federal;

## 4. CF:150 `p3`: wrongWord

- words: As vedações do inciso VI, "a", e do parágrafo anterior não se aplicam ao patrimônio, à renda e aos serviços, relacionados com exploração de atividades econômicas regidas pelas normas aplicáveis a empreendimentos privados, ou em que haja contraprestação ou pagamento de preços ou tarifas pelo usuário, nem exonera o promitente comprador da obrigação de pagar imposto relativamente ao bem imóvel.
- quote: "nem exonera o promitente comprador"
- claim: O sujeito do período é plural ('As vedações do inciso VI, "a", e do parágrafo anterior não se aplicam'), mas o verbo coordenado está no singular: 'nem exonera' deveria ser 'nem exoneram'. Sentido claro; o deslize está no texto de 1988.

## 5. CF:166-A `p2/III`: wrongWord

- words: serão aplicadas em programações finalísticas das áreas de competência do Poder Executivo do ente federado beneficiado, observado o disposto no § 5º deste artigo.
- quote: "serão aplicadas em programações finalísticas"
- claim: O sujeito é 'os recursos' do caput do § 2º ('os recursos: I - serão repassados ...; II - pertencerão ...'); a concordância pede 'serão aplicados', como no § 4º, II ('aplicados nas áreas de competência constitucional da União'). Sentido claro.

## 6. CF:18 `p4`: punctuation

- words: A criação, a incorporação, a fusão e o desmembramento de Municípios, far-se-ão por lei estadual, dentro do período determinado por Lei Complementar Federal, e dependerão de consulta prévia, mediante plebiscito, às populações dos Municípios envolvidos, após divulgação dos Estudos de Viabilidade Municipal, apresentados e publicados na forma da lei.
- quote: "desmembramento de Municípios, far-se-ão"
- claim: A comma separates the compound subject ('A criação, a incorporação, a fusão e o desmembramento de Municípios') from its verb 'far-se-ão'; the meaning is clear. The comma is in EC 15/1996 as enacted.

## 7. CF:195 `p19`: wrongReference

- words: A devolução de que trata o § 18 não será computada na receita corrente líquida da União para os fins do disposto nos arts. 100, § 15, 166, §§ 9º, 12 e 17, e 198, § 2º.
- quote: "receita corrente líquida da União para os fins do disposto nos arts. 100, § 15"
- claim: O § 19 exclui a devolução da CBS da receita corrente líquida da União 'para os fins do disposto no art. 100, § 15', mas o § 15 do art. 100 trata só do regime especial de precatórios de Estados, Distrito Federal e Municípios, com vinculações à receita corrente líquida desses entes; a receita corrente líquida da União não tem papel nele, e a remissão fica sem objeto. As demais remissões do § 19 (166, §§ 9º, 12 e 17; 198, § 2º) usam todas a receita corrente líquida da União; no art. 100, quem a usa é o § 17 (com a definição do § 18), provavelmente o pretendido.
- other unit CF:100 `p15`: Sem prejuízo do disposto neste artigo, lei complementar a esta Constituição Federal poderá estabelecer regime especial para pagamento de crédito de precatórios de Estados, Distrito Federal e Municípios, dispondo sobre vinculações à receita corrente líquida e forma e prazo de liquidação.
- other unit CF:100 `p17`: A União, os Estados, o Distrito Federal e os Municípios aferirão mensalmente, em base anual, o comprometimento de suas respectivas receitas correntes líquidas com o pagamento de precatórios e obrigações de pequeno valor.

## 8. CF:211 `p1`: punctuation

- words: A União organizará o sistema federal de ensino e o dos Territórios, financiará as instituições de ensino públicas federais e exercerá, em matéria educacional, função redistributiva e supletiva, de forma a garantir equalização de oportunidades educacionais e padrão mínimo de qualidade do ensino mediante assistência técnica e financeira aos Estados, ao Distrito Federal e aos Municípios;
- quote: "assistência técnica e financeira aos Estados, ao Distrito Federal e aos Municípios;"
- claim: § 1º, a self-contained paragraph followed by § 2º, ends with a semicolon instead of a full stop (the only paragraph of the corpus to do so). The enacted EC 14/1996 ends it with a full stop ('aos Municípios.'), so the slip is in the official compiled text. Meaning clear.

## 9. CF:66 `p3`: missingWord

- words: Decorrido o prazo de quinze dias, o silêncio do Presidente da República importará sanção.
- quote: "Decorrido o prazo de quinze dias"
- claim: § 3º calls the veto period 'o prazo de quinze dias', but § 1º fixes it as 'quinze dias úteis'; 'úteis' is missing (read literally, calendar days would end the period sooner). The definite article 'o prazo' points back to § 1º, so the meaning is clear; the slip is in the 1988 text.
- other unit CF:66 `p1`: Se o Presidente da República considerar o projeto, no todo ou em parte, inconstitucional ou contrário ao interesse público, vetá-lo-á total ou parcialmente, no prazo de quinze dias úteis, contados da data do recebimento, e comunicará, dentro de quarenta e oito horas, ao Presidente do Senado Federal os motivos do veto.

## 10. CF:7 `XXXIV`: punctuation

- words: igualdade de direitos entre o trabalhador com vínculo empregatício permanente e o trabalhador avulso
- quote: "e o trabalhador avulso"
- claim: O inciso XXXIV, último do caput, termina sem pontuação no texto oficial compilado (Planalto), antes dos parágrafos; os incisos anteriores terminam em ponto e vírgula e o último deveria terminar em ponto. Sentido claro.

## 11. CF:94 `caput`: punctuation

- words: Um quinto dos lugares dos Tribunais Regionais Federais, dos Tribunais dos Estados, e do Distrito Federal e Territórios será composto de membros, do Ministério Público, com mais de dez anos de carreira, e de advogados de notório saber jurídico e de reputação ilibada, com mais de dez anos de efetiva atividade profissional, indicados em lista sêxtupla pelos órgãos de representação das respectivas classes.
- quote: "será composto de membros, do Ministério Público, com mais de dez anos de carreira"
- claim: A comma separates 'membros' from its restrictive complement 'do Ministério Público' (read: 'membros do Ministério Público, com mais de dez anos de carreira'); the meaning is clear. The comma is in the 1988 text.
