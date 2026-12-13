# Rules layer: encoding spec (Código Civil, Lei nº 10.406/2002)

You are encoding the Brazilian Civil Code, article by article and unit by
unit, into typed rules ("normas"), and flagging logical faults you find while
reading. A program will check your output mechanically, and then the Lean
kernel will check it again. A second reader will then re-read your encoding
against the text. Accuracy matters more than speed. Read every unit.

## Input

`review/rules/input/batch-NN.md` lists your articles in order. For each
article you get its heading context, and for each unit its path, its status,
its exact words, its amendment notes, and the citations a program already read
in it (with the unit each one resolves to).

Paths: `""` the article itself (caput); `"I"` inciso I of the caput; `"I/a"`
alínea a; `"pu"` parágrafo único; `"p2"` § 2º; `"p2/I"` inciso I of § 2º.
Article labels are as printed: `"1.829"`, `"980-A"`, `"1.358-J"`.

Only units with status `inForce` and non-empty words are encoded. Revoked
and vetoed units are listed for context only. Do not encode them.

## Output

One JSON file per article: `review/rules/out/<label>.json`, for example
`review/rules/out/1.829.json`. Write it with a short python3 script, or with
the Write tool, UTF-8. Shape:

```json
{
  "art": "1.829",
  "units": [
    {"path": "", "rules": [], "faults": [], "note": "lead-in: introduces the order of succession in the incisos"},
    {"path": "I", "rules": [
       {"kind": "effect",
        "who": "descendentes; cônjuge sobrevivente",
        "what": "Na sucessão legítima, são chamados em primeiro lugar os descendentes, em concorrência com o cônjuge sobrevivente, salvo nas exceções do inciso.",
        "cond": ["sucessão legítima aberta"],
        "exc": ["cônjuge casado com o falecido no regime da comunhão universal", "cônjuge casado no regime da separação obrigatória de bens", "regime da comunhão parcial sem bens particulares deixados pelo autor da herança"],
        "when": "", "amt": "", "scope": "",
        "refs": [{"art": "1.640", "path": "pu"}],
        "quote": "aos descendentes, em concorrência com o cônjuge sobrevivente"}
     ],
     "faults": [
       {"kind": "wrongReference",
        "quote": "(art. 1.640, parágrafo único)",
        "other": [{"art": "1.641", "path": ""}],
        "why": "The parenthesis explains 'separação obrigatória de bens', but art. 1.640, parágrafo único concerns the choice of regime by pacto antenupcial; the mandatory separation regime is in art. 1.641."}
     ],
     "note": ""}
  ]
}
```

Every unit of the article that is `inForce` with non-empty words must appear
exactly once in `units`, in the order of the input. Paths must be exactly as
given.

### A rule

| field | meaning |
|---|---|
| `kind` | one of the kinds below |
| `who` | who bears the rule or is affected (titular / destinatário), in Portuguese, short; `"-"` if no one in particular |
| `what` | the rule in your own words, in Portuguese, one or two sentences, self-contained (an inciso's rule must include what its caput's lead-in says) |
| `cond` | conditions under which it applies (list of short Portuguese phrases; `[]` if none) |
| `exc` | exceptions and savings ("salvo", "exceto", "ressalvado", "não se aplica") (list; `[]` if none) |
| `when` | time, deadline or period the rule sets, as words ("no prazo de dez anos"), or `""` |
| `amt` | amount, fraction, percentage or count it sets ("um terço da herança", "2% (dois por cento)"), or `""` |
| `scope` | for a definition, where it applies ("para os efeitos deste Código"); otherwise `""` |
| `refs` | every provision of this Code the rule relies on, as `{"art", "path"}`; use the machine-read citations given in the input when they are right; `[]` if none |
| `quote` | words copied EXACTLY, character for character, from THIS unit's words as given in the input (same accents, spacing, punctuation). The program checks it is a substring. Prefer the whole unit's words if under ~300 characters; otherwise the operative clause. |

Kinds:

- `duty`: someone must do something ("deve", "é obrigado", "responderá", "pagará")
- `prohibition`: someone must not ("não pode", "é vedado", "é defeso", "não podem casar")
- `permission`: someone may ("pode", "é lícito", "é facultado")
- `power`: competence to create or change legal positions of others (an organ, a judge, an assembly "compete", "poderá decretar")
- `right`: a subjective right held against someone ("tem direito a", "assiste o direito de")
- `exemption`: someone is freed from a duty or liability ("não responde", "não está obrigado", "fica isento")
- `definition`: what a term means or what belongs to a class ("considera-se", "diz-se", "são bens imóveis", "entende-se por")
- `presumption`: "presume-se", "reputa-se", relative or absolute
- `invalidity`: an act is null, voidable, ineffective ("é nulo", "é anulável", "não terá eficácia")
- `effect`: a legal consequence or state that follows by law (personality begins, a right extinguishes, prescription runs, succession is deferred)
- `procedure`: form, registration, proof or steps required ("far-se-á por escritura pública", "será registrado")
- `other`: transitional, revoking or vacatio clauses, and anything that fits none of the above (say why in `what`)

A unit may state more than one rule (for example a permission and its
exception as a separate prohibition). A caput that only introduces a list
("São absolutamente incapazes:", "Não podem casar:") gets `"rules": []` and a
`"note"` saying it is a lead-in; each inciso then carries the full rule.
A unit with no rule of its own (a pure heading-like sentence) gets
`"rules": []` with a `"note"` saying why. Never leave `note` empty when
`rules` is empty.

### A fault

Flag a fault only when the words themselves show it, and say exactly why.
Most units have no fault. A false fault is worse than a missed one.

| kind | when |
|---|---|
| `contradiction` | two rules of this Code that cannot both be followed in some case (name the other unit in `other`) |
| `conflictingFigures` | two figures for the same thing that disagree (a number and its words, a count and its list, two periods for the same act) |
| `circular` | a definition that depends on itself |
| `conflictingDefinition` | one term defined two different ways where both apply |
| `vacuousCondition` | a condition or exception that can never be met, or a rule that can never apply |
| `gap` | a case the rule plainly means to cover that none of its branches reaches |
| `wrongReference` | a citation that exists but cannot be the provision meant (give the one meant in `other` if you can) |
| `wrongWord` / `missingWord` / `extraWord` | a slip in wording whose meaning is still clear |
| `staleName` | names an institution, office, register, or law that no longer exists under that name |
| `expired` | a deadline or date already past, still worded as live |
| `other` | anything else, explained |

A fault's `quote` must be copied exactly from THIS unit's words (same rule as
a rule's quote). `other` lists the other units involved, as `{"art","path"}`
(may be `[]`). `why` is one or two sentences, in English or Portuguese.

Do not flag a provision as unconstitutional or overruled by a court: that is
curated separately from official records. Do not flag a citation only because
its target is revoked: the program already finds those. Do flag one whose
target is in force but is plainly the wrong provision.

## Check your work

After each group of articles, run:

```
python3 -I tools/rules_check.py --batch NN
```

It lists every problem: missing units, a quote not found word for word, an
unknown kind, a reference to a unit that does not exist, an empty note on an
empty rule list. Fix every problem it lists and run it again until it prints
`OK`. Do not finish with errors.

Work through the batch in order, a few articles at a time, writing each
article's file as you go. Do not skip articles. Do not edit any file outside
`review/rules/out/`.
