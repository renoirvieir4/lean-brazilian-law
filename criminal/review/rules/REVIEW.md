# Rules layer: second reading (review protocol)

A first reader encoded each unit of the corpus (Código Penal and the white-collar crime laws) as typed rules, following
`review/rules/SPEC.md`. You are the second, independent reader. You check the
encoding against the Portuguese words, fix what is wrong, and judge every fault
the first reader flagged. Your verdicts are recorded and published as the
measured accuracy of the first reading, so judge strictly and honestly.

## What to read

- `review/rules/SPEC.md`: the encoding rules (kinds, fields, fault kinds).
- `review/rules/input/batch-NN.md`: the official words of every unit in your batch.
- `review/rules/out/<INS>_<number>.json`: the first reader's encoding, one file per article.

## What to check, per unit in force

1. **kind**: the right kind for what the words do (crime / penaltyChange / extinction / duty / prohibition /
   permission / power / right / exemption / definition / presumption / invalidity / effect / procedure / other).
   Penalty lines (paths ending in `pena`) are not encoded; the kernel reads them.
2. **who / what**: the statement says what the words say, no more and no less. An inciso's statement includes its
   caput's lead-in. Nothing invented, nothing important left out. Portuguese.
3. **cond / exc**: every condition and every exception or saving in the words is there; none that is not.
4. **when / amt / scope**: periods, amounts, fractions and the scope of definitions are carried when the words set them.
5. **refs**: every provision of the corpus the words cite is in `refs`, with qualified labels ("CP:155"), and nothing
   else (a law outside the corpus is not a ref). Check also the machine-read citations shown in the input: if one is
   resolved to the wrong unit, say so in your log (`"citations"` below).
6. A unit that states two rules has two; a lead-in has `rules: []` with a note.

Fix every error directly in the article's file. Keep quotes exact (the validator checks them).

## Faults

For each fault the first reader flagged, decide:

- **confirmed**: the words themselves show the fault as described. You may sharpen `why`. Add `"secondReading": "confirmed"`
  to the fault object.
- **rejected**: not a fault (a misreading, normal drafting, a matter of policy rather than logic, a revoked target
  that the program already finds). Remove it from the file.

You may add a fault you find yourself; add `"secondReading": "added"` to it (it will get its own confirmation later).
In a batch marked `whiteCollar`, also read review/rules/WHITECOLLAR.md and judge the cross-law faults by the words of
both units named. Be strict: a contradiction must be two rules of the corpus that cannot both be followed in some case; a wrongReference
must cite a provision that exists but cannot be the one meant. Policy criticism, doctrinal debate and constitutional
questions are not faults here.

## Your log

Write `review/rules/review/batch-NN.json`:

```json
{"batch": "NN",
 "units": [{"art": "CP:121", "path": "", "verdict": "ok"},
           {"art": "CP:121", "path": "p1", "verdict": "fixed", "fields": ["amt", "what"], "note": "omitted the fraction ..."}],
 "citations": [{"art": "CP:92", "path": "p2", "citation": "§§ 1º e 2º do art. 240", "verdict": "wrong", "should": "external: Lei nº 8.069/1990"}],
 "faults": [{"art": "CP:121", "path": "", "kind": "wrongWord", "verdict": "confirmed", "why": "..."},
            {"art": "...", "path": "...", "kind": "...", "verdict": "rejected", "why": "..."},
            {"art": "...", "path": "...", "kind": "...", "verdict": "added", "why": "..."}],
 "summary": {"units": 0, "ok": 0, "fixed": 0, "faultsConfirmed": 0, "faultsRejected": 0, "faultsAdded": 0}}
```

One `units` entry for every unit in force of the batch, `ok` or `fixed` (with the fields you changed). Write the
log with a python3 script as you go (it is long). At the end run

```
python3 -I tools/rules_check.py --batch NN
```

and fix every problem until it prints `OK`. Do not edit anything outside `review/rules/out/` and
`review/rules/review/`, and do not touch articles outside your batch.
