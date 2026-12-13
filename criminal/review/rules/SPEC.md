# Rules layer: encoding spec (Código Penal and the white-collar crime laws)

You are encoding Brazilian criminal law, article by article and unit by unit,
into typed rules ("normas"), and flagging faults you find while reading. A
program will check your output mechanically, then the Lean kernel will check it
again. A second reader will then re-read your encoding against the text.
Accuracy matters more than speed. Read every unit.

## Input

`review/rules/input/batch-NN.md` lists your articles in order. For each article
you get its instrument, its heading context, and for each unit its path, its
status, its designation, its marginal heading (rubrica) if any, its exact words,
its amendment notes, the citations a program already read in it (with the unit
each one resolves to), and, for penalty lines, the penalty the Lean kernel read
from the words.

Article labels carry their instrument: `"CP:121"` is art. 121 of the Código
Penal; `"L9613:1"` art. 1º of Lei nº 9.613/1998; `"L7492:4"`, `"L8137:1"`,
`"L6385:27-C"`, `"L12850:2"`, `"L8176:1"`, `"L1521:2"`, `"L4729:1"`,
`"L12846:5"`, `"L9099:89"`, `"CPP:28-A"`.

Paths: `""` the article itself (caput); `"I"` inciso I of the caput; `"I/a"`
alínea a; `"pu"` parágrafo único; `"p2"` § 2º; `"p2-A"` § 2º-A; `"p2/I"`
inciso I of § 2º; `"pena"` the penalty line under the caput; `"p1/pena"` the one
under § 1º.

