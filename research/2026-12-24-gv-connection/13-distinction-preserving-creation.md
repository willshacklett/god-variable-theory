# GB-19: Does distinction-preserving creation constrain the first manifestation?

Local working note, 2026-12-24. Read-only toward GitHub. Nothing was written, pushed or opened on GitHub, and no repository was modified.

User request, verbatim:

> "Grok, adopt this explicitly stated GV postulate: creation preserves both distinct, equal-and-opposite intrinsic contributions of the unchanged source, rather than merely preserving their net zero balance. Neither contribution is depleted from the source.
>
> Determine what this stronger premise necessarily requires of the first manifestation. Formalize a distinction-preserving mapping and test whether it produces internal multiplicity, net balance, symmetry, a necessary interaction, or measurable physical properties. Try to falsify each proposed consequence with counterexamples.
>
> Do not assume physical electric charge, spatial separation, a metric, preferred direction, motion, or a transfer law. If two contributions must be present, distinguish them from two separate physical particles. Identify exactly what follows from the new postulate and what still needs an independent mechanism.
>
> No tuning. Make it earn its keep."

Sources read: /workspace/gv-polarity/REPORT.md (GB-18), /workspace/gv-archive-check/05-continuous-sustenance.md, /workspace/gv-source/REPORT.md.
Check script: checks.py, output checks.out. It enumerates abstract models of the first manifestation. It is not a simulation and contains no dynamics.

## 1. Verdict

**The new postulate earns one thing, and only under one reading: if "preserves" means the distinction is carried in the first manifestation, then the first manifestation is not distinction-free. It has at least two distinguishable aspects corresponding to the two source contributions. That is internal multiplicity of aspects of one state. It is not two particles, not two spatial parts, and not a measurable property.**

Everything else tested does not follow, under any reading:

- **Net balance of the manifestation: does not follow.** Distinct images need not carry opposite values, and the manifestation may carry further content. Injective models have nets 0, 1, 2, and undefined.
- **Symmetry: does not follow.** The postulate requires both contributions to be preserved. It does not require their images to be interchangeable. An injective model with one image marked is asymmetric.
- **Necessary interaction: does not follow.** Distinctness is non-identity. It is not an interaction, and no dynamics, coupling, or transfer is given.
- **Measurable physical properties: do not follow.** The contributions remain abstract. No observable, procedure, or scale is supplied.

**The reading matters, and the wording does not fix it.** If "preserved" may mean preserved in the unchanged source, the postulate adds nothing beyond GB-18, and an undifferentiated first manifestation is still allowed. If it may mean preserved somewhere in the history, the distinction may appear only after t = 0. The consequence above holds only if the preserved distinction is required to be in the first manifestation, at t = 0, and to be exhibited there rather than merely encoded.

**No derived physical consequence.** The one gain is structural: under the first-manifestation, distinction-exhibiting reading, the initial state has internal distinguishable content. It has no spatial, dynamical, or measurable content.

## 2. The postulate

Call it **DP**:

> Creation preserves both distinct, equal-and-opposite intrinsic contributions of the unchanged source, rather than merely preserving their net zero balance. Neither contribution is depleted from the source.

Background from GB-18, **P0**: the source contains +q and −q, q ≠ 0, (+q) + (−q) = 0, distinguishable, intrinsic, not spatial parts, not electric charges.

Adopted premises used:
- **A1.** The source is eternal and unchanged, loses no energy, and is not necessarily spatial.
- **A2.** Creation is a postulate. T = [0, ∞). The first moment is the unique least element t = 0.
- **A3.** The first manifestation, 1, is one complete initial state, not necessarily one spatial point.
- **A4.** Continuous sustenance: the manifestation depends on the source at every moment, including t = 0.
- **A5.** The connection is that dependence. It is not an internal relation inside the manifestation.

"Neither contribution is depleted" agrees with A1. It rules out reading preservation as transfer of a contribution out of the source. Whatever is preserved in the manifestation is not obtained by the source losing it. No transfer law is used.

## 3. Formalizing the distinction-preserving mapping

**Domain.** D = {+q, −q}, the two intrinsic contributions of the source, with +q ≠ −q.

**Codomain.** Not fixed by the wording. Candidates:
- C_src: the contributions as they remain in the source.
- C_0: the content of the first manifestation X(0), meaning whatever in X(0) can be distinguished. Elements of C_0 are called aspects here. An aspect is not assumed to be a part, a particle, or a location.
- C_hist: the content of the manifestation at any moment t ≥ 0.

