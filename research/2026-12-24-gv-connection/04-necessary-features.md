# GV: minimum features shared by every admissible source–manifestation relationship

Local working note, 2026-12-24. Nothing on GitHub was changed or written.
Script: `necessities_check.py`. Output: `check.out` (standard library only).
Builds on `/workspace/gv-formalize/FORMALIZATION.md`, `/workspace/gv-balance-test/REPORT.md`, `/workspace/gv-symmetric-change/REPORT.md`, `/workspace/gv-reciprocity/REPORT.md`, and Sandbox 01 (`/workspace/gv-source/toe-unzip/GV01-Reproduction/GV-Sandbox-01.html`).

## 1. Question

User, verbatim: "identify the minimum features shared by every admissible source–manifestation relationship, then separate those mathematical necessities from any actual observable predictions. For each claimed necessity, actively try to construct a counterexample. Don't add assumptions just to make a result appear."

Framing: "Given an eternal, unchanged source and a first manifestation, what necessary relationship between them gives rise to measurable physical properties? ... Maybe the better starting point is to determine what must be true once creation has happened."

Standing constraints: switch-on is a postulate (exactly one first moment; time not assumed discrete or continuous); the source is eternal and unchanged; the origin of creation stays open; no tuning; no new balance tests.

## 2. What "admissible" means here

The user has fixed only these:
- **A1.** There is a source. It is eternal and unchanged: it carries no moment index and its state does not vary.
- **A2 (SW).** A history has exactly one first moment b. Time may be continuous, discrete or dense. Checked: [0, ∞) grid, ℕ and ℚ≥0 each have exactly one least element, 0; a 3-cycle under a strict order has none (section 1 of `check.out`).
- **A3.** There is a first manifestation, present once creation has happened (at or from b).

Nothing the user has fixed says what kind of thing the relationship is, or which relationships are allowed. So **"admissible" is underdetermined.** I do not narrow it. I use the widest reading consistent with A1–A3:

> **Minimal admissibility.** A source–manifestation setup is admissible if it contains an eternal unchanged source and a first manifestation, and its history satisfies SW.

Under this reading the relationship may be dependence, a binary relation, a distinction-preserving or distinction-losing map, a reciprocity law, a shared constraint, or grounding, as in the earlier discussion. It may also be no link at all (see C1).

Two narrower readings are considered separately, and each is labelled as an added condition when used:
- **Linked reading.** Admissible relationships must include some nontrivial link between source and manifestation.
- **Source-priority reading.** The source is prior to the manifestation in dependence: the manifestation depends on the source, not the reverse.

Neither narrower reading is stated as a postulate in the user's messages. Sandbox 01 itself offers the connection rule as a setting ("Mutual dependence", "Connection is inherent to GV", "Invert the connection rule"), and its script reproduces mutual [(0,0),(1,1)], intrinsic [(1,1)], inverted [] (section 2 of output). So the material does not fix one rule either.

## 3. Models used as counterexamples

Each model below satisfies A1–A3. Where a model needs a justification for being admissible, it is given in section 4.

| Model | Description | Source–manifestation link? |
| --- | --- | --- |
| M0 | No link. Source unchanged; constant manifestation on [0, ∞). | no |
| M1 | One-way dependence: manifestation depends on source; source depends on nothing in the history. Constant. | yes |
| M2 | Mutual dependence, Sandbox 01's rule M = C. Constant. | yes |
| M2r | Reverse dependence: the manifestation is what the source's relation is grounded in. Constant. | yes |
| M3 | Manifestation is an aspect or mode of the source, not a separate entity. Constant. | yes |
| M4 | Many-to-one loss, the user's Case 2: A → (S, M), B → (S, M). Constant. | yes |
| M5 | Reciprocity law between two manifestations, k < 0; source not in the law. Separating. | no (links two manifestations) |
| M6 | Reciprocity law, k = 0, distinct and at rest. Stationary. | no (links two manifestations) |
| M7 | Directed link source → manifestation; manifestation changes along the history. | yes |
| M8 | Shared constraint through the source, x₁ + x₂ = C, fixed values. | yes |

The script records, for each model, whether it has each candidate feature: 1 = has it, 0 = lacks it, n = the feature does not apply (for example "potential bounded below" in a model with no potential). n counts as not having the feature, because a feature that does not apply is not shared. These codes are my classifications of the models, justified model by model in section 4. The script computes the intersections; it does not independently prove the classifications.

## 4. Candidates, counterexample attempts, outcomes

