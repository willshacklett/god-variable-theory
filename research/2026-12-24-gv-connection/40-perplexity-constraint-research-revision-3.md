# GV Constraint Research: Candidate Maps and Their Fate

**Research report — Revision 3 (quantifiers exact, conformal-flatness correction, operational candidate)**

Date: 24 December 2026
Supersedes: Revision 2. This revision makes the observer quantifiers exact, corrects the Weyl candidate via conformal flatness of FLRW, adds the structural obstruction for all curvature-based pairs, and identifies a genuinely observer-independent pair with an operational test.
Status: explicit maps worked to verdicts. No tuning, no fitted constants, no invented predictions, no repository changes. No claim of observational consistency or falsification is made from regions within our universe; verdicts rest on whole spacetimes and on which spacetimes are physical.

---

## 1. Corrections in this revision

**Correction A — quantifiers made exact.** Revision 2 wrote "for every observer both Weyl parts are nonzero" without distinguishing the possible quantifier orders. Three inequivalent conditions result, with different empirical fates. They are stated and separated in Section 2, and the one matching Case B is identified, including whether it requires a foliation.

**Correction B — conformal flatness kills the Weyl candidate.** FLRW spacetime is conformally flat with vanishing Weyl tensor, and so is Minkowski. Revision 2 treated "spacetime with radiation" as an admitted example and claimed consistency with observation. That is wrong: expansion alone gives conformal flatness and vanishing Weyl, so FLRW is excluded, not admitted. The admitted/excluded examples are reassessed, no consistency is claimed from regions, and the structural consequence for the whole curvature class is drawn (Sections 3–4).

Preserved from earlier revisions, with reasons that survive: Lorentzian self-duality vacuity (A1), Euclidean self-duality forbidding instantons (A2), closed-string vacuity (B), brane/antibrane wrong dependence (C), the generic existence of almost-product structures, and the narrowed scope of the duality obstruction. These are restated concisely in Section 5.

---

## 2. Exact quantifiers: three inequivalent conditions

Throughout, \(E_{ab}(u),H_{ab}(u)\) are the electric and magnetic Weyl parts for a timelike unit observer \(u\), and "nonzero" means not identically zero as a tensor.

- **(i) Pointwise-universal.** At every point and for every observer there, both parts are nonzero:
\[ \forall p\ \forall u\ \text{at}\ p:\quad E_{ab}(u)(p)\neq0\ \text{and}\ H_{ab}(u)(p)\neq0. \]
- **(ii) Field-existential.** For every globally defined timelike unit field \(u\), each part is nonzero somewhere:
\[ \forall u\ \exists p:\ E_{ab}(u)(p)\neq0,\qquad \text{and}\qquad \forall u\ \exists q:\ H_{ab}(u)(q)\neq0. \]
- **(iii) Slice-support.** At every manifested moment (time slice), both parts have global support on that slice — i.e. neither part vanishes identically on the slice. This presupposes a foliation into moments; without one it is undefined.

### 2.1 They are inequivalent

(i) implies (ii): if both parts are nonzero at every point for every observer, then for any field \(u\) each part is nonzero everywhere, hence somewhere. The converse fails. Take a spacetime with a static region and a radiative region. For the static observer field \(u_s\), \(H(u_s)=0\) in the static region but nonzero in the radiative region, so \(H(u_s)\) is nonzero somewhere; \(E\) likewise. So (ii) holds. But (i) fails: in the static region there is a point where the static observer sees \(H=0\). So (ii) does not imply (i).

(iii) is independent of both and requires extra structure. A spacetime can satisfy (ii) yet fail (iii): if one moment is an exactly conformally flat slice, both parts vanish identically on that slice, so (iii) fails there, while each field can still see a nonzero part on other slices, so (ii) holds. Conversely (iii) can hold slice by slice without (i), since (i) is a pointwise condition on all observers. So all three are distinct, and (iii) additionally requires a foliation that (i) and (ii) do not.

### 2.2 Which matches Case B, and the foliation question

