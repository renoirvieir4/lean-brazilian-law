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
and tests constitutional priority. Use `import BrazilLaw` in Lean. No Mathlib or remote law packages are required.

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

Run `sh constitution/tools/build-cross.sh` after regenerating the three libraries. Code is
[MIT licensed](LICENSE). The original notices, source snapshots and review records remain in their
respective directories.
