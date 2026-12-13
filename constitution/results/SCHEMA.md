# results/: the columns

The fault files (`faults.csv`, `faults.jsonl`, `by-family/*.csv`, `logical.csv`) share these columns, after the schema
of Lexifina's [lean-us-law](https://github.com/lexifina/lean-us-law) (`results/SCHEMA.md` there), with three added:
`origin`, `origin_reason` and `introduced_by`.

| column | meaning |
|---|---|
| `id` | the fault's identifier; the Lean value carries the same `id` in `BrConst/Faults.lean` |
| `family` | `reference`, `numbering`, `wording`, `logic` or `outdated` |
| `kind` | the fault's kind (below) |
| `basis` | `proved` (Lean's kernel proves it from the official structure or words), `mechanical` (a program check finds it; the kernel proves the textual half), `reading` (two independent readings agree; never marked proved) |
| `citation` | where the faulty words are |
| `words` | the words, quoted from the official text |
| `target_citation` | the other provision involved: the one cited, the one in conflict, the one repeated |
| `explanation` | what is wrong, in one or two sentences |
| `severity` | `high` (the law, read as written, does something it plainly does not mean, or cannot be followed), `medium` (a citation or name that misleads), `low` (a slip whose meaning is clear) |
| `source` | which check or reading found it |
| `shape` | for figures and conditions: `two figures`, `words`, `never applies`, `always true`, `past when written`, `target absent`, `target revoked or vetoed` |
| `screen_note` | a caution for the reader, where one applies |
| `featured` | `true` for the faults described at length in `LOGIC.md` and the README |
| `origin` | `law` (the words are the law's: the Constitution as promulgated in 1988, or the amendment that wrote them) or `compilation` (the words are in the Presidency's compiled text but not in the text as promulgated); see `results/fault-origin.json` |
| `origin_reason` | the source checked, and what it says |
| `introduced_by` | the law that wrote the faulty words, or that broke them later |

Kinds, by family (Lexifina's current name in brackets where it differs):

* reference: `danglingRef` (the cited unit does not exist), `refToInactive` (it is revoked or vetoed), `wrongReference` (it exists but cannot be the one meant)
* numbering: `duplicateDesignation`, `designationGap`, `draftingRule` (against LC 95/1998, which art. 1º, parágrafo único, extends to the amendments, or the text's own convention)
* wording: `wrongWord`, `missingWord`, `extraWord`, `punctuation`, `figureSlip` (a figure that disagrees with its own words)
* logic: `contradiction` (conflicting rules: two rules that cannot both be followed, nothing deciding which wins),
  `conflictingFigures` (two figures for one thing that disagree), `conflictingDefinition` (one term given two meanings in
  overlapping scopes, with no rule of priority), `circular` (a definition that depends on itself, so its meaning cannot be
  settled), `vacuousCondition` [`impossibleRule`] (a rule, condition or exception that can never apply or never be met,
  or a restriction that every case meets), `gap` (a case the rule plainly means to cover that none of its branches reaches)
* outdated: `expired`, `staleName`, `heldUnconstitutional` (the Supreme Federal Court held the words unconstitutional and the compilation prints them in force), `supersededByAmendment`
