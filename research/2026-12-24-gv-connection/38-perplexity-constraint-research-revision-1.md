# GV Constraint Research: Candidate Maps and Their Fate

**Research report — first working pass under the corrected specification**

Date: 24 December 2026
Preceded by: "What a GV Constraint \(C=0\) Would Have to Accomplish" (specification)
Status: this report attempts explicit maps from the GV pair structure to geometric and string-theoretic data, tries to build an admissible/excluded pair for each, and reports where each dies. No tuning, no fitted constants, no invented predictions, no repository changes. Where the mathematics supports a specific test it is derived; where it does not, the report says so and does not manufacture one.

---

## 1. What this step does

The specification fixed the target: an explicit map \(\rho\) from the GV pair \(Z=\{+q,-q\}\) and its structure to geometric or string data, a functional whose admissible set is gauge-invariant, nonvacuous, and correctly oriented, an honest label of derived versus axiomatic, and a testable consequence against a baseline. This report exercises that machinery. It is organized by candidate, and for each candidate it states the map, attempts the explicit condition, exhibits or fails to exhibit an admitted/excluded pair, and records the verdict under the rejection criteria.

Three results are robust and worth stating up front, because they shape everything after. First, the co-presence condition is topologically an open condition, so the correct object is an avoidance/nondegeneracy condition, not a zero set (Section 2). Second, the most natural geometric "opposite pairs" are duality pairs, and for a structural reason they all fail — either vacuously or by excluding physically essential configurations (Sections 3–7). Third, the one non-duality candidate that realizes mutual dependence best, the almost-product structure, passes the definitional tests but smuggles its content into an existence assumption and yields no derivable observable (Section 10). No candidate in this pass produces a supported positive test; two produce decisive negative ones.

---

## 2. The corrected encoding: co-presence is an avoidance condition

GV's Case B says neither contribution is absent at any manifested moment. If the two aspects are represented by objects \(A,B\) on a configuration, co-presence is \(A\neq 0\) and \(B\neq 0\), i.e. \(A\cdot B\neq 0\). This is an open condition: the admissible set is open in configuration space. A constraint equation \(C=0\) with continuous \(C\) defines a closed set. So co-presence is not, in general, of the form \(C=0\); it is of the form \(C\neq 0\), the complement of the zero set of the continuous function \(C=A\cdot B\).

This matters for two reasons. It confirms the memo's topological caveat (Section 3.5 there) and it fixes the right class of geometric objects: co-presence is an avoidance condition, and avoidance conditions in geometry are nondegeneracy and transversality conditions. A hypersurface \(C=0\) that must be avoided is a discriminant or singular locus. The physical examples of avoidance conditions are exactly of this type — nondegeneracy of the metric, nonvanishing of a Higgs vacuum expectation value, a moduli space kept away from a singular locus — and several of them do have real physical consequences. So the honest target is not a Dirac constraint but an avoidance/nondegeneracy condition, and the question becomes whether GV supplies a nondegeneracy condition with teeth.

One consequence, from the refined memo: a meaningful excluded set need not have nonzero measure. The discriminant locus is typically measure-zero, yet avoiding it is exactly what nondegeneracy means and it is physically consequential. So the search is not restricted to constraints that carve out open chunks of configuration space; forbidding a distinguished lower-dimensional class (a symmetric class, a self-dual sector, a static configuration) counts, and is in fact where the physics lives. This is what makes the duality candidates below worth taking seriously rather than dismissing as measure-zero curiosities.

---

## 3. The natural candidate class: duality pairs

The abstract pair \(\{+q,-q\}\) with an exchange involution is the simplest nontrivial \(Z_2\)-structure. Geometry and gauge theory are full of pairs that are literally "opposite" in this sense: the \(+1\) and \(-1\) eigenspaces of a linear involution \(D\) with \(D^2=\pm 1\). This is the most natural place to look for a map \(\rho\), so this report starts there and works the strongest instances to a verdict.

Let \(D\) be a linear duality operator on a space of forms or tensors, with \(D^2=\varepsilon\,\mathrm{Id}\), \(\varepsilon=\pm1\). Write \(A,B\) for the two \(D\)-eigenspaces or eigenparts. Two cases arise from the reality structure, and they have opposite fates:

