# Rules layer: encoding spec (Constituição Federal de 1988, ADCT, and the amendments' own articles)

You are encoding the Brazilian Federal Constitution, article by article and unit
by unit, into typed rules ("normas"), and flagging faults you find while
reading. A program will check your output mechanically, then the Lean kernel
will check it again. A second reader will then re-read your encoding against
the text. Accuracy matters more than speed. Read every unit.

## Input

`review/rules/input/batch-NN.md` lists your articles in order. For each article
you get its instrument, its heading context, and for each unit its path, its
status, its designation, its exact words, its amendment notes, and the
citations a program already read in it (with the unit each one resolves to).

Article labels carry their instrument: `"CF:5"` is art. 5º of the Constitution;
`"ADCT:107-A"` art. 107-A of the Ato das Disposições Constitucionais
Transitórias; `"EC103:20"` art. 20 of Emenda Constitucional nº 103/2019 (an
amendment's own article, a constitutional norm that is not written into the
Constitution's text: transition rules, effective dates, revocations);
`"ECR1:2"` art. 2º of Emenda Constitucional de Revisão nº 1/1994;
`"EC2:único"` the "Artigo único" of EC nº 2/1992.

Paths: `""` the article itself (caput); `"I"` inciso I of the caput; `"I/a"`
alínea a; `"I/a/1"` item 1; `"pu"` parágrafo único; `"p2"` § 2º; `"p2-A"`
§ 2º-A; `"p2/I"` inciso I of § 2º; `"IV-A"` inciso IV-A.

Encode only units with status `inForce` and non-empty words. Revoked and vetoed
units are given for context only. An amendment's articles that only write text
into the Constitution ("O art. 40 da Constituição Federal passa a vigorar com a
seguinte redação: ...") are marked AMENDING in the input and are not encoded:
their text is read where it now stands.

## Output

One JSON file per article: `review/rules/out/<INS>_<number>.json`, the label
with `:` replaced by `_`. For `CF:5` the file is `review/rules/out/CF_5.json`;
for `ADCT:107-A`, `review/rules/out/ADCT_107-A.json`; for `EC2:único`,
`review/rules/out/EC2_único.json`. Write it with a short python3 script or the
Write tool, UTF-8. Shape:

```json
{
  "art": "CF:14",
  "units": [
    {"path": "", "rules": [
       {"kind": "right",
        "who": "cidadãos (eleitores)",
        "what": "A soberania popular é exercida pelo sufrágio universal e pelo voto direto e secreto, com valor igual para todos, e, nos termos da lei, por plebiscito, referendo e iniciativa popular.",
        "cond": [], "exc": [], "when": "", "amt": "", "scope": "",
        "refs": [],
        "quote": "A soberania popular será exercida pelo sufrágio universal e pelo voto direto e secreto, com valor igual para todos, e, nos termos da lei, mediante:"}],
     "faults": [], "note": ""},
    {"path": "p3/VI/a", "rules": [
       {"kind": "definition",
        "who": "candidato a Presidente, Vice-Presidente da República ou Senador",
        "what": "É condição de elegibilidade para Presidente, Vice-Presidente da República e Senador ter a idade mínima de trinta e cinco anos.",
        "cond": [], "exc": [], "when": "", "amt": "trinta e cinco anos (idade mínima)", "scope": "",
        "refs": [], "quote": "trinta e cinco anos para Presidente e Vice-Presidente da República e Senador;"}],
     "faults": [], "note": ""}
  ]
}
```

Every unit of the article that is `inForce`, has non-empty words and is not
AMENDING must appear exactly once in `units`, in the order of the input. Paths
must be exactly as given.

### A rule

| field | meaning |
|---|---|
| `kind` | one of the kinds below |
| `who` | who holds the right, bears the duty, has the competence or is affected (União, Estados, Municípios, Congresso Nacional, Presidente da República, STF, servidor público, contribuinte, segurado...), in Portuguese, short; `"-"` if no one in particular |
| `what` | the rule in your own words, in Portuguese, one or two sentences, self-contained (an inciso's or alínea's rule must include what its caput's lead-in says) |
| `cond` | conditions under which it applies (list of short Portuguese phrases; `[]` if none) |
| `exc` | exceptions and savings ("salvo", "exceto", "ressalvado", "observado o disposto em") (list; `[]` if none) |
| `when` | time, deadline, period, date or term the rule sets ("até 31 de dezembro de 2032", "mandato de quatro anos", "a partir de 2027"), or `""` |
| `amt` | amount, percentage, fraction, quorum, age or count it sets ("três quintos dos votos", "18% (dezoito por cento)", "trinta e cinco anos", "onze Ministros"), or `""` |
| `scope` | for a definition, where it applies ("para os fins deste artigo", "para efeito do disposto no § 2º"); otherwise `""` |
| `refs` | every provision **of the corpus** the rule relies on, as `{"art", "path"}` with the qualified label (`{"art": "CF:100", "path": "p15"}`); use the machine-read citations given in the input when they are right; a law outside the corpus (a lei complementar, a statute) is not a ref; `[]` if none |
| `quote` | words copied EXACTLY, character for character, from THIS unit's words as given in the input (same accents, spacing, punctuation). The program checks it is a substring. Prefer the whole unit's words if under ~300 characters; otherwise the operative clause. |

Kinds:

- `right`: a fundamental right or guarantee, a social right, a political right,
  a right of a servant or a taxpayer ("é assegurado", "são direitos", "ninguém
  será", "todos têm direito")
- `duty`: someone must do something ("deve", "deverá", "é obrigatório",
  "incumbe ao Poder Público", "a lei disporá" where it binds the legislator to act)
- `prohibition`: someone must not ("é vedado", "não poderá", "não será
  admitido")
- `permission`: someone may ("poderá", "é facultado", "pode")
- `power`: competence of an entity or organ: legislative (privativa,
  concorrente), administrative (comum), taxing, of a court (processar e julgar),
  of the Congress, of the President
- `organization`: how an organ or entity is composed or structured, who chooses
  its members, its seats, terms of office ("compõe-se de onze Ministros",
  "mandato de quatro anos"), the organs of a Power
- `procedure`: steps, forms, quorums, deadlines and rites: the legislative
  process, elections, budget procedure, payment of precatórios, impeachment
- `definition`: what a term means, what belongs to a class, requirements that
  define eligibility ("considera-se", "são brasileiros natos", "entende-se por",
  "são condições de elegibilidade")
- `principle`: a foundation, objective, principle or directive with no single
  bearer ("constituem objetivos fundamentais", "a ordem econômica ... observados
  os seguintes princípios", "a saúde é direito de todos e dever do Estado")
- `immunity`: an immunity, exemption or non-incidence (tax immunities of art.
  150, VI; parliamentary immunity; "não incidirá")
- `allocation`: where public money goes: revenue sharing ("pertencem aos
  Municípios"), earmarked minimum spending ("aplicará, anualmente, nunca menos
  de"), funds, limits on spending and debt
- `transitional`: a rule for a period of transition: a regime "até que" a law
  is made, a phase-in by year, an effective date, a rule of the ADCT or of an
  amendment's own article for a stated period (use another kind when the rule
  is permanent)
- `effect`: a legal consequence that follows by law (loss of a mandate, loss of
  nationality, suspension of political rights, "produzirá efeitos")
- `invalidity`: an act is null or without effect ("são nulos", "não produzirão
  efeito")
- `other`: preambles of lists, revoking or vigência clauses ("Esta Emenda
  Constitucional entra em vigor ...", "Revogam-se ..."), and anything that fits
  none of the above (say why in `what`)

A unit may state more than one rule. A caput that only introduces a list
("Compete privativamente à União legislar sobre:") gets `"rules": []` with a
`"note"` saying it is a lead-in and the incisos carry the rules, unless it
states a rule of its own. Never leave `note` empty when `rules` is empty.

### A fault

Flag a fault only when the words themselves show it, and say exactly why.
Most units have no fault. A false fault is worse than a missed one.

| kind | when |
|---|---|
| `contradiction` | two rules of the corpus that cannot both be followed in some case, with nothing deciding which wins (name the other unit in `other`) |
| `conflictingFigures` | two figures for the same thing that disagree (a number and its words, two percentages, ages, terms, dates or quorums for the same thing; shares that do not add up to their stated total) |
| `circular` | a definition that depends on itself |
| `conflictingDefinition` | one term defined two different ways where both apply, with no rule of priority |
| `vacuousCondition` | a condition or exception that can never be met, or a rule that can never apply |
| `gap` | a case the rule plainly means to cover that none of its branches reaches |
| `wrongReference` | a citation that exists but cannot be the provision meant (give the one meant in `other` if you can) |
| `wrongWord` / `missingWord` / `extraWord` / `punctuation` | a slip in wording or punctuation whose meaning is still clear |
| `staleName` | names an institution, office, currency, index or law that no longer exists under that name (only in a provision still operative) |
| `expired` | in the permanent text (`CF:` labels) only: a deadline or date already past, still worded as live |
| `other` | anything else, explained |

A fault's `quote` must be copied exactly from THIS unit's words (same rule as
a rule's quote). `other` lists the other units involved, as `{"art","path"}`
with qualified labels (may be `[]`). `why` is one or two sentences, in English
or Portuguese.

What is **not** a fault:

- A rule and its exception, or a general rule and a special one ("a pattern is
  not an error"): the narrower governs. Two figures for different things (the
  age to be a Senator and to be a Deputy) do not conflict.
- A transitional rule of the ADCT or of an amendment whose period has ended:
  such rules are spent by design. Do not flag them as `expired`.
- A provision you think is unconstitutional, or that a court has struck down:
  that is curated separately from official records. Do not flag policy.
- A citation whose target is revoked or missing: the program already finds
  those (the input shows them). Do flag one whose target is in force but is
  plainly the wrong provision.
- A spelling of the 1988 or pre-1990 orthography ("freqüência", "qüinqüênio").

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