Encode only units with status `inForce` and non-empty words, and **not** the
penalty lines (paths ending in `pena`, `pena2`, marked "PENALTY ... do not
encode"): the Lean kernel reads those itself. Revoked and vetoed units, and
penalty lines, are given for context only.

## Output

One JSON file per article: `review/rules/out/<INS>_<number>.json`, the label
with `:` replaced by `_`. For `CP:121` the file is `review/rules/out/CP_121.json`;
for `L9613:1`, `review/rules/out/L9613_1.json`. Write it with a short python3
script or the Write tool, UTF-8. Shape:

```json
{
  "art": "CP:121",
  "units": [
    {"path": "", "rules": [
       {"kind": "crime",
        "who": "qualquer pessoa (agente)",
        "what": "Matar alguém é crime de homicídio simples, punido com a pena do art. 121 (linha 'Pena').",
        "cond": [], "exc": [], "when": "", "amt": "", "scope": "",
        "refs": [],
        "quote": "Matar alguem:"}],
     "faults": [], "note": ""},
    {"path": "p1", "rules": [
       {"kind": "penaltyChange",
        "who": "juiz; agente do homicídio",
        "what": "O juiz pode reduzir a pena de um sexto a um terço se o agente mata impelido por motivo de relevante valor social ou moral, ou sob o domínio de violenta emoção logo após injusta provocação da vítima.",
        "cond": ["motivo de relevante valor social ou moral", "ou domínio de violenta emoção logo em seguida a injusta provocação da vítima"],
        "exc": [], "when": "", "amt": "de um sexto a um terço", "scope": "",
        "refs": [], "quote": "o juiz pode reduzir a pena de um sexto a um terço"}],
     "faults": [], "note": ""}
  ]
}
```

Every unit of the article that is `inForce`, has non-empty words and is not a
penalty line must appear exactly once in `units`, in the order of the input.
Paths must be exactly as given.

### A rule

| field | meaning |
|---|---|
| `kind` | one of the kinds below |
| `who` | who bears the rule or is affected (agente, funcionário público, juiz, Ministério Público, pessoa jurídica, instituição financeira...), in Portuguese, short; `"-"` if no one in particular |
| `what` | the rule in your own words, in Portuguese, one or two sentences, self-contained (an inciso's rule must include what its caput's lead-in says; a crime's rule names the conduct and says it is punished with the penalty of its penalty line) |
| `cond` | conditions under which it applies (list of short Portuguese phrases; `[]` if none) |
| `exc` | exceptions and savings ("salvo", "exceto", "ressalvado", "se o fato não constitui crime mais grave") (list; `[]` if none) |
| `when` | time, deadline or period the rule sets, or `""` |
| `amt` | amount, fraction or count it sets ("de um terço até a metade", "2/3 (dois terços)"), or `""` |
| `scope` | for a definition, where it applies ("para os efeitos penais", "para os fins desta Lei"); otherwise `""` |
| `refs` | every provision **of the corpus** the rule relies on, as `{"art", "path"}` with the qualified label (`{"art": "CP:155", "path": "p2"}`); use the machine-read citations given in the input when they are right; a provision of a law outside the corpus is not a ref; `[]` if none |
| `quote` | words copied EXACTLY, character for character, from THIS unit's words as given in the input (same accents, spacing, punctuation, including typos such as "alguem"). The program checks it is a substring. Prefer the whole unit's words if under ~300 characters; otherwise the operative clause. |

Kinds:

- `crime`: the unit describes a punishable conduct (tipo penal): the caput of a
  crime, an equivalent conduct ("Nas mesmas penas incorre quem ..."), a
  qualified or privileged form that states its own penalty inline ("A pena é de
  reclusão, de 2 a 8 anos, se ..."), or an inciso listing one conduct of a crime
- `penaltyChange`: an increase or decrease of the penalty ("aumenta-se de um
  terço", "reduz-se de um a dois terços"), an aggravating or mitigating
  circumstance, the rules for fixing, substituting or executing a penalty
- `extinction`: extinction of punishability, exemption from penalty, judicial
  pardon, "extingue-se a punibilidade", "é isento de pena", "o juiz pode deixar
  de aplicar a pena"
- `duty`: someone must do something ("deve", "é obrigado", "deverão comunicar")
- `prohibition`: someone must not ("não pode", "é vedado")
- `permission`: someone may ("pode", "é facultado")
- `power`: competence of an organ, a judge, the Ministério Público, an authority
- `right`: a subjective right ("tem direito a", "são direitos do colaborador")
- `exemption`: someone is freed from a duty or liability that is not a penalty
- `definition`: what a term means or what belongs to a class ("considera-se",
  "equipara-se", "entende-se por", "considera-se funcionário público")
- `presumption`: "presume-se", "reputa-se"
- `invalidity`: an act is null, ineffective ("são nulas de pleno direito")
- `effect`: a legal consequence that follows by law (effects of conviction,
  interruption of prescription, a crime is of public action)
- `procedure`: form, steps, proof, competence or rite ("procede-se mediante
  representação", "a ação penal é pública incondicionada")
- `other`: transitional, revoking or vacatio clauses, and anything that fits
  none of the above (say why in `what`)

A unit may state more than one rule. A caput that only introduces a list
("Constitui crime contra a ordem tributária suprimir ou reduzir tributo ...
mediante as seguintes condutas:") gets the crime rule if it describes the
conduct, or `"rules": []` with a `"note"` saying it is a lead-in when the
incisos carry the conduct. Never leave `note` empty when `rules` is empty.

### A fault

Flag a fault only when the words themselves show it, and say exactly why.
Most units have no fault. A false fault is worse than a missed one.

| kind | when |
|---|---|
| `contradiction` | two rules of the corpus that cannot both be followed in some case (name the other unit in `other`) |
| `conflictingFigures` | two figures for the same thing that disagree (a number and its words, two penalties for the same conduct, two periods for the same act) |
| `circular` | a definition that depends on itself |
| `conflictingDefinition` | one term defined two different ways where both apply |
| `vacuousCondition` | a condition or exception that can never be met, or a rule that can never apply |
| `gap` | a case the rule plainly means to cover that none of its branches reaches |
| `wrongReference` | a citation that exists but cannot be the provision meant (give the one meant in `other` if you can) |
| `wrongWord` / `missingWord` / `extraWord` / `punctuation` | a slip in wording or punctuation whose meaning is still clear |
| `staleName` | names an institution, office, currency, crime name or law that no longer exists under that name ("cruzeiros", "contos de réis", "quadrilha ou bando" after Lei 12.850/2013 renamed art. 288, "Departamento Nacional de Abastecimento e Preços") |
| `expired` | a deadline or date already past, still worded as live |
| `other` | anything else, explained |

A fault's `quote` must be copied exactly from THIS unit's words (same rule as
a rule's quote). `other` lists the other units involved, as `{"art","path"}`
with qualified labels (may be `[]`). `why` is one or two sentences, in English
or Portuguese.

Do not flag a provision as unconstitutional or overruled by a court: that is
curated separately from official records. Do not flag a citation only because
its target is revoked: the program already finds those (the input shows them).
Do flag one whose target is in force but is plainly the wrong provision. Do not
flag criminal policy (a penalty you find too high or too low) unless the law
itself contradicts it: two penalties for the same conduct, a qualified form
milder than its simple form, a fraction range that runs backwards.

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
