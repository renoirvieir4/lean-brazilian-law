# Reprodução

Tudo o que o repositório afirma pode ser refeito a partir das páginas oficiais que ele leu.

1. **Instale o Lean** com o elan; a versão está fixada em `lean-toolchain` (Lean 4.23.0). Sem Mathlib. Python 3.11 ou
   posterior, só a biblioteca padrão.
   Na primeira compilação, o Lake baixa a Constituição na revisão de `lake-manifest.json`.
   As provas em `BrPenal/Compatibility.lean` e as citações em revisão são verificadas em cada compilação.
   Para atualizar a referência, altere `rev` em `lakefile.toml`, execute `lake update` e refaça a compilação.
2. **As fontes.** `data/source/` guarda as páginas compiladas da Presidência como lidas em 8 de dezembro de 2026 (o
   SHA-256 de cada uma está em `data/corpus.json`); `data/source2/`, os textos promulgados e as leis de alteração com que
   cada defeito foi conferido. Para ler as páginas de novo, baixe as URLs listadas em `tools/parse.py` (`INSTRUMENTS`)
   para `data/source/`; uma compilação mais nova vai diferir onde a lei mudou desde então.
3. **Compile tudo:** `sh tools/build-all.sh`. Ele analisa as páginas, resolve as remissões, lê cada pena, reúne os
   defeitos, escreve os arquivos Lean, compila-os (o núcleo reprova cada lista e tabela), confere que nenhuma prova usa
   `sorry`, `admit` ou `native_decide`, lista os axiomas de cada teorema principal e escreve os relatórios (`results/`,
   `REPORT.md`, `LOGIC.md`) e os READMEs, cujos números vêm todos de `results/`.
   O mesmo script executa `lake test` e `lake env lean examples/Cases.lean` para verificar os
   [modelos executáveis](CASES.md) e os exemplos.
4. **As leituras** (as normas tipadas, os defeitos achados por leitura, a varredura lógica) são dados em `review/`: as
   especificações que os leitores seguiram (`review/rules/SPEC.md`, `REVIEW.md`, `WHITECOLLAR.md`; `review/logic/SPEC.md`,
   `REVIEW.md`), suas entradas, suas saídas e os registros da segunda leitura. Para refazer uma, dê a um leitor a
   especificação e o arquivo de entrada; `tools/rules_check.py` e `tools/logic_check.py` conferem a saída mecanicamente
   antes que a compilação a use.
5. **A busca** não precisa de mais nada: `python3 tools/search.py <palavras>`, ou abra `docs/index.html` num servidor local.
