# Cross reading: the second reading

You are the second, independent reader of one batch of the cross-check of a Brazilian code against the Federal
Constitution. Read `review/cross/SPEC.md` first: the kinds, the rules of judgment and the tools are the same for you.
The first reader's output is `review/cross/out/<batch>.json`; the batch is `review/cross/input/<batch>.md`.

1. **Judge every finding of the first reading**, in order: read the code unit and every target unit in full (with
   `tools/cf_show.py`), and decide whether the words show the fault as described. Confirm only if they do; reject it if it
   is a misreading, a pattern that is not an error (the code carries out what the Constitution leaves to the law, a
   restriction the Constitution allows, different cases), a balancing of principles rather than two rules, a fault
   inside the code alone, or a court's holding rather than the words. When you confirm, you may correct `kind`, `quote`,
   `target`, `shape`, `severity` or `explanation`.
2. **Read the whole batch again yourself**, every article, for faults the first reader missed, by the same criteria. Do
   not stop at the hints: the constitutional unit that matters often shares no word with the code.
3. Write `review/cross/review/<batch>.json`:

```json
{"batch": "cc-12",
 "verdicts": [
  {"verdict": "confirmed", "reason": "why, from the words", "explanation": "optional corrected explanation"},
  {"verdict": "rejected", "reason": "why not, from the words"}
 ],
 "added": [ {"kind": "...", "site": {...}, "quote": "...", "target": [...], "shape": "...", "severity": "...", "explanation": "..."} ]
}
```

`verdicts` has one entry per first-reading fault, in the same order (an empty list when there were none). `added` holds
your own findings in the first reading's shape. Then run `python3 -I tools/cross_check.py --review <batch>` until it
prints OK. Be strict: a false finding is worse than a missed one. Do not edit anything except
`review/cross/review/<batch>.json`.
