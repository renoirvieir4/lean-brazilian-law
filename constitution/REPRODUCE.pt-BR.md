# Reprodução

> Execute os comandos `lake` na [raiz do projeto](../README.md) e os scripts de dados neste diretório.

Tudo o que o repositório afirma pode ser refeito a partir das páginas oficiais que ele leu.

1. **Instale o Lean** com o elan; a versão está fixada em `lean-toolchain` (Lean 4.23.0). Sem Mathlib. Python 3.11 ou
   posterior, só a biblioteca padrão.
2. **As fontes.** `data/source/` guarda as duas páginas da Constituição na Presidência, como lidas em 9 de dezembro de
   2026 (`constituicao.htm`, com todas as redações e as superadas tachadas, que é a analisada; `ConstituicaoCompilado.htm`,
   só o texto vigente, usada como segunda testemunha); `data/source2/ec/`, a página de cada emenda (EC 1/1992 a EC
   142/2026, ECR 1 a 6/1994); `data/source2/`, a Constituição e o ADCT de 1988 como publicados no DOU (transcrições da
   Câmara dos Deputados) e, em `data/source2/ec-dou/`, o texto no DOU das emendas com que cada defeito foi conferido. O
   SHA-256 de cada página está em `data/corpus.json`. Para ler as páginas de novo, baixe as URLs listadas em
   `tools/parse.py` (`INSTRUMENTS`); uma compilação mais nova vai diferir onde a Constituição mudou.
3. **Compile a Constituição** com `sh tools/build-all.sh`. Ele analisa as páginas, resolve as remissões, reúne os
   defeitos, escreve os arquivos Lean, compila-os (o núcleo reprova cada lista e tabela), confere que nenhuma prova usa
   `sorry`, `admit` ou `native_decide`, lista os axiomas de cada teorema principal e escreve os relatórios (`results/`,
   `REPORT.md`, `LOGIC.md`) e os READMEs, cujos números vêm todos de `results/`. O núcleo também lê do texto as
   partilhas, cronogramas, idades, quóruns e faixas de `BrConst/Quantities.lean`.
   O mesmo script executa `lake exe law constitution` e `lake env lean constitution/examples/Cases.lean` para verificar os
   [modelos executáveis](CASES.md) e os exemplos.
   Execute `sh tools/build-cross.sh` para regenerar `BrReview/Data.lean` e a auditoria dos dois códigos locais.
4. **As leituras** (as normas tipadas, os defeitos achados por leitura, a varredura lógica) são dados em `review/`: as
   especificações que os leitores seguiram (`review/rules/SPEC.md`, `REVIEW.md`, `FOCUS.md`; `review/logic/SPEC.md`,
   `REVIEW.md`), suas entradas, suas saídas e os registros da segunda leitura. Para refazer uma, dê a um leitor a
   especificação e o arquivo de entrada; `tools/rules_check.py` e `tools/logic_check.py` conferem a saída mecanicamente
   antes que a compilação a use.
5. **A busca** não precisa de mais nada: `python3 tools/search.py <palavras>`, ou abra `docs/index.html` num servidor local.