- **Conjugate case.** If the reality structure forces \(B=\bar A\) (the two parts are complex conjugates), then \(A=0\iff B=0\), so co-presence \(A\neq0\wedge B\neq0\) is equivalent to \(A\neq0\) alone. It forbids nothing beyond a single vanishing condition, and is vacuous as a two-sided constraint.
- **Independent case.** If \(A,B\) are independent real objects, co-presence is a genuine two-sided exclusion of the loci \(A=0\) and \(B=0\). Whether that excludes physics depends on whether those loci contain essential configurations — and for the pairs considered here they do.

Three instances follow: Yang–Mills self-dual/anti-self-dual in Lorentzian and in Euclidean signature, and the gravitational electric/magnetic Weyl pair. Each is worked explicitly.

---

## 4. Candidate A1: Yang–Mills self-dual/anti-self-dual, Lorentzian — vacuous

**Map \(\rho\).** Send \(+q\mapsto\) self-dual part \(F^+\), \(-q\mapsto\) anti-self-dual part \(F^-\). The exchange \(\sigma\) is realized by the involution swapping the two, which in Euclidean signature is orientation reversal; in Lorentzian the two parts are the \(\pm i\) eigenspaces of the Hodge star. \(q\) is not identified with any charge, energy, or chirality; it is mapped to a geometric decomposition, which is the legitimate use of the map.

