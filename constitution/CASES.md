# Constitutional cases in Lean

Run these commands from the [project root](../README.md) with the pinned Lean toolchain.

```sh
lake build
lake env lean constitution/examples/Cases.lean
lake exe law constitution
lake exe law constitution '{"vote":{"quorum":"amendment","members":81,"yes":48}}'
lake test
```

[Cases.lean](examples/Cases.lean) is editable Lean with `#eval` examples and theorem signatures.
The executable prints one JSON object per example. Copy an `input` object as the only argument,
or use `lake exe law constitution -` to read a single object from standard input. Include the fields shown
in the example. Supply `null` for an unknown optional fact. A judgment is `"affirmed"`,
`"denied"` or `"pending"`. Invalid requests exit with a nonzero status.

## Constitutional priority

`BrConst` has no dependency on either code. Both code projects use the same [logic](BrConst/Deontic.lean)
and [priority rule](BrConst/Compatibility.lean). Try a hypothetical conflict on one act.

```sh
lake exe law constitution '{"priority":{"constitution":["prohibition"],"code":["permission"]}}'
```

The result is `displaced`. Only the constitutional prohibition controls. This example assumes
the forces are already active. The codes' `compatibility` queries evaluate actual citations,
conditions and exceptions and consult [recorded findings](BrReview/Data.lean). The caller must
identify the same actor, act, time and context. Modal consistency alone cannot settle interpretation.

| Status | Effect on this issue |
|---|---|
| `compatible` | Both layers are resolved, active and jointly realizable. No finding matches. |
| `displaced` | The resolved layers conflict. Only the constitutional forces control. |
| `review` | A recorded finding requires checking its scope, including any court ruling. |
| `unresolvedConstitution` or `unresolvedCode` | A layer is internally inconsistent or has an open premise. |
| `noConstitutionalRule` or `noCodeRule` | A layer has no active rule. There is no positive comparison. |

`compatible_iff`, `priority` and `conflict` prove these conditions for arbitrary decision lists.
[Guarantees.lean](BrConst/Guarantees.lean) specifies additional requirements for urban and rural
possession, criminal liability and ordinary prescription. The code projects prove the corresponding
properties during their own builds. The [combined audit](CROSSCHECK.md) checks citations against the
two code libraries in [this package](../lakefile.toml). Run `sh constitution/tools/build-cross.sh`
to regenerate it. The audit checks textual evidence and keeps the readings and holdings distinct.

## What runs

| Query | Inputs and scope | Checked property |
|---|---|---|
| [vote](BrConst/Cases/Legislation.lean) | CF 69, 60 § 2 and 86. Choose `complementary`, `amendment` or `accusation`. Supply total membership and votes in favor. | `passes_iff` relates the integer threshold to the verified fractions and excludes impossible tallies. `quorum_order` holds for every positive house size. |
| [amendment](BrConst/Cases/Legislation.lean) | CF 60. Supply a sponsor, two tallies per house and the relevant bars. | `vote_iff` and `screen_iff` specify the four votes and other conditions. `protected_matter_blocks` proves that a § 4 prohibition prevents success. |
| [candidate](BrConst/Cases/Elections.lean) | CF 12 § 3 I and 14 §§ 2–4 and 7. Use age on the applicable date. | `screen_iff` characterizes these conditions and `kinship_iff` captures the reelection exception. |
| [military](BrConst/Cases/Elections.lean) | CF 14 § 8, for an enlistable service member, using whole years. | `military_gap_iff` sends exactly ten years to review under the literal reading. |
| [municipality](BrConst/Cases/Municipality.lean) | CF 29 IV and 29-A. Supply population and two separate monetary bases in centavos. | `seats_read` and `rates_read` read all 30 outputs. `within_limit_iff` proves exact centavo rounding. `unresolved` preserves all three known boundary issues. |