A candidate map is f: D → C, with C one of the above.

**Three readings of "preserves both distinct contributions".**

- **R-image (image presence).** f(+q) and f(−q) both exist in C. This allows f(+q) = f(−q). Both contributions then have an image, but the distinction between them is not in the image. A constant map preserves presence and loses the distinction, so it can retain only what the two have in common, which is the kind of loss the phrase "rather than merely preserving their net zero balance" rejects.
- **R-injective (the distinction is kept).** f(+q) ≠ f(−q). The two contributions have distinct images in C. This is the reading that matches "both distinct" and the contrast with net balance. It is the distinction-preserving reading.
- **R-recoverable (both remain recoverable).** There is a decoding of C that returns both contributions and tells them apart. This can hold without two distinct images, if one item of C encodes the pair. It is weaker than injectivity about how many distinct aspects are exhibited, and it needs a decoder, which the postulate does not supply.

These differ. R-injective implies R-image. R-recoverable implies that C distinguishes the two contributions in some way, but not that it exhibits them as two aspects. R-image implies neither of the others. The strongest reading is not adopted silently. Results are stated per reading.

**Two location questions.**

- **Where.** In the source (C_src), in the first manifestation (C_0), or somewhere in the history (C_hist).
- **When, if in the history.** At t = 0, or only later.

If the codomain is C_src, the identity map is injective, both contributions remain recoverable, and neither is depleted. DP is then satisfied by the unchanged source alone, whatever X(0) is. That reading does not constrain the first manifestation and does not go beyond GB-18 plus the statement that the source keeps both contributions.

If the codomain is C_hist, a distinction absent at t = 0 and present later satisfies DP. The first manifestation is not constrained.

The user asks what DP requires of the first manifestation. That question has content only if DP is read as placing the preserved distinction in X(0). The wording "creation preserves" can be read that way, because creation is the event at the first moment, but it does not say so. The rest of the tests are run under that reading, and the other readings are reported as leaving the first manifestation unconstrained.

**Values versus correlates.** "Preserves the contributions" might mean X(0) carries +q and −q themselves, or only distinct correlates of them. The postulate does not say. Carrying the values is the stronger reading. It is not assumed.

## 4. Models used as counterexamples

Each model is a first manifestation. The source is (+q, −q), unchanged, with neither contribution depleted, in every model. Carriers are abstract aspects.

| Model | Content of X(0) |
|---|---|
| M0 | One undifferentiated aspect, no image of either contribution |
| M1 | One aspect carrying only + |
| M2 | One token that an external decoder could read as the pair, with no exhibited internal distinction |
| M3 | Both contributions mapped to the same plain aspect |
| M4 | Two distinct aspects, no polarity values |
| M5 | Two distinct aspects, + and − |
| M6 | Two distinct aspects, + and −, one of them marked |
| M7 | Two distinct aspects, + and −, plus a third aspect + |
| M8 | Two distinct aspects, both + |
| M9 | Undifferentiated at t = 0; the distinction appears only later |

checks.out records, for each model, image presence, injectivity, recoverability from X(0), recoverability using the source, number of carriers, net, and exchange symmetry.

## 5. Test: internal multiplicity

**Question.** Must the first manifestation contain more than one distinguishable item?

**Under the source-location reading: no.** M0 satisfies DP if preservation is satisfied by the source. M0 has no internal distinction.

**Under the somewhere-in-the-history reading: no, not at t = 0.** M9 has no distinction at t = 0.

**Under image presence in X(0): no.** M3 maps both contributions to one plain aspect. M2 maps both to one token. Neither exhibits two aspects.

**Under recoverability from X(0): not necessarily two exhibited aspects.** M2 is recoverable only if an external decoder is granted. Without a decoder, one token exhibits no distinction. Even with a decoder, M2 has one carrier. So recoverability does not force two exhibited aspects. It also does not, by itself, exhibit a distinction, unless the encoding is internal to the state.

**Under injectivity into the content of X(0): yes, at least two distinct aspects.** If f(+q) ≠ f(−q) and both images are aspects of X(0), then X(0) has at least two distinguishable aspects. M4, M5, M6, M7 and M8 all have this. M0, M1, M2, M3 and M9 do not, and they fail injectivity into X(0).

