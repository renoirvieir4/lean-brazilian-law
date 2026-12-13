# Código Penal brasileiro em Lean

[![Verificação em Lean](https://github.com/renoirvieir4/lean-brazilian-criminal-code/actions/workflows/lean.yml/badge.svg?branch=main&event=push)](https://github.com/renoirvieir4/lean-brazilian-criminal-code/actions/workflows/lean.yml)

**The Brazilian Criminal Code and the white-collar crime laws in Lean.** O Código Penal brasileiro (Decreto-Lei nº 2.848,
de 7 de dezembro de 1940) e as leis de crimes de colarinho branco, financeiros e de lavagem de dinheiro, escritos em
Lean 4, para que um verificador de provas confira o que a lei diz de si mesma e encontre onde ela falha.

Cada artigo e cada dispositivo abaixo dele (caput, incisos, alíneas, parágrafos e cada linha de pena, "Pena - reclusão,
de 2 (dois) a 8 (oito) anos, e multa") é um valor Lean: suas palavras, sua rubrica, as notas de alteração que a
compilação oficial imprime ao lado e se está em vigor, revogado ou vetado. Cada remissão é lida e resolvida, dentro de
cada lei e entre leis, e o núcleo prova exatamente quais apontam para o nada ou para norma que já não vigora. **Cada pena
é lida pelo próprio núcleo do Lean a partir das palavras da lei**, e o que decorre dela (prescrição, Juizado, suspensão
condicional do processo, acordo de não persecução penal, prisão preventiva) é calculado e provado. Cada dispositivo em
vigor é codificado em normas tipadas (crimes, alterações de pena, extinções de punibilidade, deveres, definições...) por
um leitor e conferido por um segundo. Os defeitos são listados com sua evidência, na forma dos relatórios da Lexifina, e
com sua origem: a lei, ou a compilação que a Presidência publica.

Este é o segundo projeto do gênero para o direito brasileiro, depois do
[lean-brazilian-civil-code](https://github.com/renoirvieir4/lean-brazilian-civil-code).

*Read in English: [README.md](README.md).*

**A [Constituição Federal](https://github.com/renoirvieir4/lean-brazilian-federal-constitution) rege o modelo.**
O projeto importa uma revisão fixa da Constituição. O Lean verifica, em cada compilação,
[provas de compatibilidade](BrPenal/Compatibility.lean) sobre a legalidade penal, a retroatividade, a idade e os limites da prescrição.
Use [`compatibility` e `review`](CASES.md) para comparar dispositivos e consultar as 12 ocorrências
registradas. Em caso de conflito direto na mesma situação, prevalece a regra constitucional.
A análise cobre as regras modeladas.

## Regras executáveis e raciocínio em Lean

Examine a proposta de acordo de não persecução penal, a substituição da pena, o saldo na conversão
ou um prazo de prescrição. O exemplo aplica o saldo mínimo de 30 dias após o desconto do tempo cumprido.

```sh
lake exe cases '{"balance":{"imposedDays":360,"servedDays":340}}'
lake exe cases
lake test
```

O primeiro comando avalia um caso. O segundo mostra entradas e saídas para cada consulta. O terceiro
verifica os [exemplos de teste](BrPenal/Cases/Tests.lean). O modelo distingue fato ausente (`missing`),
juízo pendente (`review`) e condição não satisfeita (`blocked`). A interpretação e os fatos cabem ao leitor.

O [guia de casos](CASES.md) relaciona o código às rotas do [Lean Law Map](https://lszoszk.github.io/lean-law-map/).
Além da estrutura (A), há funções com provas para todas as entradas (B), regras com exceções (C)
e provas de lógica deôntica sobre dever, permissão e proibição (D).

## Inconsistências encontradas na lei

**{{faultsLaw}} inconsistências na própria lei**, cada uma conferida com o texto como promulgado (o Código como publicado
no Diário Oficial da União em 1940, as Leis 8.137/1990 e 1.521/1951 como publicadas, ou a lei de alteração que escreveu
as palavras), e **mais {{faultsComp}} só na compilação oficial**. Nenhuma é artefato deste projeto (ver
[Lei ou implementação?](#lei-ou-implementação)). Por família, na lei: {{law_reference}} remissões que não levam aonde
deveriam, {{law_numbering}} defeitos de numeração, {{law_wording}} erros de redação, {{law_logic}} defeitos lógicos e
{{law_outdated}} dispositivos desatualizados. Os que mudam o que a lei faz:

- **Os crimes em licitações estão no Código duas vezes, com penas diferentes.** A Lei 14.133/2021 acrescentou um capítulo
  de crimes em licitações e contratos (arts. 337-E a 337-P) e deixou em vigor os artigos de 1940 sobre os mesmos atos.
  Afastar licitante por violência, grave ameaça, fraude ou oferecimento de vantagem é detenção de seis meses a dois
  anos, ou multa, pelo art. 335, e reclusão de três a cinco anos e multa pelo art. 337-K; o licitante que se abstém em
  razão da vantagem oferecida, idem (art. 335, parágrafo único, contra art. 337-K, parágrafo único); impedir, perturbar
  ou fraudar a licitação, seis meses a dois anos ou multa (art. 335) contra seis meses a três anos e multa (art. 337-I);
  devassar o sigilo de proposta, três meses a um ano (art. 326) contra dois a três anos (art. 337-J). Nenhum dos textos
  diz qual se aplica.
- **Sonegação fiscal e crimes contra o consumidor, duas vezes.** A mesma declaração tributária falsa ou omitida é crime da
  Lei 4.729/1965, art. 1º, I (seis meses a dois anos e multa de duas a cinco vezes o tributo, ou só multa para o
  primário) e da Lei 8.137/1990, art. 2º, I (seis meses a dois anos e multa em dias-multa). Três crimes contra o
  consumidor estão impressos quase com as mesmas palavras na Lei 1.521/1951, art. 2º, II, III e V e na Lei 8.137/1990,
  art. 7º, I a III, com penas diferentes.
- **Um piso de multa acima do teto** (art. 337-P, provado em Lean): a multa dos crimes em licitações segue a metodologia
  de dias-multa do Código e não pode ser inferior a 2% do contrato; a metodologia limita qualquer multa a 5.400 salários
  mínimos, então, para contrato acima de 270.000 salários mínimos, nenhuma multa cumpre as duas regras.
- **Uma restrição que não restringe nada** (art. 213, § 1º, provado em Lean): o estupro tem pena de 8 a 12 anos, em vez
  de 6 a 10, "se a vítima é menor de 18 (dezoito) ou maior de 14 (catorze) anos". Unidos por "ou", os limites valem para
  qualquer idade; o Código escreve a mesma faixa com "e" nos arts. 218-B, 227 e 230.
- **Dois limites para a mesma substituição** (provado em Lean): as restritivas de direitos substituem a pena privativa
  inferior a um ano pelo art. 54 e até quatro anos pelo art. 44, I; a multa substitui a de até seis meses pelo art. 60,
  § 2º e a de até um ano pelo art. 44, § 2º. A Lei 9.714/1998 reescreveu o art. 44 e deixou os arts. 54 e 60 como estavam.
- **Dano mais grave, pena mais leve** (art. 129, § 13): a lesão contra a mulher por razões da condição do sexo feminino
  tem pena de 2 a 5 anos, e as palavras alcançam também as formas graves (o § 8º-A precisou excetuar uma delas do mesmo
  "a lesão"); para a lesão que causa incapacidade permanente (§ 2º, 2 a 8) ou morte (§ 3º, 4 a 12), o parágrafo
  posterior traz a pena menor, e nada resolve, como o § 10 resolve para o parágrafo da violência doméstica, de mesma
  redação.
- **Dois aumentos para a mesma circunstância** (art. 226, provado em Lean): o crime contra a dignidade sexual cometido por
  duas ou mais pessoas tem a pena aumentada de quarta parte (I) e de um terço a dois terços (IV, a); as frações não se
  sobrepõem.
- **Remissões a dispositivos que já não existem** (provadas): o art. 58, parágrafo único, remete ao parágrafo único do
  art. 44, que a Lei 9.714/1998 substituiu; o art. 147-A remete ao art. 121, § 2º-A, revogado em 2024; a Lei 8.137, art.
  9º, II, aos seus arts. 5º e 6º, revogados em 2011; a Lei 1.521, art. 6º, ao "art. 69, IV" do Código, que desde 1984
  não tem incisos.
- **Multas em moedas que já não existem.** A Lei 8.137/1990 fixa o dia-multa e suas multas em BTN, índice extinto cinco
  semanas depois da lei; a Lei 8.176, de 8 de fevereiro de 1991, fixa seu dia-multa em BTN, extinto uma semana antes; a
  Lei 1.521/1951 fixa elementares de crimes em cruzeiros ("desde que a importância exceda de quinze cruzeiros").
- **Um dispositivo declarado inconstitucional, ainda impresso como vigente**: a Lei 9.613, art. 17-D (afastamento
  automático do servidor indiciado), derrubado pelo Supremo Tribunal Federal na ADI 4.911 (2020).

A lista completa está em [results/faults.csv](results/faults.csv), nas colunas dos relatórios da Lexifina
([results/SCHEMA.md](results/SCHEMA.md)); os defeitos lógicos são descritos um a um em [LOGIC.md](LOGIC.md) (em
inglês); contagens e mudanças em [REPORT.md](REPORT.md).

## Crimes de colarinho branco, financeiros e de lavagem de dinheiro

O corpus traz, ao lado do Código, todas as leis com que o Brasil persegue o crime de colarinho branco: a Lei 7.492/1986
(sistema financeiro), a Lei 9.613/1998 (lavagem de dinheiro), a Lei 8.137/1990 (ordem tributária e econômica, relações
de consumo), a Lei 6.385/1976, arts. 27-C a 27-F (manipulação de mercado, uso indevido de informação privilegiada,
exercício irregular), a Lei 12.850/2013 (organizações criminosas), a Lei 8.176/1991 (ordem econômica, combustíveis), a
Lei 1.521/1951 (economia popular, usura), a Lei 4.729/1965 (sonegação fiscal) e a Lei 12.846/2013 (Lei Anticorrupção:
responsabilidade das pessoas jurídicas). Foram lidas em lotes próprios, cujos leitores também compararam cada crime com
os crimes afins das outras leis (`review/rules/WHITECOLLAR.md`), e cada conflito de mesma conduta passou pelo teste da
Lexifina: dois dispositivos que se aplicam a um mesmo ato, sem nada que decida qual.

**Cada pena de colarinho branco, com o que decorre dela, provada.** O
[index/colarinho-branco.md](index/colarinho-branco.md) lista as {{whiteCollar}} penas dessas leis e dos crimes do Código
contra a administração pública e a fé pública: faixa, multa, prazo prescricional (art. 109), menor potencial ofensivo
(Lei 9.099, art. 61), suspensão condicional do processo (art. 89), pena mínima inferior a quatro anos para o acordo de
não persecução penal (CPP, art. 28-A) e máxima superior a quatro anos para a prisão preventiva (CPP, art. 313, I). O
teorema `BrPenal.whiteCollar_table` prova a tabela inteira: o núcleo lê cada pena nas palavras e aplica o limite de
cada lei, cujas próprias palavras ele também confere.

**{{wcFaults}} defeitos nas leis especiais** ({{wcFaultsLaw}} da própria lei), entre eles os conflitos de mesma conduta e
as moedas extintas acima, a lacuna da Lei 9.613, art. 4º-A, § 5º (bens apreendidos: o destino do depósito está previsto
após a condenação e após a absolvição que extingue a punibilidade, não após a absolvição comum), o seu § 12 remetendo a
"entidades a que se refere o caput" quando o caput não nomeia nenhuma, e o crime de "quadrilha" ainda nomeado nas Leis
7.492 e 8.137, embora a Lei 12.850/2013 o tenha renomeado "associação criminosa". Os candidatos entre leis que não
passaram no teste estão nos registros da segunda leitura (`review/rules/review/`) e no [LOGIC.md](LOGIC.md), cada um com a
razão: o crime contra o sistema financeiro que exige instituição financeira ou seus administradores, o crime tributário que
exige o resultado, a lei especial que diz que se soma ao Código.

## Defeitos lógicos: os cinco tipos que a Lexifina procurou

Definições conflitantes, números conflitantes, normas conflitantes, definições circulares e condições vazias, procurados
em todo o corpus com os critérios e a evidência da Lexifina, e descritos um a um no **[LOGIC.md](LOGIC.md)**:

| tipo | encontrados | provados em Lean |
|---|---|---|
| definições conflitantes | {{k_conflictingDefinition}} | |
| números conflitantes | {{k_conflictingFigures}} | arts. 54/44, 60/44, 226 |
| normas conflitantes (contradições) | {{k_contradiction}} | art. 337-P |
| definições circulares | {{k_circular}} | |
| condições vazias | {{k_vacuousCondition}} | art. 213, § 1º |
| lacunas (caso que nenhum ramo alcança) | {{k_gap}} | |

Foram achados de dois modos: lendo cada dispositivo (dois leitores, e um terceiro para o que o segundo acrescentou), e
por uma varredura ([tools/logic_sweep.py](tools/logic_sweep.py)) que reuniu toda definição, todo par de normas ou de
crimes sobre o mesmo assunto com números diferentes ou força oposta e toda condição com limite, para um primeiro e um
segundo leitor julgarem. Como a Lexifina constatou, *um padrão não é um erro*: a maioria dos candidatos era uma regra e
sua exceção, ou um crime especial ao lado de um geral, e o [LOGIC.md](LOGIC.md) os lista com a razão de cada rejeição.

## As penas, lidas pelo núcleo

O núcleo lê cada pena do corpus ({{penalties}}: {{custodial}} privativas de liberdade, o resto só multa ou pena por
remissão) nas palavras do seu dispositivo (`Sanction.read`, em
[BrPenal/Kernel/Penalty.lean](BrPenal/Kernel/Penalty.lean)): a espécie, o mínimo e o máximo, a multa. As tabelas em
`BrPenal/Penalties/` são provadas entrada a entrada, de modo que nada nelas depende do programa que as escreveu. Além
disso:

- **As seis faixas do art. 109 cobrem todo máximo e nunca se sobrepõem** (`art109_partition`, para todo máximo, por
  `omega`), e `prescricao` dá o prazo de cada faixa. Das penas privativas, {{presc20}} prescrevem em 20 anos, {{presc16}}
  em 16, {{presc12}} em 12, {{presc8}} em 8, {{presc4}} em 4 e {{presc3}} em 3.
- **Limites**: {{menorPotencial}} são de menor potencial ofensivo (máxima não superior a dois anos), {{suspensao}} admitem a
  suspensão condicional do processo (mínima não superior a um ano), {{anpp}} têm mínima inferior a quatro anos (o limite
  do acordo de não persecução) e {{preventiva}} máxima superior a quatro anos (o da preventiva). O núcleo confere cada
  limite nas palavras do art. 109, da Lei 9.099, arts. 61 e 89, e do CPP, arts. 28-A e 313.
- **As faixas vão do menor ao maior**, e **nenhuma forma qualificada é mais branda que a base** ({{qualifiedChecked}}
  conferidas) **nem forma culposa mais grave** ({{negligentChecked}} conferidas), provado.

## Propósito

Conferir a lei como se confere software. Uma remissão cai num dispositivo em vigor ou não cai; uma pena cabe numa faixa
de prescrição ou não cabe; dois dispositivos dão ou não dão duas penas ao mesmo ato. O núcleo do Lean decide as
questões que as palavras resolvem, e dois leitores independentes, depois um terceiro, decidem as que só a leitura pode
decidir. O resultado é uma lista de defeitos sobre a qual o legislador, os tribunais ou quem compila a lei podem agir,
cada um com sua evidência e sua origem, e um corpus que qualquer um pode pesquisar e ampliar.

## Os projetos que este segue

- **Lexifina, Estados Unidos.** [Formally detecting logical errors in US law](https://lexifina.com/blog/logical-errors-in-us-law)
  e [lexifina/lean-us-law](https://github.com/lexifina/lean-us-law): o US Code e o CFR em Lean, com defeitos achados por
  prova, por programa e por leitura, relatados por família, tipo e base. Este projeto usa sua taxonomia, seus critérios
  para os tipos lógicos, seu padrão de evidência (um defeito só de leitura nunca é marcado como provado) e a forma de
  seus relatórios.
- **Canadá.** [richardsondx/lean-canadian-law](https://github.com/richardsondx/lean-canadian-law): leis canadenses em
  Lean, com listas exatas de defeitos provadas pelo núcleo; os teoremas de "lista exata" daqui seguem esse modelo.
- **Brasil, direito civil.** [lean-brazilian-civil-code](https://github.com/renoirvieir4/lean-brazilian-civil-code): o
  Código Civil pelo mesmo método; este projeto partilha seu núcleo, seu analisador e seu protocolo de leitura.

## Como usar

Compilar (Lean 4.23, sem Mathlib):

```sh
lake build BrPenal
```

Buscar, pelo terminal ([tools/search.py](tools/search.py), sobre um índice SQLite FTS5 que ignora acentos):

```sh
python3 tools/search.py lavagem
python3 tools/search.py "instituição financeira" --ins L7492
python3 tools/search.py --art L9613:1
python3 tools/search.py staleName --field faults
```

ou na página de busca (`docs/`, servida pelo GitHub Pages), ou em Lean:

```lean
import BrPenal
open BrPenal BrPenal.Index
#eval search "instituicao financeira"      -- todo dispositivo que o diz, sem acentos
#eval show! "L9613:1"                      -- o artigo: títulos, dispositivos, notas
#eval penaltyOf "L7492:4"                  -- suas penas: faixa, multa, prescrição, limites
#eval citedBy "CP:44"                      -- quem remete ao art. 44 do Código
#eval faultsOf "L8137:9"                   -- seus defeitos, com a origem
#eval (Sanction.read "reclusão, de 3 (três) a 10 (dez) anos, e multa.")
#eval prescricao (10 * year)              -- 16
```

Cada artigo tem uma página em [index/artigos/](index/artigos/) (`artigos/CP/121.md`, `artigos/L9613/1.md`).

## Organização do repositório

| caminho | o quê |
|---|---|
| `BrPenal/Kernel/` | o núcleo escrito à mão: dispositivos, lugares, remissões, numeração, penas (`Penalty.lean`), tipos de defeito e evidência, normas |
| `BrPenal/Data/`, `BrPenal/Corpus.lean` | cada diploma como valores Lean, e o corpus (gerados) |
| `BrPenal/Refs.lean`, `Checks.lean`, `Figures.lean`, `Faults.lean` | remissões, numeração, números, defeitos, com seus teoremas (gerados) |
| `BrPenal/Penalties/`, `BrPenal/Penalties.lean` | cada pena lida, as consequências, a tabela de colarinho branco (gerados) |
| `BrPenal/Rules/` | a camada de normas, um módulo por lote (gerado de `review/rules/out/`) |
| `BrPenal/Logic.lean` | modelos que provam os conflitos aritméticos (arts. 213, 337-P, 44/54/60, 226, 109) |
| `BrPenal/Index.lean` | busca e consulta em Lean |
| `tools/` | o analisador, o localizador de remissões, os geradores, as verificações, os relatórios, o script de compilação |
| `data/` | as páginas de origem, o corpus analisado, as remissões e suas correções, os defeitos curados |
| `data/source2/` | as fontes independentes usadas para conferir cada defeito: os textos promulgados, as leis de alteração |
| `review/rules/` | a leitura: especificação, protocolo de colarinho branco, entradas, codificações, registros da segunda leitura |
| `review/logic/` | a varredura dos cinco tipos lógicos: especificação, candidatos, primeira, segunda e terceira leituras |
| `results/` | os defeitos nas colunas da Lexifina, por família, a família lógica, contagens, penas, auditorias |
| `index/`, `docs/` | o índice em texto (uma página por artigo, a tabela de colarinho branco, os defeitos) e a página de busca |
| `REPORT.md`, `LOGIC.md` | contagens e mudanças; cada defeito lógico descrito por inteiro |

## O que foi formalizado

| diploma | artigos | dispositivos |
|---|---|---|
| Código Penal (Decreto-Lei nº 2.848/1940) | 434 | 1.704 |
| Lei 7.492/1986, crimes contra o sistema financeiro | 35 | 85 |
| Lei 9.613/1998, lavagem de dinheiro | 28 | 159 |
| Lei 8.137/1990, ordem tributária e econômica, relações de consumo | 23 | 91 |
| Lei 6.385/1976, arts. 27-C a 27-F (mercado de capitais) | 4 | 10 |
| Lei 12.850/2013, organizações criminosas | 36 | 172 |
| Lei 8.176/1991, ordem econômica | 10 | 26 |
| Lei 1.521/1951, economia popular | 34 | 91 |
| Lei 4.729/1965, sonegação fiscal | 12 | 31 |
| Lei 12.846/2013, Lei Anticorrupção | 31 | 116 |
| Lei 9.099/1995, arts. 61 e 89; CPP, arts. 28-A e 313 (limites) | 4 | 46 |

{{articles}} artigos e {{units}} dispositivos ao todo, cada um como compilado pela Presidência da República (Planalto),
com o SHA-256 de cada página lida registrado em `data/corpus.json`.

## Como a verificação funciona

1. **Estrutura.** O analisador (`tools/parse.py`) lê cada página compilada: artigos, dispositivos, rubricas, linhas de
   pena, notas de alteração, texto riscado (descartado), redação de medida provisória que caducou (descartada), texto que
   um artigo cita como nova redação de outra lei (mantido nesse artigo). A numeração é conferida em Lean: nenhuma
   designação pulada ou repetida, as formas da LC 95/1998.
2. **Remissões.** {{refsChecked}} remissões dentro do corpus ({{refsTargets}} dispositivos citados, {{refsAcross}} entre
   leis) são lidas e resolvidas; o núcleo prova a lista exata das que falham ({{refsFailing}}). Os segundos leitores
   conferiram as leituras da máquina; {{refsCorrected}} foram corrigidas a partir de seus registros.
3. **Penas.** Lidas pelo núcleo nas palavras, como acima.
4. **Números.** Todo número impresso em algarismos e por extenso ({{figures}}) confere, provado; dois cujo parêntese
   abrange mais que o número são defeitos.
5. **Normas.** {{rules}} normas tipadas, um leitor (Claude Haiku 5.5) e um segundo (Claude Opus 5.5); o núcleo prova que
   cada norma está num dispositivo em vigor, cita suas palavras exatamente, remete a dispositivos que existem, e que
   todo dispositivo em vigor está coberto.
6. **Defeitos.** Cada um com sua evidência (`proved`, `mechanical` ou `reading`, como nos relatórios da Lexifina),
   conferido em Lean (`faults_ok`), e com sua origem.
7. **Lógica.** A varredura e os modelos acima.

## Resultados

{{faults}} defeitos: {{faultsLaw}} da lei, {{faultsComp}} da compilação; por evidência, {{proved}} provados,
{{mechanical}} mecânicos, {{reading}} por leitura. Por família (todos): remissão {{all_reference}}, numeração
{{all_numbering}}, redação {{all_wording}}, lógica {{all_logic}}, desatualização {{all_outdated}}. A tabela, com cada
contagem por tipo e base, está no [REPORT.md](REPORT.md); cada defeito em [results/faults.csv](results/faults.csv) e, por
diploma, em [index/defeitos.md](index/defeitos.md).

## Lei ou implementação?

Cada defeito foi conferido em fontes que o analisador nunca leu (`tools/verify_faults.py`, resultado em
`results/fault-origin.json`, fontes em `data/source2/`):

1. **O analisador lê a página.** As palavras de cada dispositivo, como analisadas, estão na página de onde foram lidas:
   {{pageFound}} de {{pageUnits}} (`tools/audit_units.py`, `results/unit-audit.json`).
2. **A página e a lei.** Os dispositivos sem nota do Código, da Lei 8.137 e da Lei 1.521 foram comparados com os textos
   do DOU (a Parte Geral do Código com a Lei 7.209/1984, que a reescreveu): {{douFound}} de {{douUnits}} conferem palavra
   por palavra (salvo acentos e pontuação); os demais estão listados com a diferença: valores de multa que a compilação
   suprimiu como mandou a Lei 7.209/1984, art. 2º, números por extenso, reformas ortográficas e algumas redações que
   diferem do texto do DOU.
3. **As palavras de cada defeito** foram procuradas no texto que as escreveu: a lei de alteração nomeada nas notas do
   dispositivo, ou o diploma como promulgado. Achadas lá, o defeito é da lei; só na compilação, é da compilação. Quando as
   palavras foram promulgadas mas uma lei posterior as cancelou (os valores de multa de 1940 e 1951) e a compilação ainda
   as imprime, o defeito é da compilação. Resultado: **{{faultsLaw}} da lei, {{faultsComp}} da compilação, nenhum da
   implementação.** Entre os da compilação estão o art. 43 listando "limitação de fim de semana" duas vezes (a Lei
   9.714/1998 tornou o inciso III "(VETADO)"), a pena do homicídio impressa duas vezes e erros que o texto do DOU não tem.
4. **Defeitos da implementação achados e corrigidos**: a auditoria e os leitores acharam um localizador de remissões que
   tomava "§ 3º-A" por "§ 3º" e não via lei nomeada em minúsculas, uma forma de pena no texto que o leitor de penas pulava
   ("incorre na pena de detenção"), um parêntese duplicado em volta de nota editorial lido como da lei, e dois
   dispositivos guardados com acentos decompostos; todos corrigidos, e nenhum está na lista de defeitos.

## Modelos

Claude Haiku 5.5 (primeira leitura) e Claude Opus 5.5 (segunda e terceira), ambos em esforço extra-alto. Segunda leitura
dos {{reviewUnits}} dispositivos em vigor: {{reviewOk}} codificados certo, {{reviewFixed}} corrigidos; dos defeitos que o
primeiro leitor apontou, {{reviewConfirmed}} confirmados e {{reviewRejected}} rejeitados; o segundo acrescentou
{{reviewAdded}}, dos quais o terceiro confirmou {{thirdConfirmed}} e rejeitou {{thirdRejected}}. Remissões lidas pela
máquina que os segundos leitores acharam erradas: {{wrongCitations}}.

## Busca e índice

[index/](index/): uma página por artigo (texto, pena e consequências, remissões nos dois sentidos, normas, defeitos com a
origem), um sumário por diploma, a tabela de colarinho branco, todos os defeitos; `index/search.jsonl` e
`index/penal.sqlite` (FTS5, acentos ignorados); a página de busca em `docs/`; `BrPenal.Index` em Lean.

## Compilação

```sh
sh tools/build-all.sh     # analisar, resolver, gerar, compilar, procurar sorry, listar axiomas, escrever os relatórios
```

Nenhuma prova usa `sorry`, `admit` ou `native_decide` (`tools/no_sorry.py`); `tools/axioms.lean` lista os axiomas de
cada teorema principal: as verificações do núcleo (`decide +kernel`) não usam nenhum ou só `propext`, as provas
aritméticas (`omega`) os axiomas padrão do Lean, `propext`, `Quot.sound` e `Classical.choice`. As leituras não são refeitas pela compilação: o que produziram são dados (`review/`). Passo
a passo: [REPRODUCE.pt-BR.md](REPRODUCE.pt-BR.md).

## Fontes

Os textos compilados da Presidência da República (www.planalto.gov.br/ccivil_03), lidos em 8 de dezembro de 2026: o
Código Penal, as Leis 7.492, 9.613, 8.137, 6.385, 12.850, 8.176, 1.521, 4.729, 12.846, 9.099 e o Código de Processo Penal.
Os textos promulgados usados para conferir as origens: as transcrições do DOU pela Câmara dos Deputados (o Código Penal
de 1940, as Leis 8.137 e 1.521) e as leis de alteração no site da Presidência (data/source2/).

## Limites

- **O corpus são as leis acima.** Outras leis penais (drogas, meio ambiente, Lei de Contravenções Penais, crimes do ECA)
  não estão nele; uma remissão a elas é registrada como externa e não conferida. Um intervalo de remissão ("arts. 4º a
  7º") é conferido nas duas pontas.
- **Leituras são leituras.** Um defeito achado por leitura é listado quando dois leitores concordam; o núcleo prova que
  as palavras estão lá, não que os leitores têm razão. O mesmo vale para as normas tipadas.
- **Tabelas de penas.** Uma linha com várias faixas (uma por caso, "se o documento é público ... se o documento é particular")
  guarda todas, e as consequências usam o maior máximo e o menor mínimo entre elas; cada linha tem um modo de multa; uma
  pena fixada por remissão a outra ("a cominada à falsificação") não é calculada. As consequências usam só a pena
  cominada. Nos modelos de casos, a prescrição exige a escolha da faixa aplicável e o acordo de não persecução
  exige fatos adicionais.
- **Decisões judiciais foram curadas, não levantadas.** Uma está registrada (ADI 4.911). Decisões que dão a um
  dispositivo interpretação conforme sem derrubá-lo não são defeitos.
- **Compilação, não o DOU.** O corpus é o texto compilado; os textos do DOU serviram para conferir as origens.