### C1. There is a nontrivial relation (link) between source and manifestation
- **Counterexample:** M0. An unchanged source and a constant first manifestation on a history with first moment 0. Nothing in A1–A3 relates them. M5 and M6 also qualify: the reciprocity law relates two manifestations and the source does not appear in it, as the reciprocity report noted.
- **Outcome:** not necessary under minimal admissibility.
- **What would exclude it:** the linked reading. That reading makes "there is a link" true by definition, so it is a stipulation, not a derived necessity. It is also close to the word "relationship" in the question, which is why it is tempting; but the question asks which features the relationship has, and does not say the link must be nontrivial.

### C2. The manifestation depends on the source
- **Counterexample under minimal admissibility:** M0 (no dependence either way), and M2r.
- **Counterexample under the linked reading:** M2r, reverse dependence. A link exists, but it runs from manifestation to source. Nothing in "eternal and unchanged" fixes the direction of dependence: a source can be unchanged while something depends on the manifestation, and dependence is not a process in time.
- **Outcome:** not necessary under minimal or linked admissibility.
- **What would exclude it:** the source-priority reading, or reading the word "manifestation" as "what the source manifests", which builds dependence into the term. The earlier formalization proposed recasting "before" as dependence (a proposal, not a user statement). If source-priority is adopted, dependence becomes necessary by stipulation. Among linked models excluding M2r, the intersection is {link, dep_M_on_S} (section 5b of output).
- **Circularity check:** source-priority is exactly the feature being tested, so using it to establish dependence would be circular unless it is adopted openly as a postulate.

### C3. The source does not depend on the manifestation
- **Counterexample:** M2, mutual dependence. Sandbox 01 lists "Mutual dependence" as a connection rule, with survivors M = C, so the user's own material treats mutual dependence as a candidate. M2r also fails C3.
- **Outcome:** not necessary. Mutual dependence is compatible with an unchanged source, because dependence need not involve change.

### C4. Source and manifestation are distinct
- **Counterexample:** M3. The first manifestation is an aspect or mode of the unchanged source. A1–A3 do not say the manifestation is a separate entity. The earlier point that "the source is never a moment" (Sandbox 01) separates the source from moments, not from the content manifested.
- **Outcome:** not necessary unless distinctness is stipulated.
- **What would exclude it:** defining manifestation as something other than the source. Not stated.

### C5. The relation is symmetric
- **Counterexamples:** M1 (one-way dependence), M4 (many-to-one map), M7 (directed link), M2r, M3.
- **Outcome:** not necessary. Directed relations are admissible.

### C6. The relation is reciprocal (equal-and-opposite)
- **Counterexamples:** same as C5, plus M8 (a shared constraint x₁ + x₂ = C is symmetric in the two manifestations but has no response or reaction).
- **Outcome:** not necessary. The reciprocity law was introduced by the user as "a proposed law, not a discovery", and it concerns two manifestations rather than source and manifestation.

### C7. A conserved quantity constrains the manifestation through the relation
- **Counterexamples:** M1, M2, M4, M7 and others contain no quantity at all, so conservation does not apply (coded n). Even where a conserved quantity exists (M5, M6, M8), earlier tests showed fixed values satisfy it, so it constrains without selecting.
- **Outcome:** not necessary.

### C8. The distinction between possible inputs is retained (recoverability)
- **Counterexample:** M4, the user's Case 2, A → (S, M) and B → (S, M). The earlier conclusion stands: eternity alone does not guarantee the source retains the distinction.
- **Outcome:** not necessary.

### C9. A dynamical law governs the relation
- **Counterexamples:** M1, M2, M3, M4, M8 are relations with no dynamics.
- **Outcome:** not necessary. GV does not currently specify a law.

### C10. The relation has a potential bounded below
- **Counterexamples:** models with no potential (M1–M4, M7, M8), and M5, where the reciprocity potential (k/2)d² with k < 0 falls to −1250 at d = 50.
- **Additional check:** V(d) = −d² + 0.1 d⁴ has V''(0) = −2 (repulsive near d = 0) but a global minimum of −2.5 at d = ±√5, so it is bounded below. Bounded below does not imply attraction, and k = 0 is bounded below.
- **Outcome:** not necessary, and the lower bound is not independently justified by GV.

### C11. The manifestation is unchanged across the history (static)
- This is listed only because the static case kept surviving earlier tests. It is not a necessity.
- **Counterexamples:** M5 and M7, in which the manifestation changes while the source stays unchanged and SW holds.
- **Outcome:** not necessary. The converse, "the manifestation changes", also fails, because the static models exist. Neither stasis nor change is shared.

### Summary table