The [Constitution](https://www.planalto.gov.br/ccivil_03/constituicao/constituicaocompilado.htm)
model counts only assemblies that endorsed by relative majority. A proposal's § 4 assessment
covers the tendency to abolish any protected matter. The screen stops before promulgation.
For candidates, handle nationality equivalences externally. Executive term limits,
resignation, the separate military rule and complementary legislation need their own analysis.

`priorBase` is the previous year's revenue base defined by art. 29-A. `chamberRevenue`
is the chamber's own revenue for payroll. The seat count is a maximum. Literal bracket
overlaps produce the matching paths and a gap requires review.

These are bounded readings of the repository's pinned text. The caller supplies evidence,
dates already reduced to the stated units, legal classifications and any required judgments.
Lean checks the cited words and proves consequences of the definitions. A result does not
establish the facts, choose between contested interpretations or resolve the entire case.

## Reading the result

| Result | Meaning |
|---|---|
| `ok` | A value, an active modality or a passed screen. A permission leaves the choice open. |
| `blocked` | A premise failed or an exception applied. The named rule gives no conclusion. |
| `missing` | A necessary fact or source is unavailable. |
| `review` | A judgment, choice of range or unresolved textual issue remains. |

For a conjunction, a known failure settles the answer even if another fact is missing.
For alternatives, one confirmed path suffices. Otherwise the first missing fact takes
priority over the first pending judgment. An undecided exception cannot silently disappear.

## Checking rules on one act

[Catalog.counts](BrConst/Catalog.lean) certifies 578 duties, 300 permissions and 329 prohibitions in the reviewed
rules. `entries_iff` proves exact coverage of these three tags. The [catalog](BrConst/Catalog.lean) keeps each
unit and its original wording. Other kinds, such as powers and definitions, stay in
[Rules.allItems](BrConst/Rules.lean). The counts measure tags available for conditional
analysis. The table above describes the separately programmed fact-to-outcome models.

```sh
lake exe law constitution '{"catalog":{"label":"CF:60","path":"p1"}}'
lake exe law constitution '{"audit":[{"label":"CF:60","path":"p1","index":0,"trigger":"affirmed","exception":"denied"}]}'
lake exe law constitution '{"consistent":["permission","prohibition"]}'
```

The first command lists the unit's entries. The second activates the first entry in that list.
Use zero-based indices. Group entries only when the same actor, act, time and context are at
issue. Set `trigger` to your assessment of scope and all conditions together, including any
alternatives. Set `exception` to whether a defeater applies. Use `null` for missing evidence and
`"pending"` for a judgment you have reserved. The tool never infers those assessments from prose.

An audit returns the individual decisions and their joint consistency. A known conflict
settles the result even with other rules pending. A positive answer requires all entries
to be resolved. `conflict_persists` proves that adding more decisions cannot erase
an existing conflict. If all are blocked, consistency holds vacuously. The third command tests
two hypothetical modalities directly and returns `false`.

## What Lean proves

The [Lean Law Map](https://lszoszk.github.io/lean-law-map/) supplies the route names.
This table describes the local code. The atlas maintains its own classifications.

| Route | Verification |
|---|---|
| A · Structural references | The existing [kernel](BrConst/Kernel/) checks the source structure. The case models reuse the pinned texts and checked quantities. |
| B · Executable rules | [Typed functions](BrConst/Cases/) compute bounded outcomes. Their named theorems quantify over inputs. [Regression cases](BrConst/Cases/Tests.lean) check examples and boundaries. |
| C · Reasoning | [Reasoning.lean](BrConst/Reasoning.lean) implements conditions, alternatives and exceptions. `blocked_dominates`, `Catalog.evaluate_iff`, `audit_ok` and `audit_conflict` specify the decision procedure. |
| D · Logic metatheory | [Deontic.lean](BrConst/Deontic.lean) proves distribution (K), characterizes seriality by axiom D and gives a two-world counterexample to permission implying duty. |

In the semantics, duty requires an act in every ideal alternative, permission in at least
one, and prohibition in none. Seriality means each world has at least one ideal alternative.
`consistent_iff` proves that the Boolean test accepts exactly the finite lists on one act
that have a model on a serial frame. This theorem is independent of the statute.

Run `lake build BrReview` followed by `lake env lean constitution/tools/axioms.lean` to inspect proof
dependencies. The existing fault reports retain their original evidence labels.