**What that multiplicity is.** Two distinct aspects of one complete initial state. A3 already says the first manifestation is one complete initial state. Two aspects of one state are not two states, not two spatial parts, and not two particles. Nothing in DP assigns the aspects locations, separability, or independent existence. A single state with two distinguishable attributes, such as a pair of labels carried by one state, meets the injective reading.

**Counterexample to "two particles".** M5, read as one state with two opposite aspects and no locations. It is injective. It is not two particles. DP supplies no criterion that would split the aspects into separate objects.

**Counterexample to "exactly two".** M7 is injective and has three aspects. Preserving both does not say "only these".

**Result.** Internal multiplicity of aspects follows only under the injective reading with codomain the content of X(0). It does not follow under the other readings. Even where it follows, it is multiplicity of aspects, not of particles or spatial parts.

## 6. Test: net balance

**Question.** Must the first manifestation have net polarity 0?

**Result: no.**

Injectivity requires distinct images. It does not assign those images the values +q and −q, and it does not define addition on the manifestation.

- **M4.** Two distinct aspects, no polarity values. The net is undefined. The distinction is preserved.
- **M8.** Two distinct aspects, both +. The net is 2, if the values are added. The images are distinct, so the distinction is preserved, but the images are not opposite.
- **M7.** Aspects +, − and +. The two images can be opposite, and the net is still 1, because of the third aspect.
- **M5.** Aspects + and −. The net is 0. This is allowed. It is not required, because M4, M7 and M8 are also injective.

Among injective models the nets are 0, 1, 2 and undefined (checks.out).

Net 0 would follow only if all of these were added: the images carry the source values themselves; the equal-and-opposite character is preserved along with distinctness; addition is defined on the manifestation; and the manifestation contains nothing else. None of these is stated by DP. "Equal-and-opposite" describes the source contributions. Preserving both contributions does not, by the wording, say that their opposition is reproduced as values in the manifestation.

Even if the two images were +q and −q and summed to 0, that would be an abstract balance of those two aspects. It would not be electric neutrality, and it would not be a measurement.

**Result.** Net balance is not derived.

## 7. Test: symmetry

**Question.** Must the first manifestation be symmetric under exchange of the two contributions?

**Result: no.**

The source pair can be described as symmetric under swapping +q and −q, if the signs are labels of equal status. DP says both contributions are preserved. That treats them alike in the requirement that neither is omitted. It does not say that their images are alike in every further respect, and it does not say that the map commutes with the swap.

- **M5** is exchange-symmetric: the two aspects are + and −, with no extra mark.
- **M4** is exchange-symmetric: two aspects with no values and no marks.
- **M6** is injective and not exchange-symmetric: one aspect carries an extra mark. The distinction is preserved. The two images are not interchangeable.
- **M8** is injective and not exchange-symmetric in the opposite-pair sense: both aspects are +.
- **M7** is injective and not exchange-symmetric: a third aspect is present.

So injective models include symmetric and asymmetric cases (checks.out). Symmetry is compatible with DP. It is not required by DP.

No spatial symmetry, mirror symmetry, or preferred direction is involved. None is assumed, and none follows.

## 8. Test: necessary interaction

**Question.** Must the two preserved contributions interact?

**Result: no.**

Distinctness means the images are not the same. Non-identity is not an interaction. Being opposites, if that relation were also preserved, is a comparison between them. A comparison is not a process, a coupling, or an exchange. DP states no dynamics, and motion and transfer laws are excluded.

**Counterexample.** M4: two distinct aspects with no relation between them other than being distinct. Nothing in the model is an interaction, and nothing in DP is violated.

**Counterexample.** M5: two opposite aspects of one state. They are co-present and opposite. Co-presence is not interaction. Opposition is not a force.

If both aspects depend on the source, that is the adopted dependence, twice. As in GB-17 and GB-18, a shared dependence is an indirect relationship and does not imply a direct interaction between the aspects.

**Result.** No interaction is derived. An interaction would need an independent mechanism.

## 9. Test: measurable physical properties

**Question.** Does any measurable physical property follow?

**Result: no.**

Missing, and not supplied by DP:
1. An identification of the abstract contributions with a physical quantity. They are not electric charges.
2. A carrier that is a physical observable rather than an abstract aspect.
3. A measurement procedure that distinguishes the two aspects.
4. A scale. q ≠ 0 gives no magnitude, and q is not an independently measured constant.
5. A prediction that could be held out and compared with ordinary physics.

