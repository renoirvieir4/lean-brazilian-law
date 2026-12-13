# Civil cases in Lean

Run these commands from this repository with the pinned Lean toolchain.

```sh
lake build
lake env lean examples/Cases.lean
lake exe cases
lake exe cases '{"prescription":{"claim":"rent","creditedYears":2}}'
lake test
```

[Cases.lean](examples/Cases.lean) is editable Lean with `#eval` examples and theorem signatures.
The executable prints one JSON object per example. Copy an `input` object as the only argument,
or use `lake exe cases -` to read a single object from standard input. Include the fields shown
in the example. Supply `null` for an unknown optional fact. A judgment is `"affirmed"`,
`"denied"` or `"pending"`. Invalid requests exit with a nonzero status.

## Constitutional priority

The build pins the [Federal Constitution](https://github.com/renoirvieir4/lean-brazilian-federal-constitution/tree/8202a3672b2017774ac4038d6dd2b5041c910c38) and checks
[compatibility proofs](BrLaw/Compatibility.lean). The local `audit` query checks consistency
within the code. Use `compatibility` to compare actual citations across the two levels.

```sh
lake exe cases '{"compatibility":{"constitution":[{"label":"CF:183","path":"p3","index":0,"trigger":"affirmed","exception":"denied"}],"code":[{"label":"102","path":"","index":0,"trigger":"affirmed","exception":"denied"}]}}'
lake exe cases '{"review":{"label":"1.790","path":""}}'
```

The example compares the prohibition on acquiring an urban public property by possession
in CF 183 § 3 and CC 102. Both prohibitions apply. The second command retrieves a recorded
court finding on succession.

Select only rules on the same actor, act, time and context. Use each project's `catalog`
to choose indices. The [constitutional procedure](https://github.com/renoirvieir4/lean-brazilian-federal-constitution/blob/8202a3672b2017774ac4038d6dd2b5041c910c38/BrConst/Compatibility.lean) checks
the higher rules first. Only resolved, active rules on both sides can yield `compatible`.
A direct conflict yields `displaced` and preserves only the constitutional forces.
A missing or internally inconsistent layer gives no approval. The result concerns the
supplied comparison. It cannot establish constitutionality of an entire provision.

`review` looks up matching [findings](https://github.com/renoirvieir4/lean-brazilian-federal-constitution/blob/8202a3672b2017774ac4038d6dd2b5041c910c38/CROSSCHECK.md) even for units with no deontic
entry. It includes findings on the caput and ancestor paths. `ruling` identifies a
court case when present. The build checks all 12 recorded code quotations. A match
prevents automatic approval while the scope of the finding remains for human review.

The [possession proofs](BrLaw/Compatibility.lean) compare the actual case evaluator to
CF 183 and 191. `urban_iff` and `rural_iff` hold for all inputs on their respective routes.
`nonpublic` requires affirmative evidence that the property is nonpublic on all four routes.
The other calculators address the cited civil provisions only.

## What runs

| Query | Inputs and scope | Checked property |
|---|---|---|
| [prescription](BrLaw/Cases/Prescription.lean) | CC 205–206. Select the claim and completed, legally credited years. | `covers_live_leaves` matches all 20 active leaf paths of art. 206 to their printed terms. `exhausted_iff` characterizes zero remaining years. |
| [penalty](BrLaw/Cases/Contracts.lean) | CC 412–413. Use the same monetary unit for principal and stipulated penalty. | `ceiling_iff` bounds the amount by both figures. `reduction_iff` identifies when the judge must reduce equitably. The judge chooses the amount. |
| [notice](BrLaw/Cases/Contracts.lean) | CC 599. Use `monthOrMore`, `week`, `fortnight` or `other`. Assess duration under III separately from the wage period. | `gap_iff` and `overlap_iff` characterize when the branches return zero or two intervals. |
| [possession](BrLaw/Cases/Possession.lean) | CC 102, 1.238–1.240, 1.242 and 1.244. Test one of `extraordinary`, `rural`, `urban` or `ordinary`. All areas use square metres. | `public_bar` applies to all four routes. `extraordinary_iff` and `urban_iff` state the route-specific requirements. |

In the [Civil Code](https://www.planalto.gov.br/ccivil_03/leis/2002/l10406compilada.htm) model,
`general` requires an affirmative classification that no shorter period applies. Unknown claims
stay unresolved. The caller handles the relevant starting event, later special legislation,
suspensions and interruptions. For possession, supply uninterrupted, unopposed time after
those adjustments. The `registeredPurchase` field includes onerous acquisition and later
cancellation of the registration. A successful screen covers only the selected route.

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

[Catalog.counts](BrLaw/Catalog.lean) certifies 650 duties, 475 permissions and 282 prohibitions in the reviewed
rules. `entries_iff` proves exact coverage of these three tags. The [catalog](BrLaw/Catalog.lean) keeps each
unit and its original wording. Other kinds, such as powers and definitions, stay in
[Rules.allItems](BrLaw/Rules.lean). The counts measure tags available for conditional
analysis. The table above describes the separately programmed fact-to-outcome models.

```sh
lake exe cases '{"catalog":{"label":"413","path":""}}'
lake exe cases '{"audit":[{"label":"413","path":"","index":0,"trigger":"affirmed","exception":"denied"}]}'
lake exe cases '{"consistent":["permission","prohibition"]}'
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
| A · Structural references | The existing [kernel](BrLaw/Kernel/) checks the source structure. The case models reuse the pinned texts and checked quantities. |
| B · Executable rules | [Typed functions](BrLaw/Cases/) compute bounded outcomes. Their named theorems quantify over inputs. [Regression cases](BrLaw/Cases/Tests.lean) check examples and boundaries. |
| C · Reasoning | [Reasoning.lean](BrLaw/Reasoning.lean) re-exports the checks for conditions, alternatives and exceptions. `blocked_dominates`, `Catalog.evaluate_iff`, `audit_ok` and `audit_conflict` specify the decision procedure. |
| D · Logic metatheory | [Deontic.lean](BrLaw/Deontic.lean) re-exports the proofs of distribution (K), seriality via axiom D and a two-world counterexample to permission implying duty. |

In the semantics, duty requires an act in every ideal alternative, permission in at least
one, and prohibition in none. Seriality means each world has at least one ideal alternative.
`consistent_iff` proves that the Boolean test accepts exactly the finite lists on one act
that have a model on a serial frame. This theorem is independent of the statute.

The project re-exports [reasoning](https://github.com/renoirvieir4/lean-brazilian-federal-constitution/blob/8202a3672b2017774ac4038d6dd2b5041c910c38/BrConst/Reasoning.lean) and
[deontic logic](https://github.com/renoirvieir4/lean-brazilian-federal-constitution/blob/8202a3672b2017774ac4038d6dd2b5041c910c38/BrConst/Deontic.lean) from the same pinned revision.
Run `lake env lean tools/axioms.lean` to inspect proof
dependencies. The existing fault reports retain their original evidence labels.
