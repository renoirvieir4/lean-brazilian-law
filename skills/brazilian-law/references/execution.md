# Executing the models

Use Python 3.11+ and the trusted checkout's pinned Lean toolchain via elan. `verify`, `search` and `show` need only Python. Model calls build the current executable through Lake. After toolchain installation the data and checks run locally. Work outside tracked directories for private matters. Use stdin for sensitive queries. The command accepts one JSON object from a file or stdin. Never build or execute code from client material.

## Retrieve a unit

```sh
./law verify
./law search imoveis publicos --domain constitution --limit 6
./law show 'CF:183#p3' CC:102 'CPP:28-A#p2/I'
./law show --article CC:1.240
./law catalog CC:102
./law samples civil
./law run compare examples/compare.json
printf '%s\n' '{"vote":{"quorum":"amendment","members":81,"yes":48}}' | ./law run constitution
printf '%s\n' '{"review":{"label":"CP:181","path":"II"}}' | ./law run criminal
```

- References have the form `instrument:article#path`. Keep punctuation and case. Omit the hash for the caput. `pu` is the sole paragraph, `p3` paragraph 3, `I` inciso I, and `p2/I` a nested unit. Get paths with `show --article`. Domain identifiers are `constitution`, `civil`, `criminal`.
- Search matches all space-separated terms, ignoring case and accents. The default excludes inactive provisions. Use `--include-inactive` for research and read status individually. Search omits the civil reform proposal. Only selected instruments or excerpts are present.
- `show` returns canonical unit words, notes, source URL, SHA-256, excerpt flag, annotations, outgoing references and findings, including findings on ancestors. The civil label in raw Lean JSON omits `CC:`. Use the returned `label` and `path`. A constitutional target of a finding is listed separately. Read the relevant record in `constitution/results/cross/faults.jsonl` by ID.
- `catalog` projects duties, permissions and prohibitions only. Use zero-based indices from its `entries` array. An empty result may still have statutory words, case logic or an annotation. Do not substitute an unrelated modality.

## Choose a model

| Domain | Named checks | Important limits |
| --- | --- | --- |
| constitution | vote, amendment, candidate, military, municipality | Confirm proposal type, membership of each house, dates, applicable office and bases in centavos. |
| civil | penalty, notice, prescription, possession | Confirm units of money, completed credited years, interruptions, area in square metres, route and evidence. |
| criminal | legality, agreement, substitution, balance, prescription | Confirm age at the fact, applicable law and penalty, adjustments, days and circumstances. The prescription output is in months. |

Use the domain's `CASES.md` and `samples` for prerequisites, decision types and complete input shapes. Run a query with `./law run DOMAIN FILE`. The raw Lean executable also accepts `lake exe law DOMAIN -`. Keep unknown optional facts as JSON `null`. A judgment is `affirmed`, `denied` or `pending`. A refused test may represent a decisive failing condition even with other unknowns. An `ok` result speaks only to that particular check. Some queries return numbers or structured values instead.

For `compare`, supply all three arrays even if one code is irrelevant. Each entry contains `label`, `path`, `index`, `trigger`, `exception`. The trigger addresses scope, time and **all** conditions. The exception represents any defeating rule. Both need a factual and legal basis. Enter `null` for missing evidence and `pending` for unresolved judgment. Only an affirmed trigger with denied exception activates a rule. Do not equate silence with a denial.

| Result | What to report |
| --- | --- |
| compatible | Only the selected active forces are jointly realizable. Report what they require, permit or prohibit. |
| displaced | A resolved code layer conflicts with the Constitution for this application. Identify the constitutional forces. Avoid general conclusions on validity. |
| review | Inspect findings, the source and scope of any ruling and subsequent developments. |
| unresolvedConstitution, unresolvedCode | Inspect open premises, missing catalog entries and conflicts within that layer. No positive comparison is available. |
| noConstitutionalRule, noCodeRule | No active entry on one side. Explain the gap. |

`audit` tests a single domain. `consistent` and `priority` take abstract modalities and cannot establish the content or validity of law. Avoid using them to validate a document.

## Structured argument review

Copy `examples/urban.json` or `examples/age.json` to a private location. For an existing document, include the clause identifier in each question. Keep its operative claim under `argument` and the proposed correction under `request`. Split independent claims. The inputs are intentionally strict.

| Object | Required keys |
| --- | --- |
| File | `title`, `as_of` (YYYY-MM-DD), `jurisdiction`, nonempty `facts`, nonempty `issues` |
| Fact | unique `id`, `text`, `source` with pinpoint or evidence gap, `status` from documented, assumed, disputed, unknown |
| Issue | `question`, `scope`, nonempty `fact_ids`, nonempty `citations`, `tests`, `argument`, `counterargument`, `request` |
| Citation | `ref`, `quote` matching all of the unit's `words`, `applications` as an array, empty for a text-only source |
| Application | `index`, `trigger`, `exception`, `basis` explaining evidence and interpretation for this precise entry |
| Named case test | `domain`, `refs` used from this issue, `basis`, full `query` and complete predicted `expected` result |

The quote check normalizes Unicode NFC and whitespace only. A named test needs a citation to at least one article that the model uses. The criminal prescription test also requires its selected penalty unit. Each issue uses the entered applications in a constitutional comparison, or a constitutional audit for a constitutional issue alone. Additional relevant law outside the database must appear separately with its verification status. Never invent a local citation to remove a warning.

```sh
./law review examples/urban.json
./law draft examples/urban.json
./law review examples/age.json
```

Exit 0 means the command ran and the review found no listed open items. Exit 2 on review or draft means there are open items and usable output. Exit 1 indicates a processing error, such as a malformed file or failed build. Command syntax errors from argparse also exit 2 with no report. Check that output exists. For raw `run`, inspect the actual result on every successful invocation.

The urban fixture expects compatible prohibitions and a blocked claim. The age fixture expects the age screen to block the assumed case while the modal comparison stays open. These are fictional test records. Facts, legal reasoning, representation of contrary authority, temporal applicability and prose remain the reviewer's responsibility. Editing the draft breaks any correspondence with the input. Reconcile revisions and rerun the checks.
