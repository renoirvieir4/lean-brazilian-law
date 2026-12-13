# Working in this repository

For Brazilian legal research, testing or drafting, read [the Brazilian law skill](skills/brazilian-law/SKILL.md).
Use the source and model separately. Keep private case data outside version control. The examples are synthetic.
Run commands from the repository root. Use `./law verify` to check the source data and `sh tools/check.sh` for the complete test suite.

When changing the corpus, edit the relevant source, review data or generator, regenerate the affected
library, then regenerate the cross-check. Review changes to statutory words and model assumptions before
updating `tools/agent-data.sha256`. Preserve the Constitution as the common dependency of both codes.
