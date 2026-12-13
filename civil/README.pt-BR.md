# O Código Civil brasileiro em Lean

> Execute os comandos `lake` na [raiz do projeto](../README.md) e os scripts de dados neste diretório.

[![Verificação em Lean](https://github.com/renoirvieir4/lean-brazilian-law/actions/workflows/lean.yml/badge.svg?branch=main&event=push)](https://github.com/renoirvieir4/lean-brazilian-law/actions/workflows/lean.yml)

**Lean Brazilian Civil Code.** O Código Civil, Lei nº 10.406, de 10 de janeiro de 2002, escrito em Lean 4, para que
um verificador de provas confira o que o Código diz sobre si mesmo e encontre onde ele falha.

Cada artigo e cada dispositivo abaixo dele (caput, incisos, alíneas, parágrafo único, parágrafos) é um valor em
Lean: suas palavras, as notas de alteração que a compilação oficial imprime ao lado dele e sua situação (vigente,
revogado ou vetado). Cada remissão do texto foi lida e resolvida, e o núcleo do Lean prova exatamente quais remetem
a nada ou a dispositivo que não está mais em vigor. Cada dispositivo vigente foi codificado como normas tipadas
(deveres, proibições, permissões, definições, invalidades...), por um leitor e revisto por um segundo. Os defeitos
estão listados com sua evidência e, quando a compilação o registra, com a lei que os introduziu.

*Read in English: [README.md](README.md).*

**A [Constituição Federal](../constitution/) rege o modelo.**
Os dois códigos importam a Constituição local. O Lean verifica, em cada compilação,
[provas de compatibilidade](BrLaw/Compatibility.lean) sobre as condições de usucapião urbana e rural e a proteção dos imóveis públicos.
Use [`compatibility` e `review`](CASES.md) para comparar dispositivos e consultar as 12 ocorrências
registradas. Em caso de conflito direto na mesma situação, prevalece a regra constitucional.
A análise cobre as regras modeladas.

## Regras executáveis e raciocínio em Lean

Calcule o prazo de uma pretensão, confira a cláusula penal ou o aviso prévio e teste uma modalidade
de usucapião. No exemplo de aluguéis, após dois anos computáveis, resta um ano no modelo.

```sh
lake exe law civil '{"prescription":{"claim":"rent","creditedYears":2}}'
lake exe law civil
lake test
```

O primeiro comando avalia um caso. O segundo mostra entradas e saídas para cada consulta. O terceiro
verifica os [exemplos de teste](BrLaw/Cases/Tests.lean). O modelo distingue fato ausente (`missing`),
juízo pendente (`review`) e condição não satisfeita (`blocked`). A interpretação e os fatos cabem ao leitor.

O [guia de casos](CASES.md) relaciona o código às rotas do [Lean Law Map](https://lszoszk.github.io/lean-law-map/).
Além da estrutura (A), há funções com provas para todas as entradas (B), regras com exceções (C)
e provas de lógica deôntica sobre dever, permissão e proibição (D).

## Inconsistências encontradas na lei

**44 inconsistências no próprio Código Civil**, cada uma conferida com o texto como promulgado (o Código como
publicado no Diário Oficial da União em 2002, ou a lei alteradora que escreveu as palavras), nenhuma delas produto
deste projeto (ver [Da lei ou da implementação?](#da-lei-ou-da-implementação-verificação-de-cada-defeito)):

- **8 remissões que não levam aonde deveriam.** Quatro remetem a dispositivos que não estão mais em vigor: o art.
  1.781 remete ao art. 1.772, revogado pelo Código de Processo Civil de 2015; os arts. 1.559 e 1.560, III remetem ao
  art. 1.557, IV, revogado pelo Estatuto da Pessoa com Deficiência (Lei nº 13.146/2015); o art. 1.358-L, § 2º remete
  a um parágrafo vetado na mesma lei que criou os dois (Lei nº 13.777/2018). Quatro remetem a dispositivo vigente que
  não pode ser o pretendido: art. 1.829, I (art. 1.640, p.u., para o regime da separação obrigatória do art. 1.641),
  arts. 1.182, 1.349 e 1.943.
- **22 erros de redação** cujo sentido continua claro, entre eles "idade núbia" por "idade núbil" (art. 1.550, § 2º,
  escrito pela Lei nº 13.146/2015), "comissão" por "comistão" (arts. 1.273 e 1.274), "abatido" por "abstido" (art.
  862), "Em ambos os casos" onde há um só caso (art. 496, p.u.), "demostrando" (art. 1.792) e "Art. 1337." impresso
  sem o ponto do milhar.
- **4 defeitos lógicos**: "coligada" definida de dois modos incompatíveis (arts. 1.097 e 1.099); o art. 1.790, que
  limita o companheiro sobrevivente aos bens adquiridos onerosamente no caput e lhe dá "a totalidade da herança" no
  inciso IV, de modo que, lido como diz o caput, os demais bens não vão a ninguém (provado em Lean); o casamento abaixo
  da idade núbil, proibido "em qualquer caso" desde 2019 (art. 1.520), sem sanção quando dele resultou gravidez (art.
  1.551, provado em Lean); e um prazo de aviso que nenhum inciso do art. 599 alcança.
- **10 dispositivos desatualizados**: o art. 1.790 impresso como vigente, embora o Supremo Tribunal Federal o tenha
  declarado inconstitucional; os arts. 1.571, III e 1.580 ainda fazendo o divórcio esperar a separação judicial, que a
  Emenda Constitucional nº 66/2010 suprimiu; três dispositivos que ainda nomeiam a concordata, extinta pela Lei nº
  11.101/2005; três prazos transitórios (arts. 2.029, 2.031 e 2.042) há muito esgotados.

Um erro a mais, "Art 1.636." sem o ponto de "Art.", está só na compilação do Planalto, não na lei, e é listado à
parte. A lista completa, com as palavras, a evidência e a lei que introduziu cada defeito, está abaixo e em
[results/faults.csv](results/faults.csv), nas colunas dos relatórios da Lexifina ([results/SCHEMA.md](results/SCHEMA.md));
contagens e mudanças estão em [REPORT.md](REPORT.md).

## Defeitos lógicos: os cinco tipos que a Lexifina procurou

Definições conflitantes, números conflitantes, normas conflitantes, definições circulares e condições vazias,
procurados em todo o Código com os critérios e o padrão de evidência da Lexifina, e descritos um a um em
**[LOGIC.md](LOGIC.md)** (em inglês):

| tipo | encontrados | evidência |
|---|---|---|
| definições conflitantes | **1**: "coligada" é o gênero das sociedades ligadas no art. 1.097 e sinônimo de "filiada" (10% ou mais, sem controle) no art. 1.099, no mesmo capítulo, sem regra de prevalência | duas leituras concordam |
| números conflitantes | nenhum | |
| normas conflitantes | **1**: o caput do art. 1.790 (o companheiro só herda os bens adquiridos onerosamente) contra o seu inciso IV ("a totalidade da herança"); com o art. 1.844, a leitura do caput deixa os demais bens sem ninguém | provado sobre um modelo (`BrLaw.Logic.Succession`) |
| definições circulares | nenhuma | |
| condições vazias | nenhuma | |

Duas lacunas os acompanham (um caso que a norma claramente quer cobrir e que nenhum de seus ramos alcança): os prazos
de aviso do art. 599, e o casamento abaixo da idade núbil que o art. 1.551 deixa sem sanção (provado sobre um modelo).

Como foram achados: um programa ([tools/logic_sweep.py](tools/logic_sweep.py)) reuniu todo lugar onde um dos cinco
poderia estar, a partir das normas tipadas: as 278 definições agrupadas pelo termo que definem (113 cujo termo se
repete nas próprias palavras), 58 pares de normas que fixam números diferentes para assuntos próximos, 109 pares de
força oposta e 551 condições que fixam um limite, uma idade, um prazo ou um estado. Um primeiro leitor (Claude Haiku
5.5) percorreu cada candidato, um segundo (Claude Opus 5.5) julgou cada achado e releu os candidatos, e uma terceira
leitura decidiu o único achado em que os dois divergiram. Como a Lexifina constatou, *um padrão não é um erro*: os oito
supostos conflitos de números da primeira leitura eram, cada um, uma regra especial ao lado de uma geral (o quórum da
limitada diante do da sociedade simples, um prazo prescricional específico diante do geral etc.) e foram rejeitados com
suas razões, listadas no [LOGIC.md](LOGIC.md).

## O projeto de reforma, PL nº 4/2025, revisado

O projeto que reescreveria o Código (PL nº 4/2025, como apresentado ao Senado em 31 de janeiro de 2025: 900 artigos
reescritos, 303 acrescidos, 202 dispositivos revogados) foi revisado como a Lexifina revisou um projeto no Congresso
americano: suas instruções são aplicadas ao Código **em Lean**, e o núcleo prova o que o resultado quebra. Duas leituras
leem então cada artigo que ele escreve. **224 achados**, cada um conferido com o PDF do próprio projeto e com o avulso que o
Senado publicou uma semana depois ([results/bill-lint.csv](results/bill-lint.csv); detalhes em
[Revisão do PL nº 4/2025](#revisão-do-pl-nº-42025-o-projeto-de-reforma)):

- **Provados em Lean (87), e um contado:** 30 artigos ou dispositivos cujo número revogado ou vetado o projeto reaproveita, contra a
  LC nº 95/1998, art. 12, III, c (22 deles artigos de seguro que a Lei nº 15.040/2024 revogou antes da apresentação do
  projeto); 11 remissões que, aplicado o projeto, apontariam para nada ou para norma fora de vigor (o art. 1.560, III
  remete ao art. 1.557, que o mesmo projeto revoga); 20 artigos com "parágrafo único" ao lado de parágrafos numerados;
  6 designações saltadas e 2 repetidas; 15 designações mal impressas ("Ar. 609-D."); uma linha pontilhada que mantém
  dispositivo inexistente; os 86 artigos do novo Livro VI impressos sem número ("Art. ."); e nenhum "(NR)" nos 900
  artigos reescritos, que a LC nº 95/1998, art. 12, III, d exige (contado nos dois PDFs).
- **Lidos, com duas leituras de acordo (136):** 44 palavras erradas, 34 erros de pontuação, 25 palavras faltando ou
  sobrando, 12 remissões desviadas (o art. 20 do projeto manda os novos agrupamentos do Livro IV para o "art. 1º desta
  Lei", que não tem nenhum), 6 contradições, 4 lacunas e 11 outros defeitos lógicos.
- **Os dois textos publicados diferem.** O avulso corrige em silêncio 12 dos achados (numera o Livro VI de 2.027-A a
  2.027-CH, corrige "Ar. 609-D." e três designações saltadas ou repetidas); os outros 212 estão nos dois.

## Busca no Código

Cada artigo, norma, defeito e alteração proposta está indexado e pode ser buscado, em texto e em Lean:
**[página de busca](https://renoirvieir4.github.io/lean-brazilian-civil-code/)** · `python3 tools/search.py usucapiao` · `#eval BrLaw.Index.search "usucapiao"` · uma
página por artigo em [index/artigos/](index/artigos/) ([sumário](index/codigo-civil.md)). Ver
[Busca e índice](#busca-e-índice).

## Propósito

As leis são alteradas por décadas, por mãos diferentes, e o texto se desencontra: uma remissão fica apontando para
um artigo revogado, uma palavra sai errada e nunca é corrigida, um prazo vence mas continua redigido como vigente, um
instituto é extinto mas continua nomeado. Os juristas encontram esses problemas um a um. Este projeto torna o Código
Civil verificável como um todo: o texto vira dado que um verificador de provas lê, o que pode ser provado é provado,
e o resto é lido com cuidado, duas vezes, e registrado com sua evidência. Os objetivos são

- **uma lista dos defeitos do Código**, cada um com as palavras, a evidência e, quando o registro mostra, a lei que o
  introduziu: material para quem redigir a próxima alteração, ou a reforma do Código hoje em tramitação no Congresso;
- **um Código Civil legível por máquina**: cada dispositivo, suas palavras, seu histórico de alterações e sua
  situação, mais uma norma tipada para cada dispositivo vigente, sobre os quais outras ferramentas (busca, comparação
  de versões, avaliação de IA jurídica) podem ser construídas;
- **um método repetível** numa nova versão do Código, ou em outro código brasileiro, rodando as mesmas ferramentas.

## Os dois projetos que este segue

- **Lexifina, Estados Unidos.** [Formally detecting logical errors in US law](https://lexifina.com/blog/logical-errors-in-us-law)
  e [lexifina/lean-us-law](https://github.com/lexifina/lean-us-law) puseram em Lean a Constituição dos EUA, o US Code
  e o Code of Federal Regulations: cerca de 300 mil seções, cada remissão com um teorema de que aponta para um
  dispositivo existente e vigente, as palavras de cada seção como normas tipadas (deveres, permissões, definições,
  penalidades) e uma lista dos erros lógicos encontrados, cada um provado ou confirmado por uma segunda leitura.
  Também revisaram um projeto de lei em tramitação no Congresso (H.R. 930), aplicando suas alterações em Lean. Deste
  projeto vêm o desenho do núcleo (lugares com posições, remissões provadas, defeitos com evidência, famílias de tipos
  de defeito) e a regra das duas leituras para tudo o que não é provado.
- **Canadá.** [richardsondx/lean-canadian-law](https://github.com/richardsondx/lean-canadian-law) fez o mesmo para
  todas as leis e regulamentos federais consolidados do Canadá, em inglês e em francês, a partir do XML do Justice
  Canada: a estrutura, verificações de remissões provadas pelo núcleo para cada instrumento com a lista exata de
  falhas, verificações executáveis de designações duplicadas e de divergências entre as versões inglesa e francesa,
  um localizador medido de remissões em texto corrido e um piloto da camada de normas em duas leis. Deste projeto vêm
  os teoremas de lista exata de falhas, a forma posicional das verificações, a precisão medida de todo programa que lê
  texto e o hábito de declarar cada limite.

Este repositório é trabalho independente a partir da fonte oficial brasileira. Diferente daqueles dois, cobre um
código, e não todo o direito federal, e por isso vai mais fundo nesse código: a camada de normas cobre todos os
dispositivos vigentes (o projeto canadense fez um piloto de 63 normas), uma camada de técnica legislativa confere o
Código com a lei que rege a redação das leis (LC nº 95/1998), os números escritos por extenso são lidos pelo núcleo,
uma pequena camada semântica prova como algumas disposições se encaixam, e as notas de alteração dão a origem de
cada defeito.

## Como usar

**Leia os resultados.** Sem nenhuma ferramenta:

- [results/faults.csv](results/faults.csv): os 45 defeitos (também em [faults.json](results/faults.json)), com as
  palavras, a evidência, a origem e uma nota;
- [results/rules.jsonl](results/rules.jsonl): as 4.189 normas tipadas, um objeto JSON por linha (`art`, `path`,
  `kind`, `who`, `what`, `cond`, `exc`, `when`, `amt`, `scope`, `refs`, `quote`);
- [data/cc.json](data/cc.json): o Código inteiro como dado estruturado (artigos, dispositivos, palavras, notas,
  situação);
- [data/refs.json](data/refs.json): cada remissão, suas palavras e os dispositivos a que remete;
- [results/counts.json](results/counts.json): todos os números deste documento.

Por exemplo, as normas do art. 1.829 com `jq`, ou todas as proibições do livro de Direito de Família com Python:

```sh
jq -c 'select(.art == "1.829") | {path, kind, what}' results/rules.jsonl
python3 -c "import json; [print(r['art'], r['path'], r['what']) for r in map(json.loads, open('results/rules.jsonl'))
  if r['kind'] == 'prohibition' and 1511 <= int(r['art'].split('-')[0].replace('.', '')) <= 1783]"
```

**Use em Lean.** Compile uma vez (`lake build BrLaw`) e importe:

```lean
import BrLaw
open BrLaw

#eval Logic.wordsAt "1.829" "I"                    -- as palavras do art. 1.829, I
#eval badRefs code refs                            -- as remissões que falham, como provado
#eval (faults.filter (·.kind == .staleName)).map (fun f => (f.site.label, f.words))
```

Mais em [examples/Use.lean](examples/Use.lean) (`lake env lean civil/examples/Use.lean`). Para enunciar e provar um fato
novo sobre o Código, escreva um teorema sobre `code` e prove-o com `decide +kernel`, como faz `BrLaw/Checks.lean`;
para modelar uma disposição, siga `BrLaw/Logic/`, ligando cada definição às suas palavras com `says`.

**Busca.** A [página de busca](https://renoirvieir4.github.io/lean-brazilian-civil-code/) busca cada dispositivo no navegador (acentos e maiúsculas ignorados), pelo
texto em vigor, pelas normas tipadas, pelos defeitos ou pelo texto proposto pelo projeto. Na linha de comando:

```sh
python3 tools/search.py usucapiao                         # o texto do Código, acentos ignorados
python3 tools/search.py companheiro --in 'heading:"LIVRO V"'
python3 tools/search.py prohibition --field rules          # normas tipadas
python3 tools/search.py convivente --field bill            # o que o PL nº 4/2025 escreveria
python3 tools/search.py --art 1.829                        # tudo sobre um artigo
sqlite3 index/codigo-civil.sqlite "SELECT id FROM units_fts WHERE units_fts MATCH 'usucapiao'"
```

Em Lean, `BrLaw.Index` ([BrLaw/Index.lean](BrLaw/Index.lean)): `search`, `searchIn`, `show!`, `cites`, `citedBy`,
`rulesOf`, `rulesOfKind`, `faultsOf`, `billOf` (exemplos em [examples/Search.lean](examples/Search.lean)). O valor de
cada artigo traz seu texto como docstring: passar o mouse sobre `art_1_829`, ou `#print`, mostra a lei.

**Rode de novo numa nova versão do Código.** Baixe a compilação outra vez e rode `sh tools/build-all.sh`
([REPRODUCE.md](REPRODUCE.md)). Estrutura, remissões, numeração, números por extenso e defeitos de remissão são
regerados e provados de novo. As normas de artigos cujas palavras mudaram falham na verificação da citação, o que
mostra exatamente quais codificações reler.

Notação dos caminhos (`path`): `""` o caput, `"I"` inciso I do caput, `"I/a"` alínea a, `"pu"` parágrafo único,
`"p2"` § 2º, `"p2/I"` inciso I do § 2º. Os rótulos dos artigos seguem o texto: `"1.829"`, `"980-A"`.

## Organização do repositório

| caminho | conteúdo |
|---|---|
| `BrLaw/Kernel/` | o núcleo escrito à mão: tipos, lugares, remissões, verificações de numeração e de técnica legislativa, tipos de defeito e evidência, normas |
| `BrLaw/Code/`, `BrLaw/Code.lean` | o Código como valores em Lean (gerado) |
| `BrLaw/Refs.lean`, `BrLaw/Checks.lean`, `BrLaw/Figures.lean`, `BrLaw/Faults.lean` | remissões, numeração, números por extenso e defeitos, com seus teoremas (gerado) |
| `BrLaw/Rules/` | a camada de normas, um módulo por lote de artigos (gerado de `review/rules/out/`) |
| `BrLaw/Logic/` | modelos, escritos à mão, de algumas disposições |
| `tools/` | o analisador, o localizador de remissões, os geradores, as verificações, o script de compilação |
| `data/` | a página-fonte, o Código analisado, as remissões, os defeitos curados e as confirmações dos leitores |
| `data/source2/` | as fontes independentes com que cada defeito foi conferido: o texto promulgado, as leis alteradoras, o Código de 1916 |
| `review/` | especificações, entradas, codificações e registros dos leitores: tudo o que está por trás da camada de normas e do censo de remissões |
| `results/` | listas e contagens geradas, e o registro da compilação |
| `BrLaw/Bill/` | PL nº 4/2025: os tipos das instruções e `amend` (Basic), o projeto como dados (Data), o Código como o projeto o deixaria (Amended) e os teoremas da revisão (Lint) |
| `BrLaw/Index.lean` | funções de busca e consulta sobre o Código, suas normas, defeitos e o projeto |
| `data/bill/` | os dois PDFs do projeto (o apresentado e o avulso), sua leitura, o Código alterado, os dados da revisão |
| `review/bill/` | a revisão por leitura do projeto: especificação, entradas, achados da primeira leitura, veredictos da segunda |
| `index/` | o índice em texto: uma página por artigo, o sumário, a página de achados do projeto, `search.jsonl`, `codigo-civil.sqlite` |
| `docs/` | a página de busca (GitHub Pages) e seus dados |
| `REPORT.md`, `LOGIC.md` | contagens e mudanças; cada defeito lógico descrito por inteiro |
| `results/faults.csv`, `results/faults.jsonl`, `results/by-family/`, `results/logical.csv`, `results/summary.json`, `results/SCHEMA.md` | os defeitos nas colunas dos relatórios da Lexifina, por família, só a família lógica, as contagens, o significado das colunas |
| `review/logic/` | a varredura lógica: especificação, candidatos, primeira, segunda e terceira leituras |

## O que foi formalizado

As contagens são geradas pelas ferramentas a partir da página oficial, não digitadas à mão. Contagens completas:
[results/counts.json](results/counts.json).

- Artigos: 2.092 (arts. 1 a 2.046, mais 46 artigos com letra acrescidos por leis posteriores, do 48-A ao 1.815-A)
  - vigentes 2.017; revogados 74; vetado 1
- Dispositivos: 3.866 (2.092 capita, 857 incisos, 12 alíneas, 380 parágrafos únicos, 525 parágrafos numerados)
  - vigentes 3.764; revogados 95; vetados 7
  - 495 dispositivos trazem notas de alteração da compilação (302 "Incluído", 99 "Redação dada", 95 "Revogado")
- Remissões: 330 lidas no texto, 322 internas, que remetem a 446 dispositivos; 8 remetem a outra lei
- Números impressos em algarismos e por extenso: 23
- Normas tipadas: 4.189, cobrindo todos os 3.764 dispositivos vigentes (188 deles são frases introdutórias ou
  dispositivos sem norma própria, cada um com uma nota dizendo por quê)
- Defeitos: 45, listados abaixo, cada um com sua evidência: 44 na própria lei, 1 só na compilação

## Como a verificação funciona

Sete camadas. Cada uma diz de onde vem sua evidência: **provado** significa que o núcleo do Lean verificou com
`decide`; **lido** significa uma leitura das palavras, feita por um leitor e conferida por um segundo, nunca
apresentada como prova.

1. **Estrutura** (`tools/parse.py` → `BrLaw/Code/`). O analisador lê o HTML da compilação em artigos e
   dispositivos, com o caminho de cada dispositivo (`"I"`, `"pu"`, `"p2/I"`), palavras, notas e situação. A
   compilação imprime só o texto vigente; um dispositivo revogado aparece como "(Revogado pela Lei nº ...)" e um
   vetado como "(VETADO)". Cada artigo é um valor em Lean; `code` é o Código em ordem.
2. **Remissões** (`tools/refs.py` → `BrLaw/Refs.lean`). As remissões do Código são texto corrido: nada na página as
   marca, ao contrário do XML que o Canadá tinha. Um localizador lê as formas que o Código usa ("inciso II do § 1º
   do art. 1.829", "arts. 1.829 a 1.844", "artigo antecedente", "seu § 1º", "§ 2º" sozinho), resolve cada uma para um
   dispositivo, e o gerador escreve cada remissão com a posição do alvo. O núcleo prova então: todo lugar que remete
   existe; toda remissão relativa resolve como suas palavras dizem (o artigo anterior, o seguinte, ou o próprio:
   `Ref.formOk`); e **exatamente** estas remissões falham (`refs_bad`), entre todas. O localizador é um programa, por
   isso sua leitura foi medida: um segundo leitor independente julgou cada remissão que ele leu e cada palavra-chave
   que ele não leu (ver Resultados).
3. **Numeração e técnica legislativa** (`BrLaw/Kernel/Numbering.lean` → `BrLaw/Checks.lean`, provado). A lei
   brasileira diz como as leis são numeradas: Lei Complementar nº 95/1998, art. 10 (artigos e parágrafos em ordinal
   até o nono e cardinal a partir do décimo; um único parágrafo é "parágrafo único"; incisos em algarismos romanos,
   alíneas em letras) e art. 12, III, b (artigo acrescido leva o número do anterior e uma letra maiúscula, em ordem).
   O núcleo confere cada artigo e dispositivo com essas regras, e procura designações saltadas ou repetidas.
4. **Números por extenso** (`BrLaw/Figures.lean`, provado). Onde o Código imprime um número em algarismos e por
   extenso ("16 (dezesseis) anos", "2% (dois por cento)", "2/3 (dois terços)", "R$ 200,00 (duzentos reais)"), o núcleo
   lê as palavras em português como número (`ptValue`) e prova que cada par concorda.
5. **Normas** (`review/rules/` → `BrLaw/Rules/`, lido e depois verificado). Cada dispositivo vigente foi codificado
   como normas tipadas: o tipo de norma, a quem se dirige, o que diz (em português, com nossas palavras), suas
   condições, exceções, prazos, valores, os dispositivos em que se apoia e uma citação literal de suas palavras. A
   primeira leitura foi feita pelo Claude Haiku 5.5 e a segunda pelo Claude Opus 5.5, ambos em esforço extra-alto,
   lote por lote, sob uma especificação escrita (`review/rules/SPEC.md`) e um protocolo de revisão
   (`review/rules/REVIEW.md`). O núcleo prova então, para cada lote: cada norma está num dispositivo vigente; cada
   citação ocorre literalmente no seu dispositivo; cada dispositivo citado existe; todo dispositivo vigente está
   coberto. O conteúdo da norma é uma leitura, não uma prova.
6. **Modelos** (`BrLaw/Logic/`, provados sobre uma leitura). Algumas disposições são modeladas como definições em
   Lean, cada uma ligada às palavras que modela por um teorema de que essas palavras ocorrem naquele lugar do texto
   oficial. Os teoremas sobre o modelo são provas comuns (ver Resultados).
7. **Defeitos** (`BrLaw/Faults.lean`). Cada defeito, com sua evidência: provado por inteiro quando a evidência é a
   estrutura ou as palavras oficiais (um dispositivo citado ausente ou revogado, um erro de impressão, uma data
   passada); para uma decisão do Supremo, uma emenda constitucional ou uma leitura confirmada por segunda leitura, o
   núcleo verifica a metade que o texto oficial pode mostrar (o dispositivo continua impresso como vigente; as
   palavras citadas estão lá) e o resto é registrado. `faults_cover_refs` prova que os defeitos de remissão são
   exatamente as remissões que falham.

## Resultados

### A numeração está limpa

O núcleo prova a numeração do Código contra as regras da LC nº 95/1998 e não encontra falha (`BrLaw/Checks.lean`):
os artigos vão de 1 a 2.046, cada artigo acrescido com a letra seguinte à do anterior (48-A, 49-A, 1.358-A a
1.358-U, 1.368-A a 1.368-F, 1.510-A a 1.510-E...); nenhuma designação é saltada ou repetida dentro de um artigo;
nenhum artigo ou parágrafo viola a regra do ordinal até o nono e cardinal a partir do décimo; nenhum artigo tem um
"§ 1º" sozinho ou um "parágrafo único" ao lado de parágrafos numerados. Os dois erros de impressão abaixo estão no
modo como duas designações são impressas, não na numeração: um está no texto promulgado (art. 1.337), o outro só na
compilação (art. 1.636).

### Todo número por extenso concorda

Os 23 números que o Código imprime em algarismos e por extenso concordam, lidos pelo núcleo (`figures_agree`):
"16 (dezesseis)", "1/5 (um quinto)", "180 (cento e oitenta)", "2/3 (dois terços)", "2% (dois por cento)",
"R$ 500,00 (quinhentos reais)", "70 (setenta)" e os demais ([results/figures.json](results/figures.json)).

### Remissões

Dos 446 dispositivos citados, exatamente 4 não estão em vigor (`refs_bad`, provado). Os quatro são reais: três
quebraram depois, quando uma lei revogou o dispositivo citado e deixou as palavras que remetem como estavam; e um já
nasceu quebrado: a Lei nº 13.777/2018 acrescentou o art. 1.358-J e o art. 1.358-L, o Presidente vetou o § 5º do
art. 1.358-J, e o § 2º do art. 1.358-L, da mesma lei, continua remetendo a ele. Nenhuma remissão aponta para
dispositivo inexistente.

Precisão medida do localizador: um segundo leitor independente julgou as 328 remissões que ele leu e as 99
ocorrências de palavra-chave que ele não leu ([review/refs-census-verdicts.json](review/refs-census-verdicts.json)).
Todo alvo que ele produziu era o dispositivo que as palavras citam (0 erros); 19 remissões foram lidas só em parte
(16 delas no plural, "artigos antecedentes", que o localizador reduziu a um artigo) e 3 não foram lidas. As 22 foram
corrigidas a partir dessa leitura em [data/refs-overrides.json](data/refs-overrides.json), e cada remissão corrigida
registra isso.

### A camada de normas

4.189 normas tipadas ([results/rules.jsonl](results/rules.jsonl)): efeito 993, dever 650, procedimento 504,
permissão 475, direito 406, proibição 282, definição 278, poder 155, isenção 155, invalidade 143, presunção 84,
outras 64.

A segunda leitura julgou cada dispositivo vigente, campo a campo ([review/rules/review/](review/rules/review/)):
**3.406 de 3.764 dispositivos (90,5%) estavam certos em todos os campos na primeira leitura**; 358 foram corrigidos.
Os campos mais errados: remissões (111 dispositivos, quase sempre dispositivos que as palavras não citam), condições
(104, quase sempre alternativas com "ou" lidas como se todas fossem exigidas, e cláusulas concessivas com "ainda que"
lidas como condições), o próprio enunciado (93), valores (44), exceções (37) e tipo (31). Por lote, a primeira
leitura acertou de 86% a 94% dos dispositivos.

### Defeitos

45 defeitos: 44 na própria lei, 1 só na compilação. Um defeito achado por leitura só entra na lista quando duas leituras independentes concordam: o
primeiro leitor apontou 22 candidatos, dos quais o segundo confirmou 14 e rejeitou 8 (entre eles duas alegadas
contradições e três alegados conflitos de números, que eram na verdade uma regra e sua exceção especial, ou duas
regras sobre matérias diferentes, que podem ser cumpridas juntas); o segundo leitor acrescentou 20, dos quais um
terceiro confirmou 19 e rejeitou 1. A lista completa, com cada razão, está em [results/faults.csv](results/faults.csv)
e [results/faults.json](results/faults.json); cada candidato e seu destino estão em
[results/fault-candidates.json](results/fault-candidates.json).

**Na lei** (44):

| família | tipo | onde | palavras | evidência | introduzido por |
|---|---|---|---|---|---|
| remissão | refToInactive | art. 1.358-L, § 2º | § 5º do art. 1.358-J | provado | vetado na sanção; as palavras que remetem vieram com a mesma lei (Incluído pela Lei nº 13.777, de 2018) |
| remissão | refToInactive | art. 1.559 | incisos III e IV do art. 1.557 | provado | Revogado (Lei nº 13.146, de 2015) (quebrou depois: as palavras que remetem ficaram como estavam) |
| remissão | refToInactive | art. 1.560, III | incisos I a IV do art. 1.557 | provado | Revogado (Lei nº 13.146, de 2015) (quebrou depois: as palavras que remetem ficaram como estavam) |
| remissão | refToInactive | art. 1.781 | art. 1.772 | provado | Revogado pela Lei n º 13.105, de 2015 (quebrou depois: as palavras que remetem ficaram como estavam) |
| remissão | wrongReference | art. 1.182 | Sem prejuízo do disposto no art. 1.174 | citação provada, duas leituras concordam | Lei nº 10.406, de 2002 (texto original) |
| remissão | wrongReference | art. 1.349 | especialmente convocada para o fim estabelecido no § 2 o do artigo ... | citação provada, duas leituras concordam | Lei nº 10.406, de 2002 (texto original) |
| remissão | wrongReference | art. 1.829, I | (art. 1.640, parágrafo único) | palavras provadas, intenção lida | Lei nº 10.406, de 2002 (texto original) |
| remissão | wrongReference | art. 1.943 | nas condições do artigo antecedente | citação provada, duas leituras concordam | Lei nº 10.406, de 2002 (texto original) |
| redação | extraWord | art. 496, p.u. | Em ambos os casos | citação provada, duas leituras concordam | Lei nº 10.406, de 2002 (texto original) |
| redação | extraWord | art. 1.078 | nos quatro meses seguintes à ao término do exercício social | citação provada, duas leituras concordam | Lei nº 10.406, de 2002 (texto original) |
| redação | punctuation | art. 1.337 | Art. 1337. | provado | Lei nº 10.406, de 2002 (texto original) |
| redação | wrongWord | art. 301 | salvo as garantias prestadas por terceiros, exceto se este conhecia... | citação provada, duas leituras concordam | Lei nº 10.406, de 2002 (texto original) |
| redação | wrongWord | art. 465 | Se o estipulante não der execução ao contrato preliminar | citação provada, duas leituras concordam | Lei nº 10.406, de 2002 (texto original) |
| redação | wrongWord | art. 698 | com as pessoas com que houver tratado em nome do comitente | citação provada, duas leituras concordam | Lei nº 10.406, de 2002 (texto original) |
| redação | wrongWord | art. 862 | ainda quando se houvesse abatido | citação provada, duas leituras concordam | Lei nº 10.406, de 2002 (texto original) |
| redação | wrongWord | art. 872 | Nas despesas do enterro | citação provada, duas leituras concordam | Lei nº 10.406, de 2002 (texto original) |
| redação | wrongWord | art. 890 | termos e formalidade prescritas | citação provada, duas leituras concordam | Lei nº 10.406, de 2002 (texto original) |
| redação | wrongWord | art. 1.098, II | possuídas por sociedades ou sociedades por esta já controladas | citação provada, duas leituras concordam | Lei nº 10.406, de 2002 (texto original) |
| redação | wrongWord | art. 1.117 | A deliberação dos sócios da sociedade incorporada deverá aprovar as... | citação provada, duas leituras concordam | Lei nº 10.406, de 2002 (texto original) |
| redação | wrongWord | art. 1.187, p.u. | desde que se preceda, anualmente, à sua amortização | citação provada, duas leituras concordam | Lei nº 10.406, de 2002 (texto original) |
| redação | wrongWord | art. 1.224 | se abstém de retornar a coisa | citação provada, duas leituras concordam | Lei nº 10.406, de 2002 (texto original) |
| redação | wrongWord | art. 1.273 | Se a confusão, comissão ou adjunção se operou de má-fé | citação provada, duas leituras concordam | Lei nº 10.406, de 2002 (texto original) |
| redação | wrongWord | art. 1.274 | à confusão, comissão ou adjunção aplicam-se as normas dos arts. 1.2... | citação provada, duas leituras concordam | Lei nº 10.406, de 2002 (texto original) |
| redação | wrongWord | art. 1.339 | correspondentes as unidades imobiliárias | citação provada, duas leituras concordam | Lei nº 10.406, de 2002 (texto original) |
| redação | wrongWord | art. 1.550, § 2º | em idade núbia | citação provada, duas leituras concordam | Lei nº 13.146, de 2015 |
| redação | wrongWord | art. 1.573 | Podem caracterizar a impossibilidade da comunhão de vida a ocorrênc... | citação provada, duas leituras concordam | Lei nº 10.406, de 2002 (texto original) |
| redação | wrongWord | art. 1.642, I | com as limitações estabelecida no inciso I do art. 1.647 | citação provada, duas leituras concordam | Lei nº 10.406, de 2002 (texto original) |
| redação | wrongWord | art. 1.717 | constituídos como bem da família | citação provada, duas leituras concordam | Lei nº 10.406, de 2002 (texto original) |
| redação | wrongWord | art. 1.792 | demostrando o valor dos bens herdados | citação provada, duas leituras concordam | Lei nº 10.406, de 2002 (texto original) |
| redação | wrongWord | art. 1.968, § 2º | de preferencia aos outros | citação provada, duas leituras concordam | Lei nº 10.406, de 2002 (texto original) |
| lógica | conflictingDefinition | art. 1.099 | Diz-se coligada ou filiada a sociedade de cujo capital outra socied... | citação provada, duas leituras concordam | Lei nº 10.406, de 2002 (texto original) |
| lógica | contradiction | art. 1.790 | quanto aos bens adquiridos onerosamente na vigência da união estável | provado sobre um modelo das palavras | Lei nº 10.406, de 2002 (texto original) |
| lógica | gap | art. 599, p.u., III | de véspera, quando se tenha contratado por menos de sete dias. | citação provada, duas leituras concordam | Lei nº 10.406, de 2002 (texto original) |
| lógica | gap | art. 1.551 | Não se anulará, por motivo de idade, o casamento de que resultou gr... | provado sobre um modelo das palavras | Lei nº 13.811, de 2019 (rewrote art. 1.520 and left art. 1.551) |
| desatualização | expired | art. 2.029 | Até dois anos após a entrada em vigor deste Código | citação provada, duas leituras concordam | Lei nº 10.406, de 2002 (texto original) |
| desatualização | expired | art. 2.031 | até 11 de janeiro de 2007 | provado | Lei nº 11.127, de 2005 (redação) |
| desatualização | expired | art. 2.042 | no prazo de um ano após a entrada em vigor deste Código | citação provada, duas leituras concordam | Lei nº 10.406, de 2002 (texto original) |
| desatualização | heldUnconstitutional | art. 1.790 | A companheira ou o companheiro participará da sucessão do outro, qu... | vigência provada, decisão registrada | Lei nº 10.406, de 2002 (texto original) |
| desatualização | staleName | art. 1.071, VIII | o pedido de concordata. | citação provada, duas leituras concordam | Lei nº 10.406, de 2002 (texto original) (as palavras; o instituto que nomeiam foi extinto depois) |
| desatualização | staleName | art. 1.072, § 4º | concordata preventiva | citação provada, duas leituras concordam | Lei nº 10.406, de 2002 (texto original) (as palavras; o instituto que nomeiam foi extinto depois) |
| desatualização | staleName | art. 1.103, VII | confessar a falência da sociedade e pedir concordata | citação provada, duas leituras concordam | Lei nº 10.406, de 2002 (texto original) (as palavras; o instituto que nomeiam foi extinto depois) |
| desatualização | supersededByAmendment | art. 1.571, III | pela separação judicial; | vigência provada, decisão registrada | Emenda Constitucional nº 66, de 2010 (quebrou depois) |
| desatualização | supersededByAmendment | art. 1.580 | Decorrido um ano do trânsito em julgado da sentença que houver decr... | vigência provada, decisão registrada | Emenda Constitucional nº 66, de 2010 (quebrou depois) |
| desatualização | supersededByAmendment | art. 1.580, § 2º | no caso de comprovada separação de fato por mais de dois anos | vigência provada, decisão registrada | Emenda Constitucional nº 66, de 2010 (quebrou depois) |

**Só na compilação, não na lei** (1):

| família | tipo | onde | palavras | evidência | introduzido por |
|---|---|---|---|---|---|
| redação | punctuation | art. 1.636 | Art 1.636. | provado | a compilação do Planalto (não a lei) |

Evidência: **provado** significa que o núcleo verifica o próprio defeito a partir da estrutura ou das palavras
oficiais. **Palavras provadas, intenção lida**: o núcleo verifica que as palavras da remissão compartilham um termo
com o dispositivo pretendido e não com o citado; que seja esse o pretendido é a leitura. **Citação provada, duas
leituras concordam**: o núcleo verifica que as palavras citadas estão naquele lugar; o que há de errado com elas é o
juízo dos leitores. **Vigência provada, decisão registrada**: o núcleo verifica que a compilação ainda imprime o
dispositivo como vigente (e, no art. 1.790, que a própria nota dela cita o caso); a decisão do Supremo é registrada,
não provada. "Introduzido por" vem das notas da compilação ao lado do dispositivo; "texto original" significa que o
dispositivo não traz nota de alteração.

O que a lista mostra:

- **A maioria dos defeitos nasceu com o Código.** 34 dos 44 defeitos da lei estão no texto original de 2002, e vários dos erros de redação são desvios do Código de 1916, cuja redação o texto de 2002
  aproveitou ("abstido" virou "abatido" no art. 862; "retomar" virou "retornar" no art. 1.224; "As despesas" virou
  "Nas despesas" no art. 872; "comistão" virou "comissão" nos arts. 1.273 e 1.274). O "Em ambos os casos" do art.
  496, que sobrou quando o projeto perdeu sua segunda hipótese, é o que o Enunciado 177 do Conselho da Justiça
  Federal já manda desconsiderar; a remissão do art. 1.829, I ao art. 1.640 para o regime da separação obrigatória do
  art. 1.641 é um erro há muito apontado pela doutrina.
- **Leis posteriores quebraram o que estava certo.** O Estatuto da Pessoa com Deficiência (Lei nº 13.146/2015)
  revogou o art. 1.557, IV e deixou os arts. 1.559 e 1.560, III remetendo a ele; o Código de Processo Civil de 2015
  revogou o art. 1.772 e deixou o art. 1.781 remetendo a ele; a Lei nº 13.146/2015 também escreveu "idade núbia" por
  "idade núbil" no art. 1.550, § 2º. A lei de falências de 2005 (Lei nº 11.101) extinguiu a concordata que três
  dispositivos ainda nomeiam.
- **A Constituição e o Supremo ultrapassaram parte dele.** O art. 1.790 (sucessão do companheiro) é impresso como
  vigente, embora o Supremo Tribunal Federal o tenha declarado inconstitucional; os arts. 1.571, III e 1.580 ainda
  fazem o divórcio esperar a separação judicial, que a Emenda Constitucional nº 66/2010 suprimiu.
- **Normas transitórias esgotadas.** Os arts. 2.029, 2.031 e 2.042 ainda enunciam prazos que venceram entre 2004 e
  2007.

### Da lei ou da implementação? Verificação de cada defeito

Um defeito listado aqui poderia vir da lei, da compilação que o projeto lê ou do próprio projeto (seu analisador, seu
localizador de remissões, seus leitores). Cada um foi conferido com fontes que o analisador nunca leu
([tools/verify_faults.py](tools/verify_faults.py), resultado em [results/fault-origin.json](results/fault-origin.json),
fontes em [data/source2/](data/source2/)):

1. **As palavras estão na página.** As palavras citadas de cada defeito ocorrem na página bruta da compilação, lida
   de novo (sem marcações, entidades decodificadas), e não só nos dados analisados: 45 de 45.
2. **As palavras estão na lei como promulgada.** As palavras do dispositivo ocorrem na transcrição da Câmara dos
   Deputados do Código como publicado no DOU de 11 de janeiro de 2002 ou, para dispositivo escrito por uma alteração,
   nessa lei alteradora como publicada (Leis nºs 13.146/2015, 13.777/2018, 11.127/2005). Para as quatro remissões a
   dispositivos fora de vigor, o dispositivo que revogou ou vetou foi encontrado na lei alteradora: Lei nº
   13.146/2015, art. 123, V ("o inciso IV do art. 1.557"); Lei nº 13.105/2015, art. 1.072, II ("1.768 a 1.773"); Lei
   nº 13.777/2018, que imprime o art. 1.358-J, § 5º como "(VETADO)". Resultado: **44 defeitos são da lei, 1 é da
   compilação, 0 da implementação.**
3. **Toda a análise confere com as fontes.** Cada um dos 3.764 dispositivos vigentes ocorre literalmente na página
   da compilação, e cada dispositivo que a compilação não marca com alteração ocorre literalmente no texto promulgado
   de 2002. Os dados sobre os quais o núcleo raciocina são a página, e a página coincide com a lei onde diz coincidir.
4. **Fatos externos conferidos.** As teses do Supremo (Tema 809, RE 878.694, julgado em 10 de maio de 2017, com o
   Tema 498; Tema 1.053, RE 1.167.478, julgado em 8 de novembro de 2023), o texto do Enunciado 177 do CJF sobre o art.
   496 e as redações do Código de 1916 citadas acima (arts. 522, 1.332, 1.342 e o título "Da confusão, comistão e
   adjunção") foram conferidos com seus textos publicados.

A auditoria achou três falhas da implementação, já corrigidas. Nenhuma tinha produzido um defeito listado, mas
alteravam os dados: o analisador descartava texto da lei impresso como link (o art. 2.041 perdia "(Lei nº 3.071, de
1º de janeiro de 1916)", e sua norma foi recodificada a partir das palavras corrigidas), deixava um ponto solto onde
uma nota ficava entre dois-pontos e ponto final (art. 1.584, caput e I) e lia mal uma nota cujo parêntese fica
dividido em volta do link (art. 228, II). Um modelo também foi reforçado: o resultado dos arts. 1.790 e 1.844 agora
prova que os quinhões ficam aquém da herança, onde antes comparava dois sinalizadores.

### Modelos

Provados sobre pequenos modelos das disposições, cada um ligado às suas palavras por uma citação provada
(`BrLaw/Logic/`):

- **Capacidade (arts. 3º, 4º, 5º).** As três classes por idade, absolutamente incapaz, relativamente incapaz e
  capaz, cobrem cada idade uma única vez (`capacity_partition`). Lido estritamente, "maiores de dezesseis" deixaria
  quem tem exatamente dezesseis anos em classe nenhuma (`strict_reading_gap`); a contagem do Código em anos completos
  fecha essa lacuna. A emancipação por concessão alcança exatamente os menores relativamente incapazes.
- **A idade de dezesseis anos** é um único número nos seis dispositivos que a nomeiam: arts. 3º, 4º I, 5º p.u. I,
  1.517, 1.552 e 1.560 § 1º (`sixteen_everywhere`).
- **Casamento abaixo da idade núbil.** Desde a Lei nº 13.811/2019, o art. 1.520 o proíbe "em qualquer caso", mas o
  art. 1.551 ainda impede a anulação por motivo de idade quando resultou gravidez: há um casamento proibido que o
  Código não anula (`forbidden_yet_unannullable`). Não é contradição, as duas regras podem ser cumpridas; a exceção da
  gravidez que a lei de 2019 tirou do art. 1.520 sobrevive no art. 1.551.
- **Sucessão.** Concorrendo só com colaterais, o companheiro do art. 1.790 sempre recebe menos do que receberia um
  cônjuge (`companion_less_than_spouse`), a diferença que o Supremo derrubou. E, lido como diz o caput, o art. 1.790
  com o art. 1.844 deixa os bens não onerosos de um companheiro sozinho para ninguém: os quinhões que os dois artigos
  dão ficam aquém da herança sempre que houver tais bens (`caput_reading_leaves_goods_to_no_one`).
- **Prescrição (arts. 205, 206).** O § n do art. 206 fixa n anos, de 1 a 5, cada um menor que os dez do art. 205.

## Revisão do PL nº 4/2025 (o projeto de reforma)

**O quê.** O PL nº 4/2025 ("Dispõe sobre a atualização da Lei nº 10.406 ... (Código Civil)"), do Senador Rodrigo
Pacheco, com o texto da comissão de juristas do Senado, apresentado em 31 de janeiro de 2025 e ainda em comissão no
Senado em dezembro de 2026. Seu art. 2º cita 1.117 artigos do Código (900 reescritos, 217 acrescidos), mais 86 de um novo
Livro VI (Do Direito Civil Digital); seu art. 20 revoga 202 dispositivos; 3.286 dispositivos ao todo. Fonte: a API de
dados abertos do Senado, dois PDFs: o projeto como apresentado ("Projeto de Lei Ordinária") e o avulso publicado em 7 de
fevereiro de 2025 ("Avulso inicial da matéria"), ambos em [data/bill/](data/bill/). A revisão é do projeto **como
apresentado**, como a Lexifina revisou o H.R. 930 como apresentado; cada achado diz se o avulso ainda o tem. O
relatório da comissão de 3 de dezembro de 2026 (588 páginas, com substitutivo) não foi revisado.

**Como.** Como fez a Lexifina, as instruções são aplicadas ao texto oficial em Lean:

1. `tools/bill_parse.py` lê o projeto em instruções: para cada artigo citado, seus dispositivos em ordem, cada um
   mantido (linha pontilhada), reescrito ou revogado; e as revogações do art. 20, XI.
2. `BrLaw/Bill/Basic.lean` define `amend`: as instruções intercaladas ao Código na ordem dos artigos; uma instrução com
   linha pontilhada altera em parte (os dispositivos que ela não menciona ficam), uma sem linha pontilhada reescreve o
   artigo inteiro (LC nº 95/1998, art. 12, III, d); depois as revogações. `BrLaw/Bill/Amended.lean`: `amended := amend
   code instrs revs`, o Código como o projeto o deixaria, **calculado pelo Lean**.
3. `BrLaw/Bill/Lint/` prova, cada verificação em seu próprio módulo, a lista exata de achados: cada instrução contra o
   Código em vigor (linha pontilhada que não acha dispositivo; texto novo para número revogado ou vetado, LC nº 95/1998,
   art. 12, III, c); cada revogação (nenhuma revoga dispositivo inexistente ou já revogado, nenhuma revoga dispositivo
   que o projeto reescreve); a numeração de `amended` e do Livro VI (sequência, saltos, repetições, LC nº 95/1998, art.
   10); as designações impressas; e cada uma das 672 remissões lidas no texto do Código alterado (`badRefs` sobre
   `amended ++ livroVI`).
4. Leitura: o Claude Haiku 5.5 leu cada artigo que o projeto escreve em busca de defeitos que a estrutura não mostra
   ([review/bill/SPEC.md](review/bill/SPEC.md)); o Claude Opus 5.5 julgou cada um dos 273 candidatos, ambos em esforço
   extra-alto. 136 foram confirmados e estão listados; 137 foram rejeitados (em geral uma regra e sua exceção especial,
   ou português correto como impresso).

**O achado é do projeto ou nosso?** Conferido como os defeitos do Código:

- O analisador foi conferido com uma leitura nova dos dois PDFs que não o usa (`tools/bill_verify.py`): em todos os
  1.203 artigos do projeto apresentado, os dispositivos que ele leu são exatamente os que uma varredura simples do
  texto encontra. Montar essa conferência achou e corrigiu antes sete falhas do analisador (um inciso depois de "…; e"
  descartado, dispositivos com letra "IV-A" e "§ 2º-A" lidos como IV e § 2º, uma linha pontilhada solta colada ao
  dispositivo anterior, uma remissão "§ 1º" no início da linha tomada por parágrafo, um caput pontilhado terminado em
  ":" não reconhecido, o erro "Ar. 609-D." do projeto); e a extração simples do PDF foi trocada pela de layout, porque
  reordena o art. 20.
- As palavras de cada achado por leitura ocorrem no projeto apresentado lido de novo (136 de 136); cada achado
  mecânico é recalculado pelo núcleo.
- Os dois textos foram comparados página a página: o avulso foi recomposto e corrige alguns erros (as imagens das
  páginas confirmam: o projeto apresentado imprime art. 1.536, VI, onde o avulso imprime V).

**Achados** ([results/bill-lint.csv](results/bill-lint.csv), [results/bill-lint.json](results/bill-lint.json), por
artigo em [index/pl-4-2025.md](index/pl-4-2025.md)):

| achado | evidência | quantidade | ainda no avulso |
|---|---|---|---|
| texto novo para número revogado ou vetado (LC nº 95/1998, art. 12, III, c): arts. 3º, I–II; 10, III; 206, § 1º, II; 757 a 801 (seguro, revogados pela Lei nº 15.040/2024) | provado | 30 | 30 |
| remissão que falha aplicado o projeto: 9 no texto do próprio projeto (arts. 592, II; 1.057; 1.560, III ×3; 1.781; 1.832 ×3), 2 no texto que ele mantém (arts. 1.087, 2.029) | provado | 11 | 11 |
| "parágrafo único" ao lado de parágrafos numerados (o projeto acrescenta §§ e não trata o p.u.) | provado | 20 | 20 |
| designação saltada (arts. 206, § 3º; 801; 1.080-A; 1.240-A ×2; 1.536) ou repetida (art. 1.801, V; Livro VI) | provado | 8 | 4 |
| designação impressa fora das formas do Código ("Ar. 609-D.", "Art. 1052-A.", "Art. 1.512–A.") | provado | 15 | 11 |
| linha pontilhada mantendo dispositivo inexistente (art. 1.080-A, § 1º); § 1º sozinho (art. 1.240-A) | provado | 2 | 2 |
| Livro VI: 86 artigos sem número | provado | 1 | corrigido |
| nenhum "(NR)" nos artigos reescritos (LC nº 95/1998, art. 12, III, d) | contado | 1 | 1 |
| palavra errada, faltando ou sobrando; pontuação | lido | 103 | 100 |
| remissão desviada (inclusive o art. 20, p.u., do projeto, e o art. 1.368-E citando a Lei nº 11.105 pela lei de falências, 11.101) | lido | 12 | 12 |
| contradição (arts. 787, 831, 985, 1.795, 1.872, 2.015), lacuna (arts. 1.521, VII; 1.653-A; 1.783-D; 1.868), números conflitantes (1.822-A; 1.868, IV), circularidade (1.072, § 7º), condição vazia (1.633), definição conflitante, outros | lido | 21 | 21 |

## Busca e índice

Tudo o que está acima, pesquisável ([index/README.md](index/README.md)):

- **Texto.** Uma página Markdown por artigo em [index/artigos/](index/artigos/) (2.395 páginas: os 2.092 artigos do
  Código e os 303 que o projeto acrescentaria): título, cada dispositivo com situação e notas de alteração, o que cita e
  o que o cita, suas normas tipadas, seus defeitos com a origem, e o que o PL nº 4/2025 escreveria ali, com os achados da
  revisão. Um sumário, [index/codigo-civil.md](index/codigo-civil.md), e a página de achados do projeto,
  [index/pl-4-2025.md](index/pl-4-2025.md). A busca do próprio GitHub os indexa.
- **Registros.** [index/search.jsonl](index/search.jsonl): um registro JSON por dispositivo (4.783), e
  [index/codigo-civil.sqlite](index/codigo-civil.sqlite): os mesmos em SQLite com índice de texto completo (FTS5, acentos
  ignorados), consultado por `tools/search.py` ou qualquer cliente SQLite.
- **Web.** [A página de busca](https://renoirvieir4.github.io/lean-brazilian-civil-code/) (GitHub Pages, `docs/`): busca no navegador, com links para as páginas dos artigos.
- **Lean.** `BrLaw.Index`: busca e consulta sobre os mesmos dados que o núcleo verifica, e o texto de cada artigo como
  docstring do seu valor.

## Compilação

É preciso Lean 4.23.0 (fixado em `lean-toolchain`) e Python 3 (só a biblioteca padrão).

```sh
lake build BrLaw          # cada teorema, verificado pelo núcleo
sh tools/build-all.sh     # regera tudo (Código, projeto, índice) a partir das fontes, compila e audita
```

A compilação usa a Constituição local.

Nenhum `sorry`, `native_decide` ou `admit` (`tools/no_sorry.py` verifica). Cada teorema sobre os dados é provado por
`decide +kernel`, que o núcleo verifica por avaliação: a maioria não depende de axioma algum, os demais só de
`propext`. Os teoremas dos modelos usam `omega` e `simp`, que usam os axiomas padrão do Lean (`propext`,
`Quot.sound`, `Classical.choice`). `tools/axioms.lean` imprime os axiomas de cada teorema principal. A compilação anterior à integração constitucional está registrada em
[results/build-log.txt](results/build-log.txt).

## Reprodução a partir da fonte oficial

Ver [REPRODUCE.md](REPRODUCE.md).

## Fontes e procedência

- O Código Civil: Presidência da República, Casa Civil, Subchefia para Assuntos Jurídicos, texto compilado,
  `https://www.planalto.gov.br/ccivil_03/leis/2002/l10406compilada.htm`, lido em 8 de dezembro de 2026. A página lida
  está em `data/source/`; seu SHA-256 está em `data/cc.json` e em `BrLaw/Code.lean`.
- A compilação não é o texto oficial. A própria página diz: "Este texto não substitui o publicado no DOU de
  11.1.2002". Por isso cada defeito foi conferido com o texto promulgado: a transcrição da Câmara dos Deputados do
  Código como publicado no DOU ("publicação original") e as leis alteradoras como publicadas pelo Planalto, salvas em
  `data/source2/`.
- As decisões judiciais são citadas a partir das notas da própria compilação ("Vide Recurso Extraordinário nº
  878.694") e das teses publicadas pelo Supremo Tribunal Federal, como decisões registradas, não provas.
- Licença: os textos de lei não são objeto de proteção autoral (Lei nº 9.610/1998, art. 8º, IV). Código: MIT, ver
  [LICENSE](LICENSE).

## Limites, ditos com clareza

- **Alcance constitucional.** As provas de compatibilidade abrangem os modelos indicados em [CASES.md](CASES.md).
  O índice registra oito remissões a outras leis. A conferência integral dessas leis continua fora do escopo.
- **A compilação, depois o texto promulgado.** A estrutura é lida da compilação do Planalto, que diz não substituir o
  texto publicado no Diário Oficial da União. Cada defeito foi depois conferido com uma transcrição do texto
  promulgado, não com a imagem da página do DOU; onde as duas transcrições concordam (art. 1.337), o erro é tido como
  da lei.
- **O analisador lê a página.** Cada teorema estrutural é sobre `data/cc.json`, que um programa leu do HTML. O núcleo
  prova fatos sobre esses dados, não que os dados são a página; a auditoria acima confere que são (cada dispositivo
  vigente ocorre literalmente na página). Seis erros do analisador foram encontrados e corrigidos: três durante o
  trabalho (um dispositivo revogado impresso "(revogado)" em minúsculas, outro "( Revogado)" com espaço, notas de
  alteração impressas como texto), um apontado por um leitor da camada de normas, e três pela auditoria (texto da lei
  impresso como link, pontos soltos deixados por notas, um parêntese dividido). Cada defeito cita suas palavras para
  que se possa conferi-las com a página.
- **As remissões são texto corrido.** O localizador é um programa. Seu censo achou certos todos os alvos que ele
  produziu, com 19 remissões lidas só em parte (quase todas "artigos antecedentes" no plural) e 3 não lidas; essas 22
  foram corrigidas em `data/refs-overrides.json` a partir da segunda leitura, e a correção consta do registro de cada
  remissão. Uma remissão que o localizador não viu não é verificada.
- **A camada de normas é uma leitura.** O núcleo prova a forma da codificação (lugar, citação, remissões, cobertura),
  não seu conteúdo. O conteúdo foi lido por um modelo e conferido por um segundo, que julgou 90,5% dos dispositivos
  certos em todos os campos e corrigiu o resto; não houve terceira leitura completa, então restam erros. A auditoria do
  catálogo exige que o leitor identifique as normas que tratam do mesmo ato. Os defeitos lógicos
  foram achados pelos leitores, e só entram os que duas leituras confirmam. A varredura dos cinco tipos da Lexifina
  leu toda definição, todo par de normas sobre um mesmo assunto com números diferentes ou força oposta, e toda
  condição com limite que as normas tipadas contêm; um conflito entre dispositivos que a camada de normas não
  codificou como normas sobre o mesmo assunto ainda pode escapar.
- **Defeitos achados por leitura são registrados, não provados.** Uma palavra errada, um nome desatualizado, uma
  remissão desviada, uma lacuna: para esses, o núcleo prova que as palavras estão lá e os leitores concordam sobre o
  que há de errado com elas. O juízo é deles.
- **As decisões do Supremo foram curadas, não levantadas.** Duas linhas de decisões estão registradas: o art. 1.790
  (declarado inconstitucional, Temas 498 e 809) e os dispositivos da separação judicial (EC nº 66/2010, Tema 1.053).
  Decisões que dão a um dispositivo interpretação conforme a Constituição sem derrubá-lo (por exemplo sobre o art.
  1.723 e a união entre pessoas do mesmo sexo, ou sobre o art. 1.641, II) não são defeitos e não estão listadas. Não
  foi construída uma tabela completa das decisões do Supremo sobre o Código.
- **Os modelos são pequenos.** `BrLaw/Logic/` modela poucas disposições. Cada modelo é uma leitura ligada às
  palavras por uma citação provada; seus teoremas são provas sobre o modelo, não sobre a lei além dele.
- **A revisão do projeto.** É do projeto como apresentado; o avulso é revisado só para comparar, e o relatório da
  comissão de dezembro de 2026 não é revisado. As alterações do projeto a outras leis (seus arts. 3º a 10) não são
  conferidas com essas leis. O sentido dado a um dispositivo que a instrução não menciona (fica, quando a instrução
  mantém algo com linha pontilhada; sai, quando reescreve o artigo inteiro) é a convenção de redação, não algo que o
  projeto diga; os 321 dispositivos nessa situação estão listados em `data/bill/lint.json`. A revisão por leitura
  achou o que dois leitores confirmaram; não é uma revisão completa de um projeto de 269 páginas.
- **Não feito, na fila:** uma terceira leitura completa da camada de normas; revisar o substitutivo da comissão; rastrear cada defeito por todo o histórico de leis
  alteradoras além das notas da compilação; o mesmo trabalho para o Código de Processo Civil.
