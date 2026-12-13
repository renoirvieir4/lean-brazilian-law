# Reading lint of PL nº 4/2025 (the Civil Code reform bill, as filed)

You are reading the bill that would rewrite the Brazilian Civil Code, article by article, to find faults in the
bill's own words: the kind of fault a careful legislative drafter would send back before the bill is voted. A program
has already checked the bill's structure (numbering, revoked numbers reused, citations of provisions that would not
exist or not be in force, missing "(NR)" marks, the unnumbered articles of Livro VI); those findings are listed beside
each article, and you must not repeat them. A second reader will check every fault you flag, so flag only what the
words themselves show, with a precise reason. Most articles have no fault.

## Input

`review/bill/input/batch-NN.md`: for each article the bill writes, its label, the bill's words unit by unit (paths:
`""` caput, `"I"` inciso, `"pu"` parágrafo único, `"p2"` § 2º, `"p2/I"`, `"I/a"`; `"…"` a bare dotted line), the
same article in the Code in force today (for comparison), and the mechanical findings already made.

The labels "LVI.n" are the articles of the new Livro VI (Direito Civil Digital), which the filed bill prints with no
number ("Art. ."); n is their order.

## What to look for (fault kinds)

| kind | when |
|---|---|
| `contradiction` | two rules of the amended Code (this article against another the bill writes or keeps) that cannot both be followed in some case; name the other unit in `other` |
| `conflictingFigures` | two figures for the same thing that disagree (a number and its words, a count and its list, two periods or amounts for the same act) |
| `conflictingDefinition` | one term defined two different ways where both apply |
| `circular` | a definition that depends on itself |
| `vacuousCondition` | a condition or exception that can never be met, or a rule that can never apply |
| `gap` | a case the rule plainly means to cover that none of its branches reaches |
| `wrongReference` | a citation of a provision that exists (in the amended Code) but cannot be the one meant (say which is meant if you can) |
| `wrongWord` / `missingWord` / `extraWord` | a slip in wording whose meaning is still clear |
| `punctuation` | a slip in punctuation that changes or obscures the structure (a unit not closed, a list not separated) |
| `staleName` | names an institution, office, register or law that no longer exists under that name |
| `other` | anything else, explained |

Not faults here: policy disagreements, constitutional questions, doctrinal preferences, style that is merely
unusual, and anything the mechanical lint already lists.

## Output

One JSON file per article of your batch, `review/bill/out/<label>.json` (e.g. `review/bill/out/1.829.json`,
`review/bill/out/LVI.12.json`), even when it has no fault:

```json
{"art": "1.829", "faults": [
  {"path": "I", "kind": "wrongReference", "quote": "words copied exactly from the bill's words of that unit",
   "other": [{"art": "1.641", "path": ""}], "why": "one or two sentences"}
]}
```

`quote` must be copied character for character from the bill's words of that unit as given in the input. `other`
lists the other units involved (may be `[]`). Write the files with a short python3 script.

Run `python3 -I tools/bill_check.py --batch NN` after every few articles and at the end, and fix every problem until
it prints OK. Do not edit anything outside `review/bill/out/`.
