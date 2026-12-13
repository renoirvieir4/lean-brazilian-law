# Reprodução a partir da fonte oficial

*English: [REPRODUCE.md](REPRODUCE.md).*

## 1. A fonte

O Código Civil compilado pela Presidência da República (Casa Civil, Subchefia para Assuntos Jurídicos), o texto
vigente com cada alteração anotada ao lado do dispositivo que mudou:

```
https://www.planalto.gov.br/ccivil_03/leis/2002/l10406compilada.htm
```

A página lida neste trabalho está em `data/source/l10406compilada.htm` (Windows-1252, como servida). Seu SHA-256
está em `data/cc.json` e no cabeçalho de `BrLaw/Code.lean`. Para baixar uma cópia nova (o servidor derruba conexões
de clientes que não enviam um user agent de navegador):

```sh
curl -L -A "Mozilla/5.0" -H "Accept-Language: pt-BR" \
  -o data/source/l10406compilada.htm \
  https://www.planalto.gov.br/ccivil_03/leis/2002/l10406compilada.htm
```

Uma cópia nova será diferente se o Código tiver sido alterado desde então; todas as contagens são regeradas a partir
dela.

As fontes independentes com que cada defeito é conferido estão em `data/source2/`: a transcrição da Câmara dos
Deputados do Código como publicado no DOU (`camara-original.html`, de
`https://www2.camara.leg.br/legin/fed/lei/2002/lei-10406-10-janeiro-2002-432893-publicacaooriginal-1-pl.html`), as
páginas do Planalto das leis alteradoras (Leis nºs 13.146/2015, 13.105/2015, 13.777/2018, 11.127/2005), a página do
Planalto do Código com as redações anteriores riscadas, e o Código Civil de 1916 (`L3071.htm`).

O projeto de reforma, PL nº 4/2025, vem da API de dados abertos do Senado (matéria 166998). Os dois textos revisados:

```sh
# o projeto como apresentado ("Projeto de Lei Ordinária", 31/1/2025)
curl -L -o data/bill/pl4-2025-inicial.pdf \
  https://legis.senado.leg.br/sdleg-getter/dadosabertos/documento/90974bb3-27e0-46af-976a-99a7ebe3584d
# o avulso ("Avulso inicial da matéria", 7/2/2025)
curl -L -o data/bill/pl4-2025-avulso.pdf \
  https://legis.senado.leg.br/sdleg-getter/dadosabertos/documento/e5bd7def-215d-4fa1-a8c0-cde022119b5e
# todos os documentos da matéria, para achar versões posteriores
curl -H "Accept: application/json" https://legis.senado.leg.br/dadosabertos/materia/textos/166998
```

O `pdftotext` (poppler) lê os PDFs; o modo `-layout` é obrigatório (o modo simples reordena o art. 20 do projeto).

## 2. Regerar e compilar

Python 3 (só a biblioteca padrão) e Lean 4.23.0 (fixado em `lean-toolchain`; instale com
[elan](https://github.com/leanprover/elan)).

Na primeira compilação, o Lake baixa a Constituição na revisão de `lake-manifest.json`.
As provas em `BrLaw/Compatibility.lean` e as citações em revisão são verificadas em cada compilação.
Para atualizar a referência, altere `rev` em `lakefile.toml`, execute `lake update` e refaça a compilação.

```sh
sh tools/build-all.sh
```

que roda, em ordem:

| etapa | programa | saída |
|---|---|---|
| estrutura | `tools/parse.py` | `data/cc.json`: artigos, dispositivos, palavras, notas, situação |
| remissões | `tools/refs.py` (+ `data/refs-overrides.json`) | `data/refs.json` |
| dados e verificações em Lean | `tools/generate.py` | `BrLaw/Code/*.lean`, `BrLaw/Code.lean`, `BrLaw/Refs.lean`, `BrLaw/Checks.lean` |
| defeitos achados por leitura | `tools/harvest_faults.py` | `data/faults-reading.json`, `results/fault-candidates.json` |
| defeitos e números por extenso | `tools/faults_gen.py` (+ `data/faults-curated.json`; a origem de cada defeito vem de `tools/verify_faults.py`) | `BrLaw/Faults.lean`, `BrLaw/Figures.lean`, `results/faults.*` |
| auditoria de origem | `tools/verify_faults.py` (contra `data/source2/`) | `results/fault-origin.json`: a origem de cada defeito, e cada dispositivo conferido com a página e com o texto promulgado |
| camada de normas | `tools/rules_gen.py` (de `review/rules/out/`) | `BrLaw/Rules/B*.lean` |
| o projeto | `tools/bill_parse.py filed` / `avulso` | `data/bill/pl4.json`, `pl4-avulso.json`: instruções, Livro VI, revogações |
| revisão do projeto | `tools/bill_lint.py filed` / `avulso` | `data/bill/lint*.json`, `amended*.json`, `refs*.json` (as listas esperadas) |
| leitura do projeto, conferida | `tools/bill_verify.py` | `data/bill/verify.json`: os dispositivos de cada artigo lidos de novo dos dois PDFs |
| achados do projeto | `tools/bill_faults.py` (+ `review/bill/`) | `results/bill-lint.*`, `results/bill-faults.json` |
| o projeto em Lean | `tools/bill_gen.py` | `BrLaw/Bill/Data*.lean`, `BrLaw/Bill/Amended.lean`, `BrLaw/Bill/Lint/*.lean` |
| índice | `tools/index.py` | `index/`, `docs/search.json` |
| prova | `lake build BrLaw` | cada teorema verificado pelo núcleo |
| casos | `lake test`, `lake env lean examples/Cases.lean` | [regras executáveis](CASES.md), testes de limite e exemplos |
| auditoria | `tools/no_sorry.py`, `tools/axioms.lean` | nenhuma tática proibida; os axiomas de cada teorema principal |

Depois, `python3 -I tools/results.py` escreve `results/counts.json`, a fonte de todos os números dos READMEs.

## 3. A camada de normas

A camada de normas é uma leitura, não um programa: `review/rules/SPEC.md` é a especificação que o primeiro leitor
seguiu, `review/rules/REVIEW.md` o protocolo da segunda leitura, `review/rules/input/` as palavras que cada leitor
recebeu, `review/rules/out/` a codificação revista (um arquivo por artigo) e `review/rules/review/` o registro do
segundo leitor, dispositivo por dispositivo. `tools/rules_check.py --all` refaz as verificações mecânicas; o núcleo as
refaz em `BrLaw/Rules/`.
