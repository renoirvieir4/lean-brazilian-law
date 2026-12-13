# White-collar batches: what to read across laws

Your batch is marked `whiteCollar`: it holds crimes against the financial
system, the tax and economic order, the capital market, the popular economy,
the public administration and the public faith, money laundering, criminal
organisations, or corporate liability for corruption. These laws were written
decades apart (1940, 1951, 1965, 1976, 1986, 1990, 1991, 1998, 2013) and
overlap. Besides encoding each unit (review/rules/SPEC.md), compare each crime
you read with the related crimes elsewhere in the corpus, using
`review/rules/input/white-collar-table.md` (every white-collar penalty, read by
the Lean kernel, with the start of the crime's words) and the words of the
other batches' input files when you need them (`review/rules/input/*.md`).

Flag, as faults on the unit you are reading (with the other unit in `other`):

- **the same conduct punished differently by two laws in force** (for example a
  false statement to evade tax in Lei 4.729/1965, art. 1º and in Lei
  8.137/1990, art. 1º or 2º): `conflictingFigures`, naming both penalties and
  saying which conduct both describe. Only when the words describe the same
  conduct, not merely a related one; a later special law that the doctrine
  says replaced an earlier one is still a conflict in the text while both are
  printed in force.
- **a citation of a provision whose meaning changed**: a law that cites the
  Criminal Code by an article number the 1984 reform of the General Part or a
  later law renumbered or rewrote, so that the article cited exists but is now
  about something else: `wrongReference`. (A cited unit that no longer exists
  at all is found by the program; do not flag it.)
- **an outdated name**: a currency (cruzeiros, cruzeiros novos, contos de réis,
  BTN, ORTN), an organ that no longer exists (Departamento Nacional de
  Abastecimento e Preços, SUNAB), the crime "quadrilha ou bando" (renamed
  "associação criminosa" by Lei 12.850/2013): `staleName`.
- **a fine fixed in a currency or index that no longer exists**, while CP art.
  49 sets fines in dias-multa: `staleName`, quoting the amount.
- **an extinction of punishability by payment, or a condition for prosecution,
  that one law grants and another denies for the same crime**: `contradiction`.

Do not flag doctrinal debates, policy choices, or court decisions. Each flag
must rest on the words of the two units you name.