Case B says neither contribution is absent at any manifested moment. The phrase "at any manifested moment" is temporal. Read literally, it quantifies over moments, i.e. over the leaves of a foliation, which makes it closest to (iii) and requires an independent definition of "manifested moment" — a foliation, or at least a global time function. A global time function exists in globally hyperbolic spacetimes, which are the physically predictive ones, but not in all spacetimes, and even when it exists it is not unique. If instead "manifested moment" is read as "point of manifestation," the condition is (i). So Case B is not by itself precise between (i) and (iii); resolving it requires deciding whether "moment" means a spacetime point or a time slice. The time-slice reading, which is the natural reading of "moment," needs a foliation as added structure.

This matters methodologically and is stated for that reason. But it does not rescue the Weyl candidate, because all three readings fail on the same spacetimes, as Section 3 shows.

---

## 3. Consequence for the Weyl candidate: conformal flatness defeats it under every reading

FLRW spacetimes are conformally flat with vanishing Weyl tensor, for all values of spatial curvature: "the Weyl-tensor is necessarily zero" ([FLRW cosmologies](https://heiup.uni-heidelberg.de/catalog/view/1056/1814/101482)); "For any conformally flat metric, the Weyl tensor vanishes identically: \(C_{\mu\nu\rho\sigma}[g_{\mathrm{FLRW}}]=0\)" ([Weyl-invariant gravity](https://arxiv.org/pdf/2609.28542v1)). Minkowski spacetime has vanishing Weyl trivially.

If \(C_{abcd}=0\) identically, then for every observer \(E_{ab}=0\) and \(H_{ab}=0\) identically. So:

- (i) fails at every point, since both parts are zero, not nonzero.
- (ii) fails, since for every field the parts are zero everywhere, hence not nonzero somewhere.
- (iii) fails on every slice, since both parts vanish identically on every slice.

So the Weyl co-presence condition excludes FLRW and Minkowski under all three readings simultaneously. The quantifier distinction of Section 2, essential in general, does not change this: conformal flatness is a stronger fact than any quantifier choice. This is exactly the point that a Weyl-based description cannot capture such backgrounds: "Its Weyl tensor vanishes identically... A map based solely on Weyl curvature therefore cannot describe such cosmological backgrounds" ([gauge theory correspondence for flat FLRW](https://arxiv.org/html/2612.24162v1)).

### 3.1 Reassessing the admitted and excluded examples

Revision 2's admitted example was "a spacetime with gravitational radiation," and it claimed consistency with observation. Both are corrected.

- **Excluded:** FLRW (standard cosmology background, Weyl \(\equiv0\)), Minkowski (flat spacetime, Weyl \(\equiv0\)), and Schwarzschild (Weyl nonzero but purely electric — an observer with \(H=0\) exists, so it fails "neither purely electric"). These are foundational spacetimes, and their exclusion is not a mild landscape restriction.
- **Admitted:** a spacetime that is neither conformally flat nor purely electric nor purely magnetic — schematically, a generic rotating or radiative spacetime with both Weyl parts genuinely present for all observers. An explicit clean member is not easy to certify without computation, and I will not assert one without checking; the point that matters is the excluded set, not the admitted set.

Expansion does not help the condition; it actively defeats it. An expanding homogeneous, isotropic universe is conformally flat, so its Weyl tensor vanishes, so the condition fails for it. My earlier suggestion that expansion or radiation supports consistency was wrong: expansion gives conformal flatness and vanishing Weyl.

### 3.2 No consistency or falsification claim from regions

I make no claim that the condition is "consistent with observation" on the grounds that our universe has Weyl-nonzero regions, and no claim that it is "falsified" on the grounds that some region is purely electric. Both would be reasoning from regions within our universe, which is disallowed and, as Revision 2's retracted argument showed, unsound. What is defensible and is claimed: the condition excludes flat spacetime (Minkowski) and standard cosmology (FLRW) as spacetimes, and flat spacetime is manifestly physical — it is the vacuum, and every spacetime is locally approximately flat. A universal admissibility condition that excludes flat spacetime cannot be correct, because flat spacetime is admissible. So the Weyl co-presence condition fails as a universal condition, on the ground that it excludes a manifestly physical spacetime, not on any regional argument.

---

## 4. The structural obstruction for all curvature-based pairs

The failure is not special to the electric/magnetic split. It is a property of curvature. Any quantity built from the Riemann or Weyl tensor vanishes on flat spacetime, because flat spacetime has zero curvature. So any co-presence condition requiring a curvature quantity to be nonzero excludes flat spacetime, and flat spacetime is manifestly admissible (it is the vacuum, and it is the local limit of every spacetime). Therefore:

**Obstruction.** No admissibility condition of the form "a curvature quantity is nonzero" can be a correct universal admissibility condition. It either excludes flat spacetime, which is physical, or — if it is conditioned to hold only when curvature is nonzero — it constrains only already-curved spacetimes and says nothing about flat ones, becoming a conditional restriction whose physical motivation and observable content must be supplied separately.

This closes the entire curvature class, of which the Weyl electric/magnetic pair was the leading member, for a reason independent of observer choice and quantifier order. It is the sharpest general result in the report: the natural gravitational "opposite pair" route dies not from a technicality but because gravity's curvature vanishes in the simplest physical spacetime.

---

## 5. Preserved results

Concise restatement of what survives, with the reason each survives.

**A1 — Yang–Mills self-dual/anti-self-dual, Lorentzian: vacuous.** The Hodge star on two-forms has \(\star^2=-1\), so with \(F^\pm=P_\pm F\), a real \(F\) gives \(F^-=\overline{F^+}\), hence \(F^+=0\iff F^-=0\iff F=0\); co-presence is equivalent to \(F\neq0\) and adds nothing ([Hodge star](https://en.wikipedia.org/wiki/Hodge_star_operator); [self-dual variables](https://iopscience.iop.org/article/10.1088/1361-6382/ad2cec); [self-duality and signature](https://arxiv.org/html/2604.20772)). Unaffected by the conformal-flatness correction, which concerns gravity, not the gauge field. Valid.

**A2 — Yang–Mills self-dual/anti-self-dual, Euclidean: forbids instantons, heavy cost, unresolved.** Euclidean \(\star^2=+1\) gives real independent eigenparts ([Fermionic instantons](https://arxiv.org/pdf/1604.05400v2)), so co-presence forbids all (anti)self-dual configurations, the instantons ([Yang–Mills equations](https://en.wikipedia.org/wiki/Yang%E2%80%93Mills_equations)), which realize the axial anomaly and are tied to the \(\eta'\) mass ([axial anomaly and \(\eta'\)](https://arxiv.org/html/2105.00923v2); [prodigal Goldstone boson](https://arxiv.org/html/hep-ph/9507343)). Observer-free and unaffected by conformal flatness; a heavy, unresolved cost and Euclidean-limited. Valid.

**B — closed string, worldsheet parity: vacuous; the real constraint is level matching,** established string theory, not derived from GV. Valid.

**C — brane/antibrane: wrong dependence,** since the pair annihilates by tachyon condensation rather than sustaining itself; rejected under criteria 1 and 10. Valid.

**Almost-product structures are generic, not restrictive.** Every time-orientable Lorentzian manifold admits \(P(v)=v+2g(u,v)u\) with \(P^2=\mathrm{Id}\), \(P\neq\pm\mathrm{Id}\), as shown in Revision 2; the structure exists generically and non-canonically, so it fails on non-canonicity and vacuity, not on over-restriction ([almost product structures](https://arxiv.org/pdf/0707.3360v1); [complementary distributions](https://arxiv.org/pdf/dg-ga/9612009)). Valid.

**Duality obstruction is narrowed, not universal.** The no-go is a theorem only for the conjugate case (A1); the independent case is a diagnostic, and global or relational pairs escape it. Valid, with the scope as stated.

---

## 6. A genuinely observer-independent pair with an operational test

The obstruction of Section 4 rules out curvature. It does not rule out pairs that are nonzero on flat spacetime. The user asked to identify a genuinely observer-independent mathematical pair with an operational test. Two candidates are considered; the first fails the obstruction, the second survives.

### 6.1 The observer-independent curvature invariants fail

The genuinely observer-independent avatars of the Weyl parts are the Weyl scalars, \(I_1=C_{abcd}C^{abcd}\) and the parity-odd \(I_2=C_{abcd}\,{}^*C^{abcd}\), which are Lorentz scalars (no observer needed) and operationally measurable through tidal and geodesic-deviation effects. They are exactly observer-independent and operational. But they vanish iff the Weyl tensor vanishes, so they vanish on FLRW and Minkowski and are subject to the obstruction of Section 4. Being observer-independent and operational does not save them; they die on flat spacetime for the same reason the tensor does. So the observer-independent reformulation of the Weyl idea fails.

### 6.2 The topological Poincaré-dual pair survives

Consider a closed oriented manifold \(M\) and the pair of cohomology groups \(H^k(M)\) and \(H^{n-k}(M)\), related by the nondegenerate Poincaré pairing. This pair has the properties the geometric candidates lacked.

- **Observer-independent.** It is a topological, diffeomorphism-invariant object; no observer or frame enters.
- **Nonzero on flat spacetime.** A flat three-torus \(T^3\) has \(b_1=3\neq0\), so the condition can be satisfied on a spacetime with identically vanishing curvature. Topology is independent of curvature, so the obstruction of Section 4 does not apply. This is the decisive advantage over every curvature candidate.
- **Mutual existential dependence.** The Poincaré pairing is nondegenerate and requires the volume form and orientation; \(H^k\) and \(H^{n-k}\) are each determined through the other via the pairing. This is a genuine mathematical realization of mutual dependence, not an artifact.
- **Continuous preservation.** Homology is a topological invariant, preserved under continuous deformation. So "continuous preservation of distinct contributions" is realized: the classes persist under continuous evolution, changing only under topology change. This matches GV's continuous-preservation premise structurally.
- **Nonvacuous.** The condition \(b_k\neq0\) excludes manifolds with vanishing \(b_k\) in the chosen degree, such as spheres. So it excludes real configurations.

By Poincaré duality \(b_k=b_{n-k}\), the two dual classes are nonzero together and vanish together, so co-presence "both dual contributions present" is \(b_k\neq0\). This is a single condition on one Betti number rather than two independent ones, which is a faithfulness limitation discussed below.

### 6.3 The operational test

Cosmic topology is a real observational program, and it tests exactly this. If the spatial universe has nontrivial topology on a scale not much larger than the observable universe, it imprints matched circles in the cosmic microwave background — pairs of circles along which the same last-scattering points are seen in different directions — and topology-induced correlations in the CMB and in the three-dimensional matter distribution, and this is searched for observationally ([Cosmic topology Va](https://arxiv.org/html/2608.25033v1), which describes searches for matching pairs of circles in the sky; [Planck 2013 XXVI](https://sci.esa.int/web/planck/-/56610-planck-2013-results-xxvi)). So a condition on the Betti numbers of space has a genuine operational test: detect or exclude nontrivial spatial topology.

The current status is testable and undecided, which is more than any earlier candidate achieved. Searches have found no statistically significant matched circles, implying the shortest closed geodesic through our position exceeds about \(98.5\%\) of the last-scattering-surface diameter ([Cosmic topology Va](https://arxiv.org/html/2608.25033v1)), and Planck reports no detection of compact topology below the diameter of the last scattering surface ([Planck 2013 XXVI](https://sci.esa.int/web/planck/-/56610-planck-2013-results-xxvi)). But current constraints exclude only some topologies, so much remains unconstrained ([cosmic topology constraints](https://arxiv.org/html/2606.24886)), and nontrivial topology above the probed scale is not excluded. So the condition \(b_k\neq0\) is neither confirmed nor refuted: it is an open, operationally addressable empirical question.

### 6.4 Why this is still not a GV bridge

Three failures, stated honestly.

- **No derivation.** Nothing in the GV premises selects the Poincaré-dual cohomology pair, or fixes the degree \(k\). The map from \(\{+q,-q\}\) to \((H^k,H^{n-k})\) is unmotivated; it is a posit, not a consequence. This fails requirement 4.1 and 4.3 of the specification.
- **Weak faithfulness to "opposite."** Poincaré dual classes are dual, not opposite in the \(\pm\) sense that GV's \(\{+q,-q\}\) suggests. The pairing captures mutual dependence and co-presence, but the "opposite" character is strained. And because \(b_k=b_{n-k}\), the two contributions are locked rather than independent, so the pair realizes co-presence but not the distinctness of two independently-variable contributions. GV asks for both distinct and mutually dependent contributions; the topological pair delivers dependence at the cost of distinctness.
- **Unfixed prediction.** The condition \(b_k\neq0\) needs a specific \(k\) to be a definite prediction, and GV does not supply one. Different \(k\) give different, inequivalent empirical claims.

So the Poincaré-dual pair is the best genuinely observer-independent pair with an operational test that this research finds: it survives the observer obstruction, the flat-spacetime obstruction, and the duality obstruction, is nonvacuous, and has a live operational test. But it is a free-standing hypothesis about cosmic topology, not a bridge from GV, because GV neither selects it nor fixes its degree. It is a template with an operational test, which is a real step forward, but it is not yet GV physics.

### 6.5 Verdict

This is the answer to the request to identify a genuinely observer-independent pair with an operational test: the Poincaré-dual cohomology pair, tested by cosmic topology. It is genuinely observer-independent, genuinely operational, and genuinely nonvacuous, and it escapes every obstruction that killed the geometric candidates. Its failure is not observability but derivation and faithfulness: it cannot be derived from GV and its "opposite" character is weak. So it establishes that a viable observer-independent operational pair exists in principle, while showing that connecting such a pair to GV remains unsolved.

---

## 7. Baseline comparison (updated)

Against general relativity with the Standard Model:

- A1 (Lorentzian self-duality): vacuous; no content.
- A2 (Euclidean instantons): forbids the BPS sector; heavy unresolved cost; Euclidean-limited.
- Weyl electric/magnetic (all readings): excludes flat spacetime and FLRW, which are manifestly physical; fails as a universal condition, on the ground that it excludes flat spacetime, not on a regional argument.
- B (worldsheet parity): restates level matching or is vacuous.
- C (brane/antibrane): fails the dependence premise.
- Almost-product: generic and non-canonical; vacuous as a condition; no observable.
- Poincaré-dual cohomology: consistent with the baseline only in the sense that it is an open empirical question about cosmic topology; it neither matches the baseline with a bounded deviation nor contradicts it; it is a free-standing posit with a live test.

No candidate matches the baseline and predicts a bounded, testable deviation traceable to GV. The topological pair is the only candidate with a live operational test, and it is not derived from GV.

---

## 8. What the mathematics supports (updated)

- **Vacuous, by theorem:** A1 Lorentzian self-duality. A negative result.
- **Heavy unresolved cost:** A2 Euclidean instantons.
- **Refuted as a universal condition (on physical grounds, not regional):** the Weyl electric/magnetic co-presence condition, in every quantifier reading, because it excludes flat spacetime and FLRW, which are physical.
- **Structurally obstructed:** the entire curvature class, since curvature vanishes on flat spacetime (Section 4).
- **Live operational test, but not GV-derived:** the Poincaré-dual cohomology condition, tested by cosmic topology; currently undecided.

No candidate yields a positive, bounded, falsifiable prediction derivable from GV. The one live operational test belongs to a hypothesis not derived from GV. Nothing is fabricated to fill the gap.

---

## 9. The precise remaining gap (updated)

The corrections sharpen the gap further. The curvature route is now closed by a structural obstruction (curvature vanishes on flat spacetime), which is stronger and cleaner than the earlier vacuity and observer objections. The only surviving observer-independent, operational structure is topological, and it fails on derivation and faithfulness, not on observability.

The gap in its sharpest form: GV needs an observer-independent, globally well-defined pair that is nonzero on flat spacetime (else it fails the obstruction), nonvacuous, faithful to both the distinctness and the mutual dependence of the two contributions, with a sharp operational consequence, and derived from the GV premises. The topological pair meets all of these except the last — derivation — and it strains distinctness because Poincaré duality locks the two contributions. So the entire remaining distance is the derivation from GV, together with a faithful realization of distinctness alongside dependence. Those are where any next attempt must aim.

---

## 10. Bottom line

The quantifiers are now exact and shown inequivalent: pointwise-universal (i), field-existential (ii), and slice-support (iii), with (iii) the closest to Case B and requiring a foliation or global time function as added structure. But the Weyl candidate fails all three at once, because FLRW and Minkowski have vanishing Weyl curvature, so the condition excludes flat spacetime and standard cosmology; expansion gives conformal flatness and therefore counts against the condition, not for it. This is not a regional argument: it rests on flat spacetime being manifestly physical, and it generalizes to a structural obstruction on the entire curvature class. The genuinely observer-independent pair with an operational test is the topological Poincaré-dual cohomology pair, tested by cosmic topology: it is observer-independent, nonzero on flat spacetime, nonvacuous, and operationally live, but it is not derivable from GV and its "opposite" character is weak. So the research now has a clear map: curvature is closed by obstruction; topology survives observationally but not derivationally; and the remaining distance to a bridge is the derivation from GV, with a faithful realization of distinct-yet-dependent contributions.

No changes were made to either repository.

---

## Sources

- FLRW is conformally flat with vanishing Weyl tensor: [FLRW cosmologies](https://heiup.uni-heidelberg.de/catalog/view/1056/1814/101482), [Weyl-invariant gravity](https://arxiv.org/pdf/2609.28542v1), [FRW from geometric algebra](https://arxiv.org/html/2402.16680v2)
- "A map based solely on Weyl curvature cannot describe such cosmological backgrounds": [gauge theory correspondence for flat FLRW](https://arxiv.org/html/2612.24162v1)
- Hodge star eigenvalues by signature, \(\star^2=-1\) in Lorentzian on two-forms: [Hodge star operator](https://en.wikipedia.org/wiki/Hodge_star_operator)
- Lorentzian self-dual variables, \(\ast^2=-1\): [Revisiting LQG with self-dual variables](https://iopscience.iop.org/article/10.1088/1361-6382/ad2cec)
- Lorentzian self-dual/anti-self-dual parts are complex conjugates; instantons require Euclidean signature: [Self-duality and signature](https://arxiv.org/html/2604.20772)
- Euclidean \(\ast^2=1\) and real self-dual/anti-self-dual splitting: [Fermionic instantons](https://arxiv.org/pdf/1604.05400v2)
- Instantons as (anti)self-dual finite-action Euclidean solutions: [Yang–Mills equations](https://en.wikipedia.org/wiki/Yang%E2%80%93Mills_equations)
- Instantons and the axial anomaly / \(\eta'\) mass: [axial anomaly and \(\eta'\)](https://arxiv.org/html/2105.00923v2), [prodigal Goldstone boson](https://arxiv.org/html/hep-ph/9507343)
- "Purely electric/magnetic" defined by existence of an observer with vanishing part: [spacetime dynamics of spinning particles](https://arxiv.org/html/1207.0470v3)
- Magnetic part vanishes for shear- and vorticity-free congruences: [gravitomagnetism and curvature invariants](https://arxiv.org/html/1603.03143)
- Almost-product structure definition, \(P^2=\mathrm{Id}\), \(P\neq\pm\mathrm{Id}\): [almost product structures](https://arxiv.org/pdf/0707.3360v1); complementary distributions and integrability: [almost-complex and almost-product Einstein manifolds](https://arxiv.org/pdf/dg-ga/9612009)
- Cosmic topology: matched circles and observational searches: [Cosmic topology Va](https://arxiv.org/html/2608.25033v1), [Planck 2013 XXVI](https://sci.esa.int/web/planck/-/56610-planck-2013-results-xxvi), [cosmic topology constraints](https://arxiv.org/html/2606.24886)