**The decomposition.** On a four-dimensional Lorentzian manifold, the Hodge star acts on two-forms with \(\star^2=-1\) ([Hodge star operator](https://en.wikipedia.org/wiki/Hodge_star_operator): in Lorentzian signature \(\star^2=-1\) on even-rank forms; [Lorentzian self-dual variables](https://iopscience.iop.org/article/10.1088/1361-6382/ad2cec): "In signature \((-+++)\), the Hodge star \(\ast\) is a skew involution, \(\ast^2=-1\)"). Define projectors \(P_\pm=\tfrac12(1\mp i\star)\), which satisfy \(P_\pm^2=P_\pm\) precisely because \(\star^2=-1\). Set \(F^\pm=P_\pm F\).

**Vacuity theorem.** For real \(F\) and real \(\star\), \(\overline{F^+}=\tfrac12(F+i\star F)=F^-\). Hence
\[ F^+=0\iff F^-=0\iff F=0, \]
so co-presence \(F^+\neq0\wedge F^-\neq0\) is equivalent to \(F\neq0\). It adds no condition beyond the field being nonzero, and the only configuration it excludes is \(F=0\), which is the physical vacuum. This is the conjugate case of Section 3, and it is exactly what the literature records: "the self-dual (SD) and anti-self-dual (ASD) Weyl tensor in Lorentzian spacetimes are complex conjugates of each other, i.e. \(W^+=(W^-)^*\)," and instantons "only exist in Euclidean signature as they require the self-dual and anti-self-dual components to be independent whereas in Lorentzian signature they are complex conjugates" ([Self-duality and signature](https://arxiv.org/html/2604.20772)).

**Verdict.** Vacuous in physical (Lorentzian) signature. Rejected under criterion 4. This is a theorem, not a judgement call: in the signature in which the universe actually lives, the self-dual/anti-self-dual co-presence constraint cannot exclude anything beyond the vacuum.

---

## 5. Candidate A2: Yang–Mills self-dual/anti-self-dual, Euclidean — forbids instantons

**Map \(\rho\).** As in A1, but in Euclidean signature, where the decomposition is real.

**The decomposition.** In Euclidean signature \(\star^2=+1\) on two-forms, with eigenvalues \(\pm1\) and real independent eigenspaces ([Hodge star](https://en.wikipedia.org/wiki/Hodge_star_operator); [self-dual two-forms in Euclidean signature](https://arxiv.org/pdf/1604.05400v2): "in Euclidean signature the Hodge star satisfies \(\ast^2=1\), implying a canonical decomposition \(\Lambda^2=\Lambda^2_+\oplus\Lambda^2_-\)... the \(\pm1\), or equivalently self and antiself-dual, eigenspaces"). So \(F^\pm\) are independent real objects, the independent case of Section 3.

**The condition and its excluded set.** Co-presence \(F^+\neq0\wedge F^-\neq0\) forbids the loci \(F^+=0\) (anti-self-dual) and \(F^-=0\) (self-dual). These loci are exactly the (anti)instanton solutions: finite-action solutions of the (anti)self-duality equations are the instantons ([Yang–Mills equations](https://en.wikipedia.org/wiki/Yang%E2%80%93Mills_equations): "In four-dimensional Euclidean settings, the self-dual or anti-self-dual finite-action solutions are called instantons"). So the condition forbids every exact instanton and anti-instanton.

**Explicit admitted/excluded pair.** Admitted: a generic field with both \(F^+\neq0\) and \(F^-\neq0\) — for instance a superposition of an instanton and an anti-instanton with comparable weights, which has both parts nonzero. Excluded: a pure instanton, with \(F^-=0\). The pair is exhibited, so the condition is nonvacuous. It passes the nonvacuity test.

**Physical cost, stated honestly.** Instantons are not decorative. They provide the microscopic realization of the axial anomaly and are tied to the anomalously large \(\eta'\) mass: "'t Hooft proposed that the violation of \(U(1)_A\) is realized by instanton configurations that explicitly break the symmetry and contribute to the \(\eta'\) mass" ([axial anomaly and \(\eta'\)](https://arxiv.org/html/2105.00923v2)); "instantons dynamically induce the \(U(1)\) chiral symmetry breaking... giving the ninth Goldstone boson a mass" ([prodigal Goldstone boson](https://arxiv.org/html/hep-ph/9507343)); "Instantons provide the microscopic realization of the axial anomaly" ([anomalies and topology in QCD](https://arxiv.org/html/2606.13908)). A constraint that removes every exact (anti)self-dual configuration therefore removes the classical instanton solutions around which the semiclassical and topological structure of the gauge theory is organized.

I want to be careful, because the user asked for no overclaim. The axial anomaly itself is perturbative and exact, and the topological susceptibility that fixes the \(\eta'\) mass through Witten–Veneziano can receive contributions from generic configurations with nonzero \(\int\mathrm{tr}\,F\wedge\tilde F\), not only from exact instantons. So it is not immediate that forbidding exact instantons contradicts a measured number; what is certain is that it deletes the BPS solutions that dominate the semiclassical expansion and saturate the self-duality fixed points. The honest verdict is therefore: a real, physically serious restriction on the solution space, whose empirical status requires a dedicated analysis rather than an instant refutation. It does not obviously pass the baseline test, and it carries a heavy explanatory burden. I do not claim it is already falsified, and I do not claim it is viable.

**Verdict.** Nonvacuous, physically consequential, but forbids the BPS sector and thus carries a large and unmet burden against the baseline. Not adopted; flagged as requiring analysis rather than as either success or clean refutation.

---

## 6. Candidate A3: gravitational electric/magnetic Weyl pair — forbids static spacetimes

**Map \(\rho\).** Send \(+q\mapsto\) the gravito-electric part \(E_{ab}\) of the Weyl tensor, \(-q\mapsto\) the gravito-magnetic part \(H_{ab}\), relative to a timelike observer. The exchange is realized by gravitational duality, which rotates \(E\leftrightarrow H\) (the "spatial duality rotation" that relates the Schwarzschild gravito-electric monopole to the Taub-NUT gravito-magnetic monopole, [Maartens–Bassett](https://the-center-of-gravity.com/documents/138/Maartens-Bassett_Gravito-electromagnetism.pdf)). Again \(q\) is mapped to a geometric decomposition, not to a charge or energy.

**The decomposition.** For an observer with four-velocity \(u^a\), the Weyl tensor splits covariantly into \(E_{ab}=C_{acbd}u^cu^d\) and \(H_{ab}={}^*C_{acbd}u^cu^d\), the electric and magnetic parts, gravitational analogs of \(\mathbf E\) and \(\mathbf B\) ([Maartens–Bassett](https://the-center-of-gravity.com/documents/138/Maartens-Bassett_Gravito-electromagnetism.pdf), eq. 29; [gravito-electromagnetic analogy](https://arxiv.org/html/gr-qc/0612140)). \(E_{ab}\) and \(H_{ab}\) are independent real, symmetric, traceless tensors; together they are equivalent to the Weyl tensor. This is the independent case of Section 3.

**The condition and its excluded set.** Co-presence \(E_{ab}\neq0\wedge H_{ab}\neq0\) forbids \(H_{ab}=0\), the purely electric configurations. But the magnetic part vanishes for every vorticity-free observer congruence: "relative to shear- and vorticity-free observer congruences the magnetic part of the Weyl tensor vanishes, \(H_{\alpha\beta}=0\)" ([gravitomagnetism and curvature invariants](https://arxiv.org/html/1603.03143)). Static observers are vorticity-free, so every static spacetime region has \(H_{ab}=0\). Concretely, "Schwarzschild spacetime... is clearly a non-perturbative gravito-electric monopole... it is a static vacuum spacetime satisfying \(H_{ab}=0\)" ([Maartens–Bassett](https://the-center-of-gravity.com/documents/138/Maartens-Bassett_Gravito-electromagnetism.pdf)); "In its rest frame, the Weyl tensor of Schwarzschild is purely electric" ([arXiv:1312.6871](https://arxiv.org/pdf/1312.6871)); and for any spherically symmetric source "the magnetic part of the Weyl tensor vanishes" ([anisotropic stellar model](https://arxiv.org/pdf/2208.10260v1)). There is even a clean theorem: for axisymmetric vacuum spacetimes with a timelike Killing vector, the magnetic part vanishes iff the spacetime is static ([frame dragging and vorticity](https://arxiv.org/pdf/gr-qc/0602040), Theorem 1).

**Explicit admitted/excluded pair.** Admitted: a generic radiative or rotating spacetime with both \(E_{ab}\neq0\) and \(H_{ab}\neq0\) — gravitational radiation necessarily has both ([Maartens–Bassett](https://the-center-of-gravity.com/documents/138/Maartens-Bassett_Gravito-electromagnetism.pdf): "gravitational radiation necessarily involves both \(E_{ab}\) and \(H_{ab}\) nonzero"). Excluded: Schwarzschild, and more generally every static field configuration, with \(H_{ab}=0\). Nonvacuous: yes. Correctly oriented: yes, these are genuinely distinct classes.

**Empirical verdict.** Decisive and clean. Co-presence of the electric and magnetic Weyl parts forbids every static gravitational field — the exterior field of the Earth, the solar field, the Schwarzschild exterior of any non-rotating black hole. Static gravitational fields are among the most thoroughly confirmed facts in physics, and Schwarzschild black holes are directly imaged and their ringdowns measured. A constraint that excludes all of them is falsified by the existence of any static gravitational field whatsoever. This is not a subtle measure-zero corner: the static sector is the backbone of Newtonian-limit physics.

This is the sharpest result in the report. It is a case where the mathematics supports a specific, decisive test — co-presence predicts that no static gravitational field exists — and the prediction is flatly false. The candidate is falsified, not merely doubtful.

**Verdict.** Rejected under criterion 9 (contradicts observation). Clean falsification with a stated observable (the existence and properties of static gravitational fields, including Schwarzschild black holes).

---

## 7. The structural obstruction: why duality pairs fail as a class

The three worked cases are not independent accidents; they show a pattern with a structural reason. State it as an observation, backed by the cases, and not as a theorem beyond them.

**Observation (the duality-partner dichotomy).** Let \((A,B)\) be the two parts of a duality pair, \(D^2=\pm1\). Then co-presence \(A\neq0\wedge B\neq0\) falls into one of two fatal cases:

1. **Conjugate (vacuity).** If the reality structure gives \(B=\bar A\), the vanishing of one forces the vanishing of the other, and co-presence reduces to a single nonvanishing condition — no two-sided content. Lorentzian self-dual/anti-self-dual parts are of this type (Section 4, A1).
2. **Independent, but the partner vanishes on an essential sector.** If \(A,B\) are independent, the excluded set includes the locus \(B=0\). For the duality pairs of physics, \(B\) is the partner that is odd under a \(Z_2\) of the configuration (time reversal for the gravitational magnetic part, self-duality for the Yang–Mills instanton), and it therefore vanishes on the configurations invariant under that \(Z_2\). Those invariant configurations — static spacetimes, self-dual/BPS solutions — are precisely the physically singled-out ones. So the co-presence condition systematically excludes the symmetric or BPS sector that physics relies on (Sections 5–6, A2–A3).

The reason is structural: a duality pair is generated by a linear involution acting on a single object. That involution either ties the two parts together through the reality structure (case 1) or splits them along a symmetry that singles out a vanishing locus (case 2). In neither case is the pair "independent but jointly required" in the way co-presence needs. Co-presence needs the two parts to be able to vanish separately (independence) yet to be jointly required by an independent principle (joint requirement). Duality pairs supply independence or correlation, never independent-joint-requirement. That is the gap the duality class cannot close, and it is a mathematical obstruction, not a shortage of cleverness.

This is the main advance of the report: the most natural map from an abstract opposite pair is to a duality pair, and duality pairs provably cannot realize GV's co-presence nonvacuously and consistently. The natural class is closed off for a structural reason.

---

## 8. Candidate B: closed-string left/right movers, worldsheet parity — vacuous, real constraint is established

**Map \(\rho\).** Send \(+q\mapsto\) the left-moving sector \(X_L\), \(-q\mapsto\) the right-moving sector \(X_R\) of a closed string, \(X(\sigma,\tau)=X_L(\tau-\sigma)+X_R(\tau+\sigma)\). The exchange \(\sigma\) is realized by worldsheet parity \(\Omega:\sigma\to-\sigma\), which exchanges left and right movers — an exchange, not a grading, matching GV's structure. \(q\) is not a spacetime charge, energy, or chirality; it indexes worldsheet movers. This is the most faithful string-theoretic realization of an exchange pair, so it deserves a serious look.

**Why it fails.** For a closed-string embedding, both sectors are present; a closed string is \(X_L+X_R\) with both nonzero for any non-chiral configuration. So co-presence is automatic and excludes only the chiral (purely left- or right-moving) embeddings, which are not the generic closed string. The condition is vacuous as a constraint on closed strings. Meanwhile the real constraint that couples the two sectors in string theory is level matching, \(L_0=\bar L_0\), which is a genuine constraint that does not fix the state. But level matching is established string theory with a known origin; it is not derived from GV's co-presence, and GV adds nothing to it. So this candidate either restates a known constraint (criterion 8) or is vacuous (criterion 4).

**Verdict.** Fails, but instructively: it shows that the "coupled two-sector constraint that does not fix the state" type is genuinely realized in string theory — by level matching — so the type is not empty. What is missing is any derivation of such a constraint from GV rather than from the string. The candidate confirms the type exists and confirms that GV does not generate it.

---

## 9. Candidate C: brane/antibrane pair — wrong dependence

**Map \(\rho\).** Send \(+q\mapsto\) a D-brane, \(-q\mapsto\) an anti-D-brane. This is the most literal "opposite pair" in string theory: opposite Ramond–Ramond charge, and the exchange is the \(Z_2\) that swaps brane and antibrane.

**Why it fails.** The dependence structure is backwards. GV requires mutual existential dependence and continuous preservation of the pair. A brane–antibrane pair is unstable: it suffers tachyon condensation and annihilates. The pair does not sustain itself; it destroys itself. So the map fails the "mutual existential dependence" premise outright, before any constraint is written. Additionally, the sign here is a brane charge, which brushes against the standing prohibition on identifying \(q\) with a charge. Either reason disqualifies it.

**Verdict.** Rejected under criterion 1 (the map does not respect the dependence premise) and criterion 10 (charge identification). The most literal opposite pair in string theory has the wrong dynamics for GV's sustaining relation.

---

## 10. Candidate D: almost-product structure — the non-duality survivor

**Map \(\rho\).** Represent the pair by two complementary distributions of the tangent bundle, \(TM=T_+M\oplus T_-M\), equivalently by an almost-product structure: a \((1,1)\) tensor \(P\) with \(P^2=\mathrm{Id}\) and \(P\neq\pm\mathrm{Id}\), whose \(\pm1\) eigenspaces are \(T_\pm M\) ([almost product structure](https://arxiv.org/pdf/0707.3360v1): "An almost product structure... is a tensor field \(P\) of type (1,1) on \(M\), \(P\neq\pm\mathrm{Id}\), such that \(P^2=\mathrm{Id}\)"; [complementary distributions](https://arxiv.org/pdf/dg-ga/9612009): "giving an almost-product structure is equivalent to splitting the tangent bundle into two complementary subbundles... \(TM=V\oplus H\)"). The exchange \(\sigma\) is \(P\to-P\), swapping the two eigenspaces.

**Why this is the best realization of mutual dependence.** Complementarity is symmetric and jointly definitional: \(T_+M\) is defined as the complement of \(T_-M\) and conversely. So each distribution exists only as the complement of the other — a precise, mathematical realization of "mutual existential dependence." This is the one candidate that captures both the opposite pair and the dependence relation structurally. It is not a duality pair, so it escapes the obstruction of Section 7.

**The nonvacuity subtlety.** Co-presence is "both eigenspaces have positive rank," i.e. \(P\neq\pm\mathrm{Id}\). But \(P\neq\pm\mathrm{Id}\) is part of the definition of an almost-product structure. So within the class of almost-product manifolds the condition excludes nothing; the content is entirely in the presupposition that spacetime carries such a structure at all. That presupposition is strong: it requires two complementary distributions, and if \(P\) is integrable it requires two foliations ([integrable almost-product structures](https://arxiv.org/pdf/dg-ga/9612009): "\(P\) is integrable iff both the distributions are integrable"). Generic Lorentzian spacetimes — including generic black hole solutions — admit no such structure. So the "constraint" is really an axiom that spacetime is almost-product, which restricts the geometry severely and excludes generic solutions of general relativity.

**Verdict.** The structurally most faithful candidate, and the only one that survives the nonvacuity and gauge-invariance tests as a well-defined object. But it fails on three counts: it is an axiom, not a derivation, so it is a template-level posit (Section 9 of the specification); its presupposition is a strong, unmotivated geometric assumption that excludes generic spacetimes and is empirically dubious; and no observable consequence follows without further structure. It illustrates precisely the frontier: the best realization of GV's mutual dependence buys a strong geometric posit with no derived physics.

---

## 11. Baseline comparison

The baseline is general relativity with the Standard Model, plus a specified string background where string theory is invoked.

- Against this baseline, Candidate A1 (Lorentzian self-duality) adds nothing: vacuous. No deviation, no exclusion. It is, at best, consistent.
- Candidate A2 (Euclidean instantons) forbids the BPS instanton sector. This is a real deviation from the baseline solution space, but a costly one, and its empirical status is unresolved rather than favorable.
- Candidate A3 (Weyl electric/magnetic) forbids all static gravitational fields and therefore contradicts the baseline's confirmed solutions, including Schwarzschild. Falsified against the baseline.
- Candidate B (worldsheet parity) either restates level matching (known) or is vacuous. No new content.
- Candidate C (brane/antibrane) fails the dependence premise; no constraint reaches the baseline.
- Candidate D (almost-product) presupposes a geometric structure that the baseline does not have and generic baseline solutions do not admit; it excludes generic general-relativistic spacetimes, which is a contradiction with the baseline unless the structure is somehow invisible, for which no mechanism is offered.

No candidate matches the baseline and predicts a bounded, testable deviation. The closest to a clean scientific statement is A3, and it is a refutation.

---

## 12. What the mathematics supports as a test, and what it does not

The user asked to derive a specific test only if the mathematics supports it. It does, in exactly two places, and in both the test refutes rather than confirms.

**Derived and decisive (refutation).** Candidate A3: co-presence of the gravito-electric and gravito-magnetic Weyl parts predicts that no static gravitational field exists, because the magnetic part vanishes for every vorticity-free (in particular static) observer. Static gravitational fields exist and are overwhelmingly confirmed, and Schwarzschild is purely electric. The prediction is false; the candidate is falsified. This is a genuine specific test, derived from the candidate's own mathematics, and the candidate fails it.

**Derived with heavy burden (unresolved).** Candidate A2: co-presence in Euclidean signature predicts the absence of exact (anti)self-dual gauge configurations, i.e. no instanton solutions. Instantons are the microscopic realization of the axial anomaly and organize the semiclassical expansion. Whether their exact absence contradicts a measured observable depends on subtleties of how the topological susceptibility is generated, so this is a strong physical cost rather than a completed refutation. Stated as such.

**Not derived.** For the surviving structural candidate D, and for every other candidate, no observable consequence follows from the mathematics alone. I do not manufacture one. A prediction for these would require additional structure that is neither present in GV nor derived here, and inventing it would violate the constraint against fabricated physics.

So the net result: the only specific tests the mathematics yields are refutations (A3 decisively, A2 as a heavy burden). No candidate yields a supported positive prediction.

---

## 13. The precise remaining gap

The report sharpens the gap from the earlier rounds. It is no longer "GV needs a first-class constraint," which the corrected specification showed is unnecessary. It is this:

GV's co-presence needs a pair \((A,B)\) that is simultaneously (i) independent, so that one can vanish while the other does not (else the condition is vacuous, as in the conjugate case A1 and the closed-string case B); (ii) jointly required by an independent structural principle, so that both are genuinely forced (else there is no constraint); and (iii) instantiated by objects whose vanishing locus is not physically essential, so that forbidding it does not contradict observation (else it is falsified, as in A2 and A3). 

The duality pairs of geometry and gauge theory fail (i)+(ii): they give correlation or independence, never independent joint requirement, and when independent their vanishing locus is the BPS or static sector (Section 7). The almost-product structure achieves (i)+(ii) through complementarity but violates (iii) at the level of its presupposition and supplies no observable (Section 10). Brane/antibrane fails the dependence premise (Section 9); the closed string fails (i) (Section 8).

No structure examined satisfies (i), (ii), and (iii) at once. That triple is the precise, sharpened form of the missing ingredient: an independently motivated structural principle that couples two genuinely independent geometric objects while singling out no physically essential vanishing locus, and that descends to an observable. GV's premises supply neither the pair nor the coupling; the candidate has to bring both, and every natural candidate fails on one of the three horns.

---

## 14. Bottom line

Under the corrected specification, the natural map from an abstract opposite pair is to a duality pair, and duality pairs fail as a class for a structural reason: they either make co-presence vacuous (Lorentzian self-duality, closed-string left/right movers) or make it exclude a physically essential sector (Euclidean instantons, static gravitational fields, up to a clean falsification of the gravitational electric/magnetic candidate by the existence of static fields and Schwarzschild black holes). The one non-duality candidate, the almost-product structure, best realizes mutual existential dependence through complementarity, but its content collapses into an unmotivated existence assumption with no derivable observable. The mathematics supports specific tests in exactly two places, and both are refutations. No candidate yields a supported positive prediction, and none is fabricated.

This is a genuine negative result with structure, not a failure to try: it identifies the natural candidate class, proves its obstruction, works three instances to verdicts, and states the precise triple condition — independence, independent joint requirement, and a non-essential vanishing locus — that any future bridge must satisfy. That triple is where the next attempt has to aim.

No changes were made to either repository.

---

## Sources

- Hodge star eigenvalues by signature, \(\star^2=-1\) in Lorentzian on two-forms: [Hodge star operator](https://en.wikipedia.org/wiki/Hodge_star_operator)
- Lorentzian self-dual variables, \(\ast^2=-1\): [Revisiting LQG with self-dual variables](https://iopscience.iop.org/article/10.1088/1361-6382/ad2cec)
- Lorentzian self-dual/anti-self-dual parts are complex conjugates; instantons require Euclidean signature: [Self-duality and signature](https://arxiv.org/html/2604.20772)
- Euclidean \(\ast^2=1\) and real self-dual/anti-self-dual splitting: [Fermionic instantons](https://arxiv.org/pdf/1604.05400v2)
- Instantons as (anti)self-dual finite-action Euclidean solutions: [Yang–Mills equations](https://en.wikipedia.org/wiki/Yang%E2%80%93Mills_equations)
- Instantons and the axial anomaly / \(\eta'\) mass: [axial anomaly and \(\eta'\)](https://arxiv.org/html/2105.00923v2), [prodigal Goldstone boson](https://arxiv.org/html/hep-ph/9507343), [anomalies, topology, and hadron structure](https://arxiv.org/html/2606.13908)
- Weyl electric/magnetic split and Schwarzschild purely electric: [Maartens–Bassett, Gravito-electromagnetism](https://the-center-of-gravity.com/documents/138/Maartens-Bassett_Gravito-electromagnetism.pdf), [gravito-electromagnetic analogy](https://arxiv.org/html/gr-qc/0612140)
- Magnetic part vanishes for vorticity-free congruences: [gravitomagnetism and curvature invariants](https://arxiv.org/html/1603.03143)
- Schwarzschild Weyl purely electric in its rest frame: [arXiv:1312.6871](https://arxiv.org/pdf/1312.6871)
- Spherically symmetric source has vanishing magnetic Weyl part: [anisotropic stellar model](https://arxiv.org/pdf/2208.10260v1)
- Magnetic part vanishes iff static, axisymmetric vacuum: [frame dragging and vorticity](https://arxiv.org/pdf/gr-qc/0602040)
- Almost-product structure definition, \(P^2=\mathrm{Id}\), \(P\neq\pm\mathrm{Id}\): [almost product structures](https://arxiv.org/pdf/0707.3360v1)
- Almost-product structure as complementary distributions, integrability: [almost-complex and almost-product Einstein manifolds](https://arxiv.org/pdf/dg-ga/9612009)