# Constituição Federal do Brasil em Lean

[![Verificação em Lean](https://github.com/renoirvieir4/lean-brazilian-federal-constitution/actions/workflows/lean.yml/badge.svg?branch=main&event=push)](https://github.com/renoirvieir4/lean-brazilian-federal-constitution/actions/workflows/lean.yml)

**The Brazilian Federal Constitution in Lean.** A Constituição da República Federativa do Brasil de 1988, o Ato das
Disposições Constitucionais Transitórias (ADCT) e os artigos próprios de cada uma das suas 148 emendas (EC 1/1992 a EC
142/2026, e as seis emendas de revisão de 1994), escritos em Lean 4, para que um verificador de provas confira o que a
Constituição diz de si mesma e ache onde ela falha.

Cada artigo e cada dispositivo abaixo dele (caput, incisos, alíneas, itens, parágrafos) é um valor Lean: suas palavras,
as notas de alteração que a compilação oficial imprime ao lado e se está em vigor ou revogado. Cada remissão é lida e
resolvida, entre o texto permanente, o ADCT e as emendas, e o núcleo prova exatamente quais apontam para o nada ou para
texto que não está mais em vigor. **O núcleo lê os números da Constituição por conta própria**: todo número escrito em
algarismos e por extenso concorda consigo mesmo (687), as partilhas do art. 159 somam o seu total, a
complementação do FUNDEB no art. 60 do ADCT soma ano a ano e termina onde está o art. 212-A, os cronogramas da reforma
tributária cabem nos seus períodos, a janela de nomeação de cada tribunal fecha antes da aposentadoria compulsória, e as
faixas de população dos arts. 29 e 29-A são conferidas valor a valor em cada limite. Cada dispositivo em vigor é
codificado em normas tipadas (direitos, deveres, competências, destinações de recursos públicos, transições...) por um
leitor e conferido por um segundo. Os defeitos são listados com a sua evidência, na forma dos relatórios da Lexifina, e
com a sua origem: a Constituição como promulgada ou emendada, ou a compilação que a Presidência publica.

**A Constituição é a referência dos dois códigos.** O [Código Civil](https://github.com/renoirvieir4/lean-brazilian-civil-code)
e as [leis penais](https://github.com/renoirvieir4/lean-brazilian-criminal-code) importam esta biblioteca
e provam a conformidade de regras selecionadas com as [garantias constitucionais](BrConst/Guarantees.lean).
Em caso de conflito na mesma situação, [prevalece a regra constitucional](BrConst/Compatibility.lean).
A compilação de `BrConst` independe dos códigos. A [auditoria conjunta](CROSSCHECK.md) é opcional
e pode ser refeita com `sh tools/build-cross.sh`. Os pontos em revisão continuam identificados.

*Read in English: [README.md](README.md).*

## Regras executáveis e raciocínio em Lean

Confira quóruns, os dois turnos de uma emenda, condições de elegibilidade, serviço militar e limites
municipais. Com 81 membros, o exemplo exige 49 votos e 48 são insuficientes.

```sh
lake exe cases '{"vote":{"quorum":"amendment","members":81,"yes":48}}'
lake exe cases
lake test
```

O primeiro comando avalia um caso. O segundo mostra entradas e saídas para cada consulta. O terceiro
verifica os [exemplos de teste](BrConst/Cases/Tests.lean). O modelo distingue fato ausente (`missing`),
juízo pendente (`review`) e condição não satisfeita (`blocked`). A interpretação e os fatos cabem ao leitor.

O [guia de casos](CASES.md) relaciona o código às rotas do [Lean Law Map](https://lszoszk.github.io/lean-law-map/).
Além da estrutura (A), há funções com provas para todas as entradas (B), regras com exceções (C)
e provas de lógica deôntica sobre dever, permissão e proibição (D).

## Inconsistências encontradas na Constituição

**122 inconsistências na própria Constituição**, cada uma conferida com o texto como promulgado (a
Constituição e o ADCT de 1988 como publicados no Diário Oficial, ou a emenda que escreveu as palavras defeituosas), e
**mais 55 só na compilação oficial**. Nenhuma é artefato deste projeto (ver [Lei ou implementação?](#lei-ou-implementação)).
Por família, na lei: 45 remissões que não chegam aonde deveriam, nenhum defeito de numeração,
64 deslizes de redação, 7 defeitos lógicos e 6 dispositivos desatualizados.

As que mudam o que a Constituição faz, ou enganariam um leitor:

- **Faixas de população que se sobrepõem ou deixam um buraco** (arts. 29, IV e 29-A, EC 58/2009), provado pelo núcleo
  a partir das palavras. O art. 29-A limita a despesa da Câmara Municipal a 7% "até 100.000 habitantes" e a 6% "entre
  100.000 e 300.000": um Município de exatamente 100.000 recebe os dois tetos. A última faixa começa "acima de
  8.000.001", e a anterior termina em 8.000.000: um Município de exatamente 8.000.001 não recebe nenhum. O art. 29, IV
  dá 35 vereadores "de até 1.350.000" e 37 "de 1.350.000" (falta o "mais de" de todas as outras alíneas): uma cidade
  de exatamente 1.350.000 recebe os dois.
- **O militar com exatamente dez anos de serviço** (art. 14, § 8º, 1988): as condições de elegibilidade do militar
  cobrem "menos de dez anos" e "mais de dez anos", e nada mais (provado: dez é o único número deixado de fora).
- **Regras que nunca puderam valer, nem quando foram escritas.** A EC 52, promulgada em março de 2006, aplica-se "às
  eleições que ocorrerão no ano de 2002"; o art. 99 do ADCT (EC 87/2015) fixa a partilha do ICMS "para o ano de 2015",
  mas a EC 87 só produz efeitos em 2016. Ambas provadas pelas datas.
- **Uma garantia que nenhum Estado pode dar** (art. 117 do ADCT): desde a EC 136/2025, os parcelamentos de dívidas
  previdenciárias do art. 115 alcançam os Estados e o Distrito Federal, mas todo parcelamento continua dependendo da
  vinculação do Fundo de Participação dos Municípios, que eles não recebem.
- **Dispositivos que o STF declarou inconstitucionais, impressos em vigor**: o regime especial de precatórios do art.
  97 do ADCT e o § 10 do art. 100 (ADIs 4.357 e 4.425), os limites de 50% e 60% do art. 4º da EC 41/2003 (ADIs 3.105 e
  3.128), o art. 3º, I da EC 58/2009 (ADI 4.307) e o teto de precatórios do art. 107-A do ADCT (ADIs 7.047 e 7.064).
- **Remissões que não chegam a lugar nenhum ou chegam ao lugar errado**: o art. 29, XIV e o art. 96, I, e ainda citam
  o "parágrafo único" dos arts. 28 e 169, que a EC 19/1998 trocou por parágrafos numerados; os arts. 5º e 10 da EC
  103/2019 citam o art. 144, III, que a EC 142 revogou em 3 de dezembro de 2026; os arts. 107-A, 120 e 121 do ADCT e
  cinco emendas citam o art. 107 do ADCT, o teto de gastos que a EC 126/2022 revogou; o art. 135 remunera "as
  carreiras disciplinadas nas Seções II e III", mas desde a EC 80/2014 a Seção III é a advocacia privada, que não tem
  carreiras, e a Defensoria é a Seção IV; o art. 144, § 8º-A, II, d (EC 142/2026) cita uma "pactuação" que o seu
  inciso I não prevê; doze dispositivos que as emendas escreveram na Constituição e no ADCT dizem "desta Emenda", o
  que ali não nomeia nada.
- **Itens de lista que ficaram com ponto final** quando uma emenda acrescentou itens depois deles: 46, do art. 5º,
  LXXVII ao art. 167, IX a XIII, cada um provado e atribuído à emenda que acrescentou o item seguinte.

A lista completa está em [results/faults.csv](results/faults.csv) (colunas: [results/SCHEMA.md](results/SCHEMA.md)), por
família em [results/by-family/](results/by-family/), com as contagens e o registro de mudanças em [REPORT.md](REPORT.md);
cada defeito lógico está descrito por inteiro em [LOGIC.md](LOGIC.md).

## Defeitos lógicos: os cinco tipos que a Lexifina procurou

O [texto da Lexifina sobre erros lógicos no direito americano](https://lexifina.com/blog/logical-errors-in-us-law) nomeia
cinco tipos: definições conflitantes, números conflitantes, regras conflitantes, definições circulares e condições
vazias. Aqui foram procurados com os mesmos critérios ("duas regras que não podem ser cumpridas ao mesmo tempo, sem nada
que decida qual prevalece"; "um termo com dois sentidos em âmbitos que se sobrepõem, sem regra de prioridade"; uma regra
e sua exceção, ou uma regra especial ao lado de uma geral, não é conflito) e o mesmo padrão de evidência (um defeito
achado só por leitura nunca é marcado como provado):

| tipo | na Constituição |
|---|---|
| definições conflitantes | 0 |
| números conflitantes | 2 |
| regras conflitantes (contradições) | 0 |
| definições circulares | 0 |
| condições vazias | 2 |
| lacunas (um caso que nenhum ramo alcança) | 3 |

6 deles são provados pelo núcleo do Lean sobre modelos cujas expressões e números ele lê nas palavras
oficiais. O [LOGIC.md](LOGIC.md) descreve cada um, lista cada candidato que as leituras consideraram e rejeitaram e dá os
números da varredura.

## O Código Civil e as leis penais, conferidos com a Constituição

[CROSSCHECK.md](CROSSCHECK.md) (em inglês) lê cada artigo em vigor do Código Civil e das leis penais do
[lean-brazilian-criminal-code](https://github.com/renoirvieir4/lean-brazilian-criminal-code) contra esta Constituição,
com os tipos e os padrões de evidência da Lexifina: 2.622 artigos em 26 lotes, dois leitores e um
terceiro para cada achado que os dois não compartilharam, e as decisões do Supremo Tribunal Federal pesquisadas com
fontes. Lista **24** defeitos, 12 no Código Civil e 12 nas leis penais:

| tipo | defeitos |
|---|---|
| Regras conflitantes | 10 |
| Números conflitantes | 0 |
| Definições conflitantes | 0 |
| Definições circulares | 0 |
| Condições vazias | 1 |
| Lacunas | 3 |
| Nomes obsoletos | 2 |
| Declarados inconstitucionais ou não recepcionados, ainda impressos como vigentes | 8 |

A biblioteca Lean `BrCross` importa os três projetos e prova que as palavras de cada defeito estão impressas como
vigentes onde o relatório diz, que toda citação da Constituição nos códigos cai em uma unidade em vigor, e que os
números que os códigos compartilham com a Constituição são os mesmos. As linhas estão em `results/cross/`, as leituras
em `review/cross/`.

## Números, lidos pelo núcleo

`BrConst/Quantities.lean` nomeia cada número pelo seu dispositivo e pelas palavras exatas; o núcleo confere que as
palavras estão impressas ali, lê o valor por conta própria (percentuais com decimais, frações, "avos", idades, anos,
quóruns) e prova:

- **Repartição de receitas** (art. 159, I): as seis parcelas do imposto de renda e do IPI, quatro escritas só por
  extenso, somam os 50% do caput (`cf159_shares_sum`).
- **FUNDEB** (art. 212-A, V): 10 + 10,5 + 2,5 pontos fazem os 23% da União (`cf212A_sum`); a escala de seis anos do art.
  60 do ADCT soma todo ano, cresce todo ano e termina onde está o art. 212-A (`adct60_years`, `adct60_meets_212A`).
- **Reforma tributária** (EC 132/2023): o art. 128 do ADCT reduz as alíquotas do ICMS e do ISS a 9/10, 8/10, 7/10 e
  6/10 de 2029 a 2032 (`adct128_falling`); a retenção do IBS do art. 131 do ADCT, 80%, depois 90%, depois 1/45 a menos
  por ano, termina com o seu período em 2077 (`adct131_reduction_ends_with_period`).
- **Idades**: os sete tribunais cujos membros são nomeados "com mais de trinta e cinco e menos de setenta anos" fecham a
  janela ao menos cinco anos antes da aposentadoria compulsória aos 75 (`windows_before_retirement`); as idades mínimas
  de elegibilidade descem de 35 a 18, a idade do voto (`eligibility_floor_is_voting_age`).
- **Quóruns**: maioria absoluta < três quintos < dois terços (`quorums_ladder`).
- **Faixas**: as 2 tabelas de população (arts. 29, IV e 29-A) são lidas linha a linha e cada valor em um limite
  ou ao lado dele é situado; o núcleo acha 3 valores que caem em duas faixas ou em nenhuma
  (`cf29_councillors_boundaries`, `cf29A_spending_boundaries`).

## Propósito

Conferir a Constituição como se confere software. Uma remissão ou cai num dispositivo em vigor ou não cai; as parcelas
ou somam o seu total ou não somam; uma população ou cai em exatamente uma faixa ou não cai. O núcleo do Lean decide as
questões que as palavras resolvem, e dois leitores independentes, depois um terceiro, decidem as que só a leitura
resolve. O resultado é uma lista de defeitos sobre a qual um legislador, um tribunal ou um compilador pode agir, cada um
com sua evidência e sua origem, e um corpus que qualquer um pode pesquisar e ampliar.

## Os projetos que este segue

- **Lexifina, Estados Unidos.** [Formally detecting logical errors in US law](https://lexifina.com/blog/logical-errors-in-us-law)
  e [lexifina/lean-us-law](https://github.com/lexifina/lean-us-law): o US Code e o CFR em Lean, com defeitos achados por
  prova, por programa e por leitura, relatados por família, tipo e base. Este projeto usa a sua taxonomia, os seus
  critérios para os tipos lógicos, o seu padrão de evidência e a forma dos seus relatórios.
- **Canadá.** [richardsondx/lean-canadian-law](https://github.com/richardsondx/lean-canadian-law): leis canadenses em
  Lean, com listas exatas de defeitos provadas pelo núcleo; os teoremas de "lista exata" daqui seguem esse modelo.
- **Brasil.** [lean-brazilian-civil-code](https://github.com/renoirvieir4/lean-brazilian-civil-code) e
  [lean-brazilian-criminal-code](https://github.com/renoirvieir4/lean-brazilian-criminal-code): os Códigos Civil e Penal
  pelo mesmo método; este projeto compartilha o núcleo, o analisador e o protocolo de leitura.

## Como usar

Compilar (Lean 4.23, sem Mathlib):

```sh
lake build BrConst
```

Buscar, no terminal ([tools/search.py](tools/search.py), sobre um índice SQLite FTS5 que ignora acentos):

```sh
python3 tools/search.py precatório
python3 tools/search.py aposentadoria --ins EC103
python3 tools/search.py --art CF:5
python3 tools/search.py heldUnconstitutional --field faults
```

ou na [página de busca](https://renoirvieir4.github.io/lean-brazilian-federal-constitution/) (`docs/`), ou em Lean:

```lean
import BrConst
open BrConst BrConst.Index
#eval search "precatorio"                  -- cada dispositivo que diz isso, sem acentos
#eval show! "CF:14"                        -- o artigo: títulos, dispositivos, notas
#eval figuresOf "ADCT:60"                  -- seus números em algarismos e por extenso, conferidos pelo núcleo
#eval citedBy "CF:100"                     -- quem cita o art. 100
#eval faultsOf "CF:29-A"                   -- seus defeitos, com a origem
#eval pctValue "21,5% (vinte e um inteiros e cinco décimos por cento)"   -- some 21500
```

Cada artigo tem uma página em [index/artigos/](index/artigos/) (`artigos/CF/5.md`, `artigos/ADCT/107-A.md`,
`artigos/EC103/20.md`); [index/emendas.md](index/emendas.md) lista cada emenda e os seus artigos próprios;
[index/financas-publicas.md](index/financas-publicas.md) reúne finanças públicas, ordem econômica, seguridade social e as
transições.

## O que foi formalizado

| diploma | artigos | dispositivos |
|---|---|---|
| Constituição da República Federativa do Brasil de 1988 | 278 | 2.737 |
| Ato das Disposições Constitucionais Transitórias | 150 | 723 |
| os artigos próprios das 148 emendas (transições, vigência, revogações) | 375 | 1.245 |

1.040 artigos e 4.705 dispositivos ao todo, como compilados pela Presidência da República (Planalto) em 9 de
dezembro de 2026, até a EC 142, de 3 de dezembro de 2026; o SHA-256 de cada página lida está em `data/corpus.json`. Os
artigos de emenda que só escrevem texto na Constituição (237) ficam com a sua frase de abertura, para que as
remissões a eles se resolvam; o texto que escrevem é lido onde está.

## Como a conferência funciona

1. **Estrutura.** O analisador (`tools/parse.py`) lê a página da Presidência com todas as redações (as superadas,
   tachadas, são descartadas), o ADCT na mesma página e a página de cada emenda; as notas de alteração, o texto tachado,
   os dispositivos com letra ("V-A", "§ 2º-A") e os impressos sem travessão ou sem sinal. A numeração é conferida contra
   a LC 95/1998 e as convenções do próprio texto: designações em sequência, ordinais, sinais e itens de lista que
   terminam com ponto final embora outro item os siga (`check_listStop`), tudo provado.
2. **Remissões.** 1.582 remissões dentro do corpus (2.085 dispositivos citados, 769 entre a
   Constituição, o ADCT e as emendas) são lidas e resolvidas; o núcleo prova a lista exata das que falham
   (29). Os segundos leitores conferiram as leituras da máquina; 41 foram corrigidas a partir
   dos seus registros.
3. **Números e quantidades.** Todo número escrito em algarismos e por extenso (687) concorda, provado, salvo um
   cujo parêntese engole a unidade; partilhas, cronogramas, idades, quóruns e tabelas de faixas são lidos e conferidos
   pelo núcleo.
4. **Normas.** 4.552 normas tipadas, um leitor (Claude Haiku 5.5) e um segundo (Claude Opus 5.5); o núcleo prova que
   cada norma está num dispositivo em vigor, cita as suas palavras exatas, remete a dispositivos que existem, e que todo
   dispositivo em vigor está coberto.
5. **Defeitos.** Das verificações do núcleo, de programas (autorremissões, espaçamento, decisões do STF), das duas
   leituras e da varredura dos cinco tipos lógicos, cada um com a sua evidência.

## Resultados

177 defeitos: 122 da Constituição, 55 da compilação; pela evidência, 97 provados,
27 mecânicos, 53 por leitura. Por família (todos): remissão 45, numeração
4, redação 115, lógica 7, desatualização 6. A tabela, com cada
contagem por tipo e base, está no [REPORT.md](REPORT.md).

## Lei ou implementação?

Cada defeito foi rastreado até a origem das suas palavras:

1. **O analisador leu a página certo**: as palavras de cada dispositivo estão na página de onde foram lidas,
   4.608 de 4.608 (`tools/audit_units.py`, `results/unit-audit.json`).
2. **A compilação é a Constituição**: cada dispositivo sem nota de alteração foi procurado na Constituição ou no ADCT de
   1988 como publicados no DOU: 1.585 de 1.609 batem palavra por palavra; os demais diferem na grafia, por
   uma emenda que reescreveu um dispositivo vizinho, ou por uma palavra que a compilação mudou sem nota.
3. **As palavras de cada defeito foram procuradas** no texto que as escreveu: o DOU de 1988 para o texto original, a
   emenda como publicada (a transcrição do DOU pela Câmara dos Deputados, ou a página da emenda) para o texto alterado.
   Achadas ali, o defeito é da Constituição; achadas só na compilação, da compilação. Resultado: **122 da
   Constituição, 55 da compilação, nenhum da implementação** (um defeito rastreado à leitura deste projeto
   interrompe a compilação).

## Modelos

4.352 dispositivos em vigor: 3.902 codificados certo, 450 corrigidos; dos defeitos que o
primeiro leitor apontou, 41 confirmados e 10 rejeitados; o segundo acrescentou
52, dos quais o terceiro confirmou 37 e rejeitou 1, e 14
repetem um defeito que um programa prova no mesmo dispositivo (registrado com essa prova). Remissões lidas pela
máquina que os segundos leitores acharam erradas: 68.

## Busca e índice

- [index/](index/): uma página por artigo (1.040), os sumários, as emendas, as finanças públicas, os números e os
  defeitos; `index/search.jsonl` e `index/constituicao.sqlite` (FTS5, acentos ignorados).
- [Página de busca](https://renoirvieir4.github.io/lean-brazilian-federal-constitution/) (`docs/`).
- Em Lean: `BrConst.Index` (`search`, `searchIn`, `show!`, `citedBy`, `cites`, `rulesOf`, `faultsOf`, `figuresOf`).

## Compilação

```sh
sh tools/build-all.sh   # analisa, resolve, gera, compila, procura sorry, lista os axiomas, escreve os relatórios
```

Nenhum teorema principal depende de axioma além dos padrões do Lean (propext, Quot.sound, Classical.choice); a maioria
são provas `decide +kernel`, que não dependem de nenhum. Sem `sorry`, `admit` nem `native_decide`.

## Fontes

- A Constituição, compilada pela Presidência: <https://www.planalto.gov.br/ccivil_03/constituicao/constituicao.htm> e o
  texto vigente <https://www.planalto.gov.br/ccivil_03/constituicao/ConstituicaoCompilado.htm>.
- Cada emenda: <https://www.planalto.gov.br/ccivil_03/constituicao/Emendas/Emc/> (e `ECR/`).
- A Constituição e o ADCT como publicados em 1988, e emendas como publicadas, na Legislação Informatizada da Câmara dos
  Deputados (`data/source2/`).
- Decisões: as do Supremo Tribunal Federal como os registros do Senado e da Câmara as publicam, citadas em cada defeito.

## Limites

- O corpus é o texto: a Constituição, o ADCT e os artigos próprios das emendas. Leis complementares, regimentos e
  jurisprudência ficam fora, salvo as declarações de inconstitucionalidade citadas como defeitos.
- Um dispositivo que o STF declarou inconstitucional é defeito só onde o registro da decisão, como publicado, o nomeia;
  as páginas do próprio STF recusam leitura automatizada, e por isso uma decisão (art. 107-A do ADCT) se apoia no relato
  do acórdão feito pela OAB.
- As regras transitórias do ADCT e das emendas cujo período terminou estão exauridas por desenho e não contam como
  defeitos; a verificação de prazo vencido vale só para o texto permanente.
- As normas tipadas são leituras, conferidas por um segundo leitor; não são provas de sentido.
