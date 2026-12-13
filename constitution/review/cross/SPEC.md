# Cross reading: the Civil Code and the criminal laws against the Constitution

You are reading Brazilian codes against the Federal Constitution of 1988 (with the ADCT and the amendments' own articles,
as in force after EC 142 of 3 December 2026) for logical faults between them, with the criteria Lexifina used for US law
(lexifina/lean-us-law and the blog post "Logical errors in US law"). Your batch (`review/cross/input/<batch>.md`) prints
every unit in force of about 100 to 190 code articles, and beside each article the constitutional units that share the
most words with it. **Those are hints only**: the unit that matters often shares no word with the code (CF 226, § 6º says
"divórcio" and nothing about "separação"), so think of the whole Constitution, and read the official words with the
tools before you report anything. A second reader will confirm or reject each finding and read the batch again; only
what two readings agree on is published. **A pattern is not an error**: almost every article is fine. A false finding is
worse than a missed one.

Tools (from the project root):

```sh
python3 -I tools/cf_show.py CF:226 p6        # one unit (paths: "" caput, I, p2, pu, p8-A/II/d, XLVII/b)
python3 -I tools/cf_show.py CF:5             # every unit of an article
python3 -I tools/cf_show.py CC:1.580         # a code article (CC:, CP:, L7492:, L9613:, CPP:, ...)
python3 -I tools/search.py "caráter perpétuo" # search the Constitution, accents ignored
```

## The kinds, and what is not one

The **site** of a fault is always the code's unit; the **target** is the constitutional unit (or units) it is inconsistent
with.

| kind | the fault | not a fault |
|---|---|---|
| `contradiction` | the code's rule and a constitutional rule cannot both be followed in some case, nothing in either text deciding which wins: a crime or penalty for conduct a constitutional rule expressly guarantees; a penalty of a kind the Constitution forbids; a condition or a delay on what the Constitution grants without it; a power the Constitution denies; a difference of treatment where the Constitution's own rule says the persons are equal and makes no such distinction | the code carries out, repeats or details the Constitution; the Constitution leaves the matter to the law ("na forma da lei", "nos termos da lei", "salvo nos casos previstos em lei", "a lei disporá") and the code stays within the limits it sets; a restriction the Constitution allows; different cases; a rule and its exception |
| `conflictingFigures` | the code and the Constitution set different figures for the same thing: an age, a period, an area, an amount, a share | different figures for different cases; a code figure inside a range the Constitution leaves open |
| `conflictingDefinition` | the code gives a term the Constitution uses in the same field a meaning the Constitution's words exclude, in overlapping scopes | the code defines a term for its own purposes ("para os efeitos deste Código", "para os fins penais") where the Constitution does not use it in that field; the code's meaning is narrower and sits inside the Constitution's |
| `circular` | a code definition that runs through the Constitution back to itself, so its meaning cannot be settled | a definition that repeats a word of the term but reads clearly; circular definitions inside a code alone (its own project sought them) |
| `vacuousCondition` | a code condition, exception or rule that the Constitution makes impossible to meet or to apply (it requires an act, a status or an institution the Constitution abolished or forbids), or makes always true so it restricts nothing | a condition that is rare but possible; one that depends on facts or on other laws |
| `gap` | a case the code rule plainly means to cover that none of its branches reaches once read with the Constitution (the code lists the cases the Constitution has since widened, and a constitutional case falls through) | a matter the code does not touch; a case another law covers |
| `staleName` (family outdated) | the code names a body, office, institution, territory or procedure of the constitutional order that the Constitution of 1988 or an amendment abolished or renamed | a name still used by the Constitution; a historical reference that says so |

Rules of judgment:

* **Words, not weight.** Report only where the words of a constitutional rule (a specific right, prohibition, figure,
  condition or competence) and the code's words cannot both be followed. A conflict that exists only through the weight
  of a principle (dignity, proportionality, reasonableness, social function, free enterprise) against the code is a
  balancing for a court, not a contradiction. A vague term alone is not a fault.
* **Hierarchy is doctrine's answer.** The Constitution prevails over the codes, and a provision of a law older than
  5 October 1988 (the Penal Code of 1940, the Leis 1.521/1951, 4.729/1965, 6.385/1976) that conflicts with it was not
  received. Neither text says so: when both are printed in force and cannot both be followed, it is a fault. Say in the
  explanation that the Constitution prevails and the code's provision is not received (older law) or unconstitutional
  (newer law).
* **The Constitution's own exceptions count** (the death penalty in a declared war, art. 5º, XLVII, a; the arrest of the
  debtor of alimony, art. 5º, LXVII; the differences the Constitution itself makes between men and women).
* **Courts.** A holding of the Supreme Court is not your test; the words are. Do not report a provision as struck down:
  another reader researches the holdings. If you know a holding about a unit of your batch, list it under `holdings`
  (a lead, not a fault).
* **Not here.** Faults inside a code alone (wording, numbering, its own contradictions) belong to the code's project.

## Output

Write `review/cross/out/<batch>.json` with a short python3 script or the Write tool, UTF-8:

```json
{"batch": "cc-12",
 "read": ["CC:1.511", "CC:1.512", "... every article label of the batch"],
 "faults": [
  {"kind": "contradiction",
   "site": {"art": "CC:1.580", "path": "p2"},
   "quote": "words copied exactly from the code unit's words",
   "target": [{"art": "CF:226", "path": "p6", "quote": "words copied exactly from the constitutional unit's words"}],
   "shape": "two rules",
   "severity": "high",
   "explanation": "Two or three plain English sentences: what the code says, what the Constitution says, why both cannot be followed, and which prevails."}
 ],
 "holdings": [{"art": "CC:1.790", "path": "", "case": "RE 878.694", "note": "what you recall the Court held"}]
}
```

* `quote` and every `target[].quote` must be copied character for character from the unit's words (the checker tests
  substrings). Keep them short: the operative phrase.
* `shape`: `two rules`, `two figures`, `two meanings`, `self-reference`, `never applies`, `always true`,
  `case covered by no branch`, `value covered by no branch`, `abolished name`, `renamed body`, or `""`.
* `severity`: `high` when the code, read as written, cannot be followed or does something the Constitution forbids;
  `medium` when the conflict is real but practice or the courts have settled it; `low` for a slip whose meaning is clear.
* Labels as the input prints them: `CC:1.580`, `CP:97`, `L7492:4`, `CF:5`, `ADCT:107-A`, `EC103:20`; paths `""` (caput),
  `I`, `p1`, `pu`, `p2/I`, `I/a`.
* `"faults": []` is a valid answer, and the usual one.

Then run `python3 -I tools/cross_check.py <batch>` and fix every problem until it prints OK.

## How to read

Go through the batch in order, all of it (read it in parts), and list every article in `read`. For each unit ask: does
a constitutional rule speak to this case, its persons, its figure, its condition, its penalty? Check what you think the
Constitution says against its words with `cf_show.py` before reporting (the Constitution has been amended 142 times; your
memory of it may be out of date). Write the file, run the checker, and stop. Do not edit anything except
`review/cross/out/<batch>.json`.
