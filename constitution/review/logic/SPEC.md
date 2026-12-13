# Logic sweep: conflicting definitions, conflicting figures, conflicting rules, circular definitions, vacuous conditions

You are reading Brazilian law for five kinds of logical fault, with the criteria Lexifina used for US law
(lexifina/lean-us-law, REPORT.md and the blog post "Logical errors in US law"). A program gathered every place one
of them could be (`review/logic/input/<file>.md`); your job is to read each candidate against the law's own words and
report the ones that are real. A second reader will then confirm or reject each of your findings, and only the ones
two readings agree on are published. **A pattern is not an error**: most candidates are fine. A false finding is worse
than a missed one.

## The five kinds, and what is not one

| kind | the fault | not a fault |
|---|---|---|
| `conflictingDefinition` | one term given two meanings in overlapping scopes, with no rule of priority | one definition's scope lies inside the other's (the narrower governs); the scopes do not overlap ("para os efeitos deste Capítulo" vs another chapter); one definition is spent or revoked; the words leave it open |
| `conflictingFigures` | two figures for one thing that disagree: two periods, amounts, ages, counts or fractions for the same act, right or duty, nothing deciding which wins; or a figure that disagrees with its own words, sum, count or range | different figures for different cases (a different act, person or circumstance); a general figure and a stated special one ("salvo", "exceto", "no caso de") |
| `contradiction` | conflicting rules: two rules that cannot both be followed, nothing deciding which wins | a rule and its exception; a special rule beside a general one when the text frames it as special; two rules for different cases; a rule and a sanction for breaking it |
| `circular` | a definition that depends on itself, so its meaning cannot be settled | a definition that repeats a word of the term but still reads clearly ("bens imóveis são o solo e tudo quanto se lhe incorporar"); a definition by list |
| `vacuousCondition` | a rule, condition or exception that can never apply or never be met (shapes: `never applies`, `past when written`, `shares` that cannot add up); or a restriction that every case meets, so it restricts nothing (shape: `always true`) | a condition that is rare but possible; a condition that depends on facts outside the text |

A conflict between a provision and one that a later law changed is still a conflict in the text when both are printed in
force and neither says which wins: an implicit revocation (doctrine's answer) is not something the text decides. Say so
in the explanation.

## Output

Write `review/logic/out/<file>.json` (the input's name: `definitions.json`, `figures.json`, `rules.json`, `vacuous.json`),
a list of findings, with a short python3 script or the Write tool, UTF-8:

```json
[
 {"kind": "conflictingFigures",
  "site": {"art": "1.234", "path": "p1"},
  "quote": "words copied exactly from the site unit's words",
  "other": [{"art": "1.240", "path": "", "quote": "words copied exactly from that unit's words"}],
  "shape": "two figures",
  "severity": "high",
  "explanation": "Two or three plain English sentences: what each provision says, why both apply to the same case, what the reader cannot tell.",
  "candidate": "the heading of the candidate in the input (e.g. 'pair (similarity 0.52)' plus the two citations), or 'own' if you found it beside the candidates"}
]
```

* `quote` and every `other[].quote` must be copied character for character from that unit's words as printed in the input
  (the program checks they are substrings). Keep them short: the operative phrase.
* `severity`: `high` when the law, read as written, cannot be followed or does something it plainly does not mean;
  `medium` when the conflict is real but practice has settled it; `low` for a slip whose meaning is clear.
* `art` is the qualified article label as the input prints it ("CF:5", "ADCT:107-A", "EC103:20"); `path` the unit
  path (`""` the caput, `"I"`, `"p2"`, `"pu"`, `"p2/I"`).
* The corpus is the Constitution (`CF:`), the ADCT (`ADCT:`) and the amendments' own articles (`EC103:20`): transition
  rules, effective dates and revocations. A transitional rule whose period has ended is spent by design, not a fault; a
  transition and the permanent rule it phases in are not in conflict when the transition says when each applies; a later
  amendment that updates a figure of an earlier one is not a conflict unless both are printed as governing the same case
  at the same time. A rule that could never apply even on the day it was written (a date already past) is
  `vacuousCondition`, shape `past when written`.
* Already found by programs and proved, so not to be reported again: the bracket tables of arts. 29, IV and 29-A
  (overlaps at 100.000 and 1.350.000 inhabitants, the gap at 8.000.001), art. 14, § 8º (exactly ten years of service),
  EC 52/2006, art. 2º (the 2002 elections).
* An empty list `[]` is a valid answer.

Then run `python3 -I tools/logic_check.py <file>` (from the project root) and fix every problem until it prints OK.

## How to read

Go through the input file in order, all of it (read it in parts). For each candidate, read both units' words, not
only the encoded rule (the encoding can be wrong). Ask: do both apply to the same case? Does anything in either text
decide which wins? Can the condition ever be met, can it ever fail? Note every finding as you go. You may report a
fault of these five kinds that you notice outside the candidates ("candidate": "own").

Do not edit anything except `review/logic/out/`.
