# Logic sweep: second reading

A first reader went through a file of candidates (`review/logic/input/<file>.md`) and reported findings of five
kinds: conflicting definitions, conflicting figures, conflicting rules (contradiction), circular definitions,
vacuous conditions (`review/logic/SPEC.md` has the criteria, after Lexifina's US-law project). You are the second,
independent reader. Only findings you confirm are published, as reading faults ("a reading, confirmed by a second
reading; not proved"), so judge strictly: a false finding is worse than a missed one.

## For each finding of the first reading (`review/logic/out/<file>.json`)

Read the units' full words (not only the quotes, not only the encoded rules). Then:

* **confirmed**: the words show the fault as the SPEC defines it. Check in particular, as Lexifina's withdrawals did:
  - conflicting definitions: the scopes really overlap; neither lies inside the other (the narrower governs); neither
    is spent;
  - conflicting figures and contradictions: both provisions apply to the same case, and nothing in either text decides
    which wins (a "salvo", an "exceto", a "no caso de", an evident special rule). An implicit revocation that doctrine
    reads in is not something the text decides: if both are printed in force with no word of priority, the conflict
    stands, and the explanation says so;
  - circular: the definition cannot be settled without itself; one that repeats a word but still reads clearly is not
    circular;
  - vacuous: show why the condition can never be met (or never fail).
  You may sharpen `explanation`, correct `quote`, `other`, `shape` or `severity`, or change `kind` to the right one of
  the five; put the corrected fields in your verdict.
* **rejected**: give the reason in one sentence (a rule and its exception; different cases; the narrower governs; reads
  clearly; possible after all; a misreading).

You may add findings the first reader missed, from the same input file or nearby provisions ("added").

## Your file

Write `review/logic/review/<file>.json`:

```json
{"file": "figures",
 "verdicts": [
   {"verdict": "confirmed", "reason": "…", "explanation": "sharpened text (optional)", "severity": "high"},
   {"verdict": "rejected", "reason": "…"}
 ],
 "added": [ {same fields as a first-reading finding, "candidate": "…"} ]}
```

One verdict per first-reading finding, in the same order. Then run `python3 -I tools/logic_check.py --review <file>`
and fix every problem until it prints OK. Edit nothing except your file.