Under the injective first-manifestation reading, the manifestation has two distinguishable aspects. A distinction of aspects is not yet a measurement. No number, unit, or observable is fixed.

## 10. Two contributions and two particles

Where DP forces two contributions to be present in the first manifestation, namely under injective preservation into X(0), what is forced is two distinguishable aspects of one initial state.

They are not two separate physical particles, for these reasons:
- A particle would be a separately existing object. DP says nothing about separate existence.
- A particle in the usual sense has a location or a worldline. Spatial separation is not assumed and is not derived.
- A3 says the first manifestation is one complete initial state. Two aspects can belong to that one state.
- M5 as one state with two aspects satisfies the injective reading without being two particles.

The count of aspects is also not fixed at two. M7 has three.

## 11. What follows necessarily, and what needs an independent mechanism

**Follows from DP, by reading:**

| Reading | What follows for the first manifestation |
|---|---|
| Preserved in the source | Nothing new. The source keeps both contributions, which "not depleted" and unchangedness already say. M0 remains allowed. |
| Preserved somewhere in the history | Nothing at t = 0. M9 remains allowed. |
| Image presence in X(0) | Each contribution has an image. The images may coincide (M2, M3). No multiplicity. |
| Recoverable from X(0) | X(0) determines both contributions, if a decoder is granted. Not necessarily two exhibited aspects (M2). |
| Injective into the content of X(0) | X(0) has at least two distinct aspects, images of the two contributions. |

**Follows under every reading:**
- The source still contains both contributions. Neither is depleted.
- The source is unchanged.
- There is no manifested state before t = 0, the beginning is unique, and the manifestation depends on the source at t = 0 and afterward.

**Does not follow under any reading:**
- Two particles, or two spatial parts.
- Net balance of the manifestation.
- Exchange symmetry of the manifestation.
- An interaction between the contributions or their images.
- Any measurable physical property.
- That the distinction, if present at t = 0, persists later. DP speaks of creation. Sustenance is dependence on the source, not preservation of internal distinctions.

**Needs an independent mechanism:**
- A statement of where the preserved distinction is located, if the first manifestation is to be constrained. Without "in the first manifestation", DP does not constrain X(0).
- A statement that the distinction is exhibited as distinct aspects, rather than encoded in one item.
- A statement that the images carry the source values and their opposition, if net balance is wanted, plus addition on the manifestation, plus a rule that nothing else is present.
- A statement that preservation respects the exchange of the two contributions, if symmetry is wanted.
- A relation of interaction, if interaction is wanted.
- An observable, a measurement procedure, and a scale, if anything measurable is wanted.
- A criterion that turns aspects into separate objects, if particles are wanted. That criterion is not supplied, and it should not be added merely to obtain particles.

## 12. Derived versus assumed

| Statement | Status |
|---|---|
| Source contains +q and −q, distinct, equal and opposite, sum 0 | Assumed (P0, carried into DP) |
| Creation preserves both distinct contributions, not merely net zero | Adopted for this test (DP) |
| Neither contribution is depleted from the source | Adopted (DP), consistent with A1 |
| The preserved distinction is in the first manifestation at t = 0 | Not fixed by the wording. Assumed only in the reading that constrains X(0) |
| Preservation means injectivity, rather than image presence or recoverability | Not fixed by the wording. The contrast with net balance favors keeping the distinction, but does not settle exhibited versus encoded |
| First manifestation has at least two distinct aspects | Follows only under injective preservation into X(0) |
| Those aspects are two particles | Not derived |
| Those aspects are spatially separated | Not derived, and not assumed |
| Manifestation has net polarity 0 | Not derived (M4, M7, M8) |
| Manifestation is exchange-symmetric | Not derived (M6, M7, M8) |
| The two aspects interact | Not derived (M4, M5) |
| Measurable physical property | Not derived |
| Distinction persists after t = 0 | Not derived |

## 13. Guardrails check

No tuning. No physical electric charge, spatial separation, metric, preferred direction, motion, or transfer law assumed. No assumption added to make a result appear. The strongest reading was not chosen silently; each reading is reported. Two contributions were not identified with two particles. No independently measured constant was used, and no prediction is claimed. Nothing written to any repository.