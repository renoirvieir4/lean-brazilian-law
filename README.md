# Brazilian law in Lean

[![Lean CI](https://github.com/renoirvieir4/lean-brazilian-law/actions/workflows/lean.yml/badge.svg?branch=main)](https://github.com/renoirvieir4/lean-brazilian-law/actions/workflows/lean.yml)

One Lean 4 package for the Brazilian Federal Constitution, Civil Code and criminal laws.
The [Constitution](constitution/) governs the [civil](civil/) and [criminal](criminal/) libraries.
All three use the same source tree, toolchain and build. [Joint checks](BrazilLaw/Joint.lean)
compare selected rules from either or both codes with the Constitution.

## Quick start

Install [elan](https://github.com/leanprover/elan) and Python 3.11 or later. From the repository root run

```sh
sh tools/check.sh
lake exe law constitution '{"vote":{"quorum":"amendment","members":81,"yes":48}}'
lake exe law civil '{"review":{"label":"1.790","path":""}}'
lake exe law criminal '{"balance":{"imposedDays":360,"servedDays":340}}'
```

Use `lake build` and `lake test` for the Lean build and sample suite.
The full check also serializes two memory-intensive proofs, runs all examples, lists proof axioms
and tests constitutional priority. It [exports the Lean data](tests/Correspondence.lean) and checks every
unit, rule annotation and catalog index against the agent's view. Use `import BrazilLaw` in Lean.
No Mathlib or remote law packages are required.

## Agent skill and legal documents

The [brazilian-law skill](skills/brazilian-law/SKILL.md) connects the source texts to Lean checks.
It supports legal research, adversarial review, arguments and Portuguese drafts of opinions, petitions,
defenses, contracts and notices. The command-line renderer writes a review memo. The agent uses the
[Portuguese drafting guide](skills/brazilian-law/references/drafting.md) to prepare the requested document.

To use it with [Codex](https://learn.chatgpt.com/docs/build-skills), run these commands from this checkout
if the user skill directory has no existing entry of that name. The link keeps the skill and law data together.

```sh
mkdir -p "$HOME/.agents/skills"
ln -s "$PWD/skills/brazilian-law" "$HOME/.agents/skills/brazilian-law"
```

Other agents can load `skills/brazilian-law/SKILL.md` directly. Set `BRAZILIAN_LAW_ROOT` to the absolute
path of a trusted checkout when copying the skill by itself. Keep actual client material outside the repository.

> $brazilian-law Revise a fundamentação da minuta. Verifique as fontes oficiais aplicáveis à data do fato,
> teste as premissas no Lean, apresente a objeção mais forte e redija uma versão revisada com as pendências em separado.

### Inspect the text and run a test

```sh
./law verify
./law search imoveis publicos --domain constitution
./law show 'CF:183#p3' CC:102 CP:27
./law show --article CC:1.240
./law catalog CC:102
./law samples criminal
./law run compare examples/compare.json
./law review examples/urban.json
./law draft examples/urban.json
```

All lookup commands through `show` work with Python alone. Model queries use the pinned Lean build.
The lookup checks source hashes and the parsed indexes. It distinguishes statutory text, annotations,
partial instruments, inactive units and findings. The reform bill in the civil research files is excluded.
For complete JSON schemas, statuses and exit codes, see the [execution guide](skills/brazilian-law/references/execution.md).

| Corpus | Instruments | Articles | Units | Executable catalog entries |
| --- | ---: | ---: | ---: | ---: |
| Constitution, ADCT and amendments | 150 | 1,040 | 4,705 | 1,207 |
| Civil Code | 1 | 2,092 | 3,866 | 1,407 |
| Criminal Code, special legislation and excerpts | 12 | 651 | 2,531 | 218 |
| Total | 163 | 3,783 | 11,102 | 2,832 |

The 10,785 reviewed rule annotations have broader scope than the catalog of duties, permissions and
prohibitions. Fourteen named case models cover selected questions. No count implies complete legal coverage.

### What a result means

In the [urban property example](examples/urban.json), the two prohibitions are compatible and
the hypothetical claim is blocked. In the [age example](examples/age.json), the preliminary case
check has a result while the deontic catalog has no applicable comparison. Try
`./law review examples/age.json` to see the open points. Both files are fictional.

Copy the JSON structure into a private file. For each issue supply the question, facts and evidence,
full quotations, applicability judgments, predicted results, argument, counterargument and request.
Use `./law review FILE` to inspect the evidence and results, then `./law draft FILE` to produce a Portuguese
working memo. Both commands return 2 with a report when issues remain open. Exit 0 means the local
checks found no listed discrepancy. Every result requires legal review. In particular, `as_of` records
the requested date and does not automatically select historical law.

## Scope

The shared [compatibility procedure](constitution/BrConst/Compatibility.lean) checks one actor, act,
time and context. You supply scope, evidence, triggers and exceptions. It considers the civil and
criminal rules together at the same level. A direct conflict with a resolved Constitution leaves
only constitutional forces controlling. A conflict within a level remains unresolved. Every one
of the 24 [cross-check findings](constitution/CROSSCHECK.md) prevents automatic compatibility.
Some findings record a reading and others a court decision. Check the primary authority and its scope.

A proof concerns the encoded model and supplied premises. The project cannot certify a document,
decide disputed facts, determine which rules apply, or establish that the stored texts are current.
Verify the applicable version, jurisdiction, special legislation, procedure and case law with a
qualified Brazilian lawyer before relying on a result.

See the [constitutional](constitution/CASES.md), [civil](civil/CASES.md) and
[criminal](criminal/CASES.md) query guides for exact inputs, limits and theorems.

## Provenance

The complete Git histories of the three original projects are preserved. Each is a snapshot of
the last individual revision used in this merge.

| Library | Original revision | Source and regeneration |
| --- | --- | --- |
| BrConst, BrReview, BrCross | [0a77922](https://github.com/renoirvieir4/lean-brazilian-federal-constitution/commit/0a779227815238e5d765220da2db6586542ef22b) | [Constitution](constitution/REPRODUCE.md) |
| BrLaw | [830a4b5](https://github.com/renoirvieir4/lean-brazilian-civil-code/commit/830a4b538a4e865d2237575b952d977adbcc246b) | [Civil Code](civil/REPRODUCE.md) |
| BrPenal | [7546837](https://github.com/renoirvieir4/lean-brazilian-criminal-code/commit/7546837ae4649382827c0ba71309836c53bdb0b1) | [Criminal laws](criminal/REPRODUCE.md) |

Run `sh constitution/tools/build-cross.sh` after regenerating the three libraries.
Inspect all differences, then refresh the parsed data manifest with
`sh tools/hash-agent-data.sh > tools/agent-data.sha256` when the changes are intentional.
Run `sh tools/check.sh` before committing. Code is
[MIT licensed](LICENSE). The original notices, source snapshots and review records remain in their
respective directories.