| Candidate | Counterexample (minimal reading) | Counterexample among linked models | Necessary? |
| --- | --- | --- | --- |
| C1 nontrivial link | M0, M5, M6 | none (true by the linked reading) | Only by stipulation |
| C2 manifestation depends on source | M0, M2r, M5, M6 | M2r | Only if source-priority or the meaning of "manifestation" is assumed |
| C3 source independent of manifestation | M2, M2r | M2, M2r | No |
| C4 distinct | M3 | M3 | No, unless stipulated |
| C5 symmetric | M1, M2r, M3, M4, M7 | same | No |
| C6 reciprocal | M1, M2r, M3, M4, M7, M8 | same | No |
| C7 conserved quantity constrains | M1–M4, M7 (not applicable) | same | No |
| C8 distinction retained | M4 | M4 | No |
| C9 dynamical law | M1–M4, M7, M8 | same | No |
| C10 potential bounded below | M5, and models without a potential | same | No |
| C11 manifestation static | M5, M7 | M7 | No |

Intersections computed by the script:
- All minimally admissible models: **none**.
- Linked models: **{link}**, which holds by the restriction.
- Linked models excluding reverse dependence M2r: **{link, dep_M_on_S}**, both of which are the restrictions themselves.

## 5. Surviving necessities

**Under minimal admissibility, the shared minimum of relational features is empty.** No candidate relational feature is shared by every admissible setup, because each has a counterexample that satisfies A1–A3.

What is shared is only what was fixed:
- **S-a.** The source is eternal and unchanged (A1).
- **S-b.** The history has exactly one first moment (A2).
- **S-c.** A first manifestation is present (A3).

These are properties of the source and of the history, not features of a relationship between them. They are shared because they define admissibility, so they are stipulations, not discoveries.

**Conditional necessities** (true only under an added reading):
- Under the linked reading: there is a link. Stipulated by that reading.
- Under the linked reading plus source-priority: the manifestation depends on the source. Stipulated by source-priority.

So the minimum is weak in a precise sense. It is either empty of relational content, or it consists of whatever content is put into the definition of admissibility.

## 6. Mathematical necessities versus observable predictions

A necessity counts as an observable prediction only if it fixes a measurable quantity or pattern that differs from what ordinary models allow.

- **S-a, unchanged source.** Not observable as stated. No map from the source to a measurement is given.
- **S-b, unique first moment.** A past boundary is also part of standard Big Bang cosmology. It fixes no number, sign, scale or pattern that differs from ordinary models. This matches the earlier formalization's finding.
- **S-c, first manifestation present.** Says existence, not a measurable value.
- **Conditional link or dependence.** Structural. Even if adopted, neither fixes a quantity, rate, sign or pattern.

**No observable prediction follows.** I have not invented one. A prediction would need at least: a specified relationship (which is not fixed), a law for it (not specified), and a map from that structure to one observable with an ordinary baseline (not specified).

## 7. Emptiness and circularity risks

- **Emptiness.** Under minimal admissibility, "every admissible relationship" ranges over setups with and without links, with dependence in either direction or none, with distinct or non-distinct relata. Almost nothing relational is shared, and the computed intersection is empty. This is a real result about the current definition, not a failure of the search.
- **Circularity.** Narrowing admissibility to linked relationships makes "there is a link" necessary by definition. Adding source-priority makes dependence necessary by definition. Either move produces a necessity, but the necessity is the added condition restated.
- **Language.** "Manifestation" can be read as "what the source manifests". Under that reading C2 holds by meaning. That is a definitional choice, and it should be stated as one if adopted.
- **Classification judgement.** The feature codes in section 3 are my readings of each model. A different reading of one model could change one cell, but each "not necessary" outcome rests on an explicit counterexample described in section 4, not on the table alone.

## 8. Verdict

Using only what the user has fixed, "admissible source–manifestation relationship" is underdetermined. Under the widest reading consistent with an eternal unchanged source, a first manifestation and the switch-on postulate, **no relational feature is shared by every admissible relationship.** Each candidate (link, dependence of manifestation on source, independence of source, distinctness, symmetry, reciprocity, conservation, retention of distinctions, dynamical law, bounded potential) has a counterexample.

The only shared items are the stipulated ones: unchanged eternal source, unique first moment, first manifestation present. A nontrivial link, or dependence of the manifestation on the source, becomes necessary only if admissibility is narrowed by a linked or source-priority condition, and that would be a stipulation.

**No observable prediction follows.**

## 9. Limitations

- The result is relative to what the user has fixed. If the user adopts a definition of the relationship, for example source-priority, the conditional necessities in section 5 apply, and new candidates could then be tested against that definition.
- The models are schematic structures chosen to test each candidate. They are not proposed GV physics.
- The check covers the candidate features listed, drawn from the earlier discussion. Other features were not enumerated.
- Numerical parts (SW checks, potentials, reciprocity solutions) illustrate analytic facts.
- The origin of creation and of any initial distinction stays open, as decided.
- Nothing on GitHub was read other than local copies, and nothing was modified.