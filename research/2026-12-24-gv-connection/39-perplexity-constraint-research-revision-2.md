# GV Constraint Research: Candidate Maps and Their Fate

**Research report — Revision 2 (corrected and extended)**

Date: 24 December 2026
Supersedes: Revision 1 (same title). This revision corrects three overgeneralizations in Revision 1, preserves its valid negative results, and pursues the strongest surviving candidate.
Status: explicit maps from the GV pair structure to geometric and string data, worked to verdicts. No tuning, no fitted constants, no invented predictions, no repository changes. Where the mathematics supports a specific test it is derived; where it does not, the report says so.

---

## 1. Corrections and what changes

Three errors in Revision 1 are corrected here. Each is stated, then fixed, then its consequences propagated.

**Correction 1 — Case B is global, and the Weyl split is observer-dependent.** Revision 1 claimed the gravitational electric/magnetic Weyl mapping was "decisively falsified" because a static region has vanishing magnetic part. That argument is invalid on two counts. First, Case B quantifies over the entire manifestation, not over each spacetime region, so a static region inside a larger non-static spacetime does not violate a global co-presence condition. Second, the electric/magnetic split depends on an observer's four-velocity, so a condition phrased in \(E_{ab},H_{ab}\) for a chosen observer is not observer-independent and cannot be a well-posed global admissibility condition as stated. The fix is to reassess at the global level and to reformulate the condition in observer-independent terms; the falsification is retracted, and what survives is a different, valid criticism plus an invariant reformulation (Section 3).

**Correction 2 — almost-product structures are generic, not restrictive.** Revision 1 claimed generic Lorentzian spacetimes "cannot admit" an almost-product structure. That is false. Every time-orientable Lorentzian manifold admits a smooth timelike unit vector \(u\), and \(P(v)=v+2g(u,v)u\) is an almost-product structure with \(P^2=\mathrm{Id}\) for signature \((-,+,+,+)\). So existence is generic. The fix is to separate existence, integrability, and physically preferred selection, and to restate the candidate's failure accordingly (Section 4).

**Correction 3 — no universal no-go for duality pairs.** Revision 1 stated a "duality-partner dichotomy" and implied a no-go for all duality pairs. That overreached. What was actually tested is local, linear-involution decompositions of a single object; within that scope the conjugate case is genuinely vacuous, but the independent case is case-dependent, not a theorem. The fix is to state the precise scope and to examine whether globally defined or relationally identified pairs escape the specific counterexamples (Section 5).

Nothing here changes the specification document; the corrections are to how the specification was applied.

---

## 2. Preserved negative results

These survive the corrections unchanged and are restated concisely.

**A1 — Yang–Mills self-dual/anti-self-dual, Lorentzian: vacuous.** On a four-dimensional Lorentzian manifold the Hodge star on two-forms satisfies \(\star^2=-1\) ([Hodge star operator](https://en.wikipedia.org/wiki/Hodge_star_operator); [self-dual variables](https://iopscience.iop.org/article/10.1088/1361-6382/ad2cec): "In signature \((-+++)\), the Hodge star \(\ast\) is a skew involution, \(\ast^2=-1\)"). With projectors \(P_\pm=\tfrac12(1\mp i\star)\) and \(F^\pm=P_\pm F\), a real \(F\) gives \(F^-=\overline{F^+}\), so \(F^+=0\iff F^-=0\iff F=0\). Co-presence \(F^+\neq0\wedge F^-\neq0\) is equivalent to \(F\neq0\), adding nothing beyond the field being nonzero and excluding only the vacuum. This matches the literature: in Lorentzian signature "the self-dual (SD) and anti-self-dual (ASD) Weyl tensor... are complex conjugates of each other," and instantons "only exist in Euclidean signature as they require the self-dual and anti-self-dual components to be independent" ([Self-duality and signature](https://arxiv.org/html/2604.20772)). Vacuous; rejected under criterion 4. This is a theorem, and the corrections do not touch it.

**A2 — Yang–Mills self-dual/anti-self-dual, Euclidean: forbids instantons, heavy cost, unresolved.** In Euclidean signature \(\star^2=+1\) with real independent eigenspaces ([Fermionic instantons](https://arxiv.org/pdf/1604.05400v2)), so co-presence forbids \(F^+=0\) and \(F^-=0\), i.e. excludes all (anti)self-dual configurations, which are the instantons ([Yang–Mills equations](https://en.wikipedia.org/wiki/Yang%E2%80%93Mills_equations)). This split is diffeomorphism-invariant and needs no observer, so the observer objection of Correction 1 does not apply to it. Instantons are the microscopic realization of the axial anomaly and are tied to the \(\eta'\) mass ([axial anomaly and \(\eta'\)](https://arxiv.org/html/2105.00923v2); [prodigal Goldstone boson](https://arxiv.org/html/hep-ph/9507343); [anomalies and topology](https://arxiv.org/html/2606.13908)). I do not claim this is already falsified — the topological susceptibility can receive contributions from generic configurations — but it forbids the BPS sector and carries a heavy, unmet explanatory burden. It is also signature-limited: it is a statement in Euclidean signature with no direct Lorentzian observable. Not adopted; flagged as unresolved.

**B — closed-string left/right movers, worldsheet parity: vacuous; real constraint is established.** Both sectors are present for any non-chiral closed string, so co-presence is automatic or excludes only chiral embeddings; the genuine coupling constraint is level matching \(L_0=\bar L_0\), which is established string theory, not derived from GV. Either restates known physics (criterion 8) or is vacuous (criterion 4). Instructive: the "coupled two-sector constraint that does not fix the state" type is really realized by level matching, so the type is not empty — GV simply does not generate it.

**C — brane/antibrane: wrong dependence.** A brane–antibrane pair undergoes tachyon condensation and annihilates, so the pair does not sustain itself; this violates the mutual-dependence premise before any constraint is written, and the sign is a brane charge, brushing the prohibition on identifying \(q\) with a charge. Rejected under criteria 1 and 10.

These four negatives are unaffected by the corrections and stand.

---

## 3. Candidate A3 reassessed: Weyl electric/magnetic, global and observer-independent

### 3.1 The observer-dependence, made precise

For a timelike unit observer \(u^a\), the Weyl tensor splits as \(E_{ab}=C_{acbd}u^cu^d\) and \(H_{ab}={}^*C_{acbd}u^cu^d\), the electric and magnetic parts ([Maartens–Bassett](https://the-center-of-gravity.com/documents/138/Maartens-Bassett_Gravito-electromagnetism.pdf), eq. 29; [gravito-electromagnetic analogy](https://arxiv.org/html/gr-qc/0612140)). Different observers \(u\) give different \(E,H\). So "\(E_{ab}\neq0\) and \(H_{ab}\neq0\)" is a statement about a particular observer and is not, by itself, an invariant condition on the spacetime. This is the precise content of the objection: an admissibility condition phrased this way is observer-dependent and therefore not well-posed as a global constraint.

### 3.2 The invariant reformulation

The observer-dependence is removed by using the standard invariant notions. Following the definitions of the classification, a curvature tensor is "dubbed 'purely electric' ('purely magnetic') at that point" when "observers exist for which \(\mathbb H_{\alpha\gamma}=0\) (\(\mathbb E_{\alpha\gamma}=0\))" ([spacetime dynamics of spinning particles](https://arxiv.org/html/1207.0470v3)). Both notions quantify over observers — "there exists an observer such that..." — and are therefore observer-independent properties of the tensor.

From these definitions the equivalence is immediate. "Not purely electric" is the negation of "there exists an observer with \(H=0\)," which is "for every observer, \(H\neq0\)." "Not purely magnetic" is "for every observer, \(E\neq0\)." Therefore
\[ \text{neither purely electric nor purely magnetic} \iff \text{for every observer, } E_{ab}\neq0 \text{ and } H_{ab}\neq0. \]
So the observer-independent rendering of "both parts present" is exactly "both parts are nonzero for every observer," equivalently "the Weyl tensor is neither purely electric nor purely magnetic." This is the specification the objection demands: the admissibility condition becomes independent of arbitrary observer choice by being the statement that it holds for all observers, and this is an invariant property of the Weyl tensor.

### 3.3 Global versus pointwise: why the falsification is retracted

Revision 1's falsification used static regions: static observers are shear-free and vorticity-free, and for such congruences \(H_{ab}=0\) ([gravitomagnetism and curvature invariants](https://arxiv.org/html/1603.03143): "relative to shear- and vorticity-free observer congruences the magnetic part of the Weyl tensor vanishes"). I also over-compressed this as "vorticity-free"; the cited condition requires both shear-free and vorticity-free, and static congruences satisfy both, so Schwarzschild is purely electric ([arXiv:1312.6871](https://arxiv.org/pdf/1312.6871): "In its rest frame, the Weyl tensor of Schwarzschild is purely electric"). But this is a local, regional statement.

Read pointwise, the condition "for every observer \(E\neq0\) and \(H\neq0\)" fails at every point where some observer sees \(H=0\) — which includes every static region, and therefore includes the neighborhood of the Earth. Read pointwise, the condition would exclude our actual universe, because our universe contains static regions. Read globally, as Case B requires, the condition is about the entire manifestation, and a static region inside a larger non-static spacetime does not violate it. So the falsification depended on the wrong reading. Under the correct global reading it does not go through, and the "decisively falsified" verdict is withdrawn.

### 3.4 The surviving invariant condition, and its assessment

The condition that survives is the global, invariant one: the manifestation is not purely electric everywhere and not purely magnetic everywhere — equivalently, there is no global frame in which one Weyl part vanishes everywhere. Assess it against the tests.

- **Observer-independent.** Yes, by the equivalence of Section 3.2; it quantifies over all observers.
- **Nonvacuous.** It excludes spacetimes that are purely electric everywhere, of which Schwarzschild taken as an entire spacetime is one example. That is a legitimate general-relativistic configuration, not excluded by other principles, so the condition excludes something real. It also excludes globally purely magnetic spacetimes. Nonvacuity holds.
- **Explicit admitted/excluded pair.** Admitted: any spacetime containing gravitational radiation, where both \(E\) and \(H\) are nonzero somewhere (radiation "necessarily involves both \(E_{ab}\) and \(H_{ab}\) nonzero," [Maartens–Bassett](https://the-center-of-gravity.com/documents/138/Maartens-Bassett_Gravito-electromagnetism.pdf)). Excluded: Schwarzschild as a whole spacetime, purely electric everywhere. The pair is exhibited.
- **Consistent with observation?** Yes, and this is where the global reading matters. Our universe is not purely electric everywhere (it contains radiation and structure) and not purely magnetic everywhere (matter and static regions give \(E\neq0\)). So the condition is satisfied by the observed universe; it does not contradict observation. Excluding "a purely electric universe" forbids a configuration we do not inhabit, which is a landscape restriction, not a contradiction.
- **Observable consequence.** Weak. The condition says the universe must carry genuine dynamical gravitational content — it cannot be globally static and purely electric. That is consistent with the observed expanding, structured universe, and is close to something already known. It is not a sharp quantitative prediction, and I will not inflate it into one.

So the invariant Weyl condition passes observer-independence, nonvacuity, and consistency with observation. It is the strongest candidate to survive the corrections. Its weakness is observability: it excludes only configurations that are not our universe, so it yields no sharp falsifiable prediction, and it is a posit — nothing in GV forces the Weyl tensor to avoid being purely electric — rather than a derivation. I develop it as the leading survivor in Section 6.

---

## 4. Candidate D reassessed: almost-product structure

### 4.1 The explicit structure and the corrected existence claim

Let \((M,g)\) be time-orientable Lorentzian with signature \((-,+,+,+)\). It admits a smooth timelike unit vector field \(u\) (\(g(u,u)=-1\)). Define
\[ P(v)=v+2g(u,v)\,u. \]
Then \(P(u)=u+2g(u,u)u=u-2u=-u\), so \(u\) is an eigenvector with eigenvalue \(-1\); and for \(w\perp u\), \(g(u,w)=0\) gives \(P(w)=w\), eigenvalue \(+1\). Moreover \(P(P(v))=v\) for all \(v\), so \(P^2=\mathrm{Id}\), and since \(P\) has both eigenvalues \(\pm1\) it is not \(\pm\mathrm{Id}\). Hence \(P\) is an almost-product structure with \(\pm1\) eigenspaces the timelike line and the orthogonal spatial distribution, exactly as stated in the correction ([almost product structures](https://arxiv.org/pdf/0707.3360v1); [complementary distributions](https://arxiv.org/pdf/dg-ga/9612009)). Every time-orientable Lorentzian manifold admits such a \(P\). Revision 1's claim that generic spacetimes cannot admit one is withdrawn.

### 4.2 Existence, integrability, preferred selection

Three distinct questions must be kept apart.

- **Existence.** Generic, as just shown. Every time-orientable Lorentzian manifold has many such \(P\), one per timelike unit vector field \(u\). So "spacetime admits an almost-product structure" is not a restriction at all.
- **Integrability.** The spatial distribution \(u^\perp\) is integrable iff \(u\) is hypersurface-orthogonal, i.e. iff the congruence has vanishing vorticity (Frobenius). So integrability is equivalent to a vorticity-free timelike congruence, which holds for every globally hyperbolic spacetime (it has a global time function whose gradient is hypersurface-orthogonal). Globally hyperbolic spacetimes are exactly the physically predictive ones, so integrability too is generic among physically reasonable spacetimes. Note this is vorticity-free alone, distinct from the shear-and-vorticity-free condition that governs the magnetic Weyl part in Section 3.
- **Preferred selection.** Among the continuous family of admissible \(P\), which one? A canonical choice exists only when the spacetime carries a preferred timelike direction — a timelike Killing vector (static or stationary), or cosmic time (FRW). For a generic spacetime there is no preferred \(u\), so no preferred \(P\).

### 4.3 The corrected failure mode

Revision 1 said the candidate "excludes generic spacetimes." That is wrong. The corrected diagnosis: the almost-product structure exists generically and non-canonically, so the condition \(P\neq\pm\mathrm{Id}\) is satisfied by construction (it is part of the definition) and the candidate as "posit an almost-product structure" is vacuous. To have content it needs either a selection principle picking a preferred \(P\) — available only with a preferred frame, hence not generic — or a nontrivial condition imposed on the structure, which is not supplied. So Candidate D fails on non-canonicity and vacuity, not on over-restriction: the structure is too generic and too non-unique to constrain anything, and choosing one requires a preferred frame that generic spacetimes lack. This also reveals that the almost-product route and the Weyl route share a root: both reduce to the choice of a timelike vector field, hence both are observer-dependent until an invariant formulation (as in Section 3.2) or a preferred frame is supplied.

---

## 5. Scope of the duality obstruction, and whether global or relational pairs escape

### 5.1 The precise scope

What Revision 1 actually established, stated correctly, is this. Consider a local, linear-involution decomposition: a single object (a form or tensor) split by a duality operator \(D\) with \(D^2=\pm1\) into eigenparts \(A,B\). Then:

- In the **conjugate** case, where the reality structure forces \(B=\bar A\), co-presence is vacuous. This is a theorem, verified for Lorentzian self-dual/anti-self-dual parts (Section 2, A1).
- In the **independent** case, \(A,B\) are independent real objects, and co-presence excludes the loci \(A=0\) and \(B=0\). Whether that is fatal is case-dependent: it depends on what those loci contain. The Euclidean instanton case (A2) excludes the BPS sector, a heavy but not automatically disqualifying cost; the Weyl case, as corrected, is not fatal but raises the observer-dependence problem of Section 3.

So there is a genuine no-go only for the conjugate case. For the independent case there is a diagnostic, not a no-go. Revision 1 overreached in presenting this as a general obstruction to all duality pairs. The scope is: local linear-involution decompositions of a single object; the conjugate branch is closed, the independent branch is case-by-case.

### 5.2 Do global or relational pairs escape?

The question is whether a pair that is globally defined, or identified by a relation rather than by eigen-decomposition of one object, avoids the counterexamples. The answer is yes, and this is worth showing concretely, because it locates where such pairs then fail instead.

**A globally defined, relationally identified pair: Poincaré duality.** Take the pair to be a cohomology class and its Poincaré dual, \(H^k(M)\) and \(H^{n-k}(M)\) for a closed oriented \(n\)-manifold. These are globally defined and related by the nondegenerate Poincaré pairing, not by a local linear involution on a field. The pairing forces \(H^k\cong(H^{n-k})^*\), so \(b_k=b_{n-k}\): the two classes vanish together and are nonzero together. Co-presence "both nonzero" therefore reduces to \(b_k\neq0\), which is nonvacuous (it excludes manifolds with vanishing \(b_k\)), observer-independent, global, and diffeomorphism-invariant. So this pair escapes the duality obstruction of Section 5.1 entirely — it is neither vacuous in the conjugate sense nor observer-dependent.

But it fails elsewhere. It is a posit with no derivation from GV: nothing in the GV premises says spacetime cohomology must be nonzero in some degree. And it has no clear observable: restricting the cohomology of spacetime is a statement about global topology whose observational content (through cosmic topology, say) is indirect and not fixed here. So escaping the duality no-go relocates the failure to the no-derivation and no-observable problems (criteria 11 and 4.3). This directly answers Correction 3: global and relational pairs do avoid the specific duality counterexamples, but they land in the same wall the other candidates hit.

**Complementarity as a relational pair.** The almost-product structure of Section 4 is itself a relationally identified pair — two complementary distributions, each defined as the other's complement. It is global and relational, and it does escape the local-involution structure. But as shown, it is too generic and non-canonical to constrain, and its selection needs a preferred frame. So it too escapes the duality no-go and fails on other grounds (canonicity, observability).

**Verdict on Correction 3.** Escaping the duality obstruction by going global or relational is possible, and two concrete examples do it. But neither converts the escape into a viable bridge: both fail on derivation and observability. The duality no-go was real but narrow, and narrowing it correctly does not open a path — it moves the failure from "vacuity or exclusion" to "no derivation or no observable."

---

## 6. Strongest surviving candidate: the invariant Weyl condition

This is the candidate that best survives the corrections, so it is developed fully and pushed to its honest limit.

**Map \(\rho\).** Send \(+q\mapsto\) the electric part of the Weyl tensor, \(-q\mapsto\) the magnetic part, realized invariantly rather than through a chosen observer. \(q\) is not identified with any charge, energy, or chirality; it is assigned to a geometric decomposition of the free gravitational field, which is a legitimate use of the map. This mapping is an independently motivated premise, labeled as such, not derived from GV.

**The invariant condition.** The manifestation is neither purely electric nor purely magnetic, equivalently: for every observer, \(E_{ab}\neq0\) and \(H_{ab}\neq0\). This is observer-independent by the equivalence of Section 3.2, and it is the correct global, invariant rendering of co-presence.

**Nonvacuity, with an explicit pair.** Admitted: any spacetime with gravitational radiation, where both parts are nonzero somewhere (radiation has both). Excluded: Schwarzschild taken as an entire spacetime, which is purely electric everywhere. Both are legitimate general-relativistic configurations; the excluded one is not removed by any other principle. So the condition is nonvacuous and correctly oriented (admissibility is "not purely electric everywhere," excluding the purely-electric case).

**Observer-independence.** Established in Section 3.2; this is the point the correction demanded, and it is met by construction.

**Baseline and consistency.** Against general relativity, the condition excludes globally purely-electric and globally purely-magnetic spacetimes while admitting our universe, which has radiation and structure and is therefore neither. So it is consistent with observation; the exclusions it imposes are landscape restrictions on configurations we do not inhabit, not contradictions of observed physics.

**Observable consequence — stated honestly.** Weak, and I will not dress it up. The condition forbids a globally static, purely electric universe; equivalently it requires genuine dynamical gravitational content somewhere in the manifestation. That is consistent with, and close to already knowing, that the universe is expanding and structured. It is not a sharp quantitative prediction. To sharpen it would require additional structure that neither GV nor the Weyl tensor supplies, and inventing that would be fabricated physics, which is excluded.

**Derivation status.** A posit, not a derivation. Nothing in GV's premises forces the Weyl tensor to avoid being purely electric. The link from "co-presence of abstract contributions" to "Weyl parts not globally eliminable" is a structural analogy, honestly labeled, not a theorem.

**Verdict.** The invariant Weyl condition is the strongest survivor: it passes observer-independence, nonvacuity, correct orientation, and consistency with observation, which the other candidates do not all manage. It fails on two counts — it is a posit rather than a derivation, and it yields no sharp falsifiable prediction. So it is a better candidate than anything in Revision 1, but it is not yet a bridge: it satisfies the structural requirements while lacking the two things that would make it physics, a derivation and a test.

---

## 7. Baseline comparison (updated)

Against general relativity with the Standard Model (and a specified string background where relevant):

- A1 (Lorentzian self-duality): vacuous; no deviation, no exclusion; at best consistent.
- A2 (Euclidean instantons): forbids the BPS instanton sector; a real deviation with a heavy, unresolved cost, and signature-limited to Euclidean.
- A3, invariant Weyl condition: consistent with the baseline (admits our universe), excludes globally purely-electric/magnetic configurations; a landscape restriction with weak observable content, not a contradiction.
- B (worldsheet parity): restates level matching or is vacuous; no new content.
- C (brane/antibrane): fails the dependence premise; no constraint reaches the baseline.
- D (almost-product): now correctly seen as generic and non-canonical; vacuous as a condition, selection needs a preferred frame; no observable.

No candidate matches the baseline and predicts a bounded, testable deviation. The best-behaved candidate, the invariant Weyl condition, is consistent with the baseline but adds no sharp test. The only sharp statements the mathematics yields remain refutations or heavy costs (A2, A1), not confirmations.

---

## 8. What the mathematics supports as a test (updated)

- **Decisive refutation, retained:** A1, Lorentzian self-duality, is vacuous by theorem; the "test" is that it can exclude nothing but the vacuum. Correctly a negative, not a positive prediction.
- **Heavy cost, unresolved:** A2, Euclidean self-duality, forbids instantons; a strong physical burden, not a completed refutation, and Euclidean-limited.
- **Withdrawn:** the A3 falsification by static regions. It rested on a pointwise/regional reading that Case B's global character forbids; retracted.
- **Weak consistency, not a test:** the invariant Weyl condition excludes only non-inhabited configurations, so it yields a consistency statement (the universe is gravitationally dynamical) rather than a falsifiable prediction.

So the specific tests the mathematics supports are negative ones (A1 vacuity, A2 heavy cost); the strongest survivor yields consistency, not prediction. No positive, bounded, falsifiable prediction is derivable from any candidate, and none is fabricated.

---

## 9. The precise remaining gap (updated)

The corrections sharpen the gap and relocate part of it. Revision 1 stated it as three conditions — independence, independent joint requirement, and a non-essential vanishing locus. The corrections refine it in two ways.

First, the observer-dependence that sank the naive Weyl and almost-product routes is a fourth, distinct requirement: the admissibility condition must be formulated in observer-independent (invariant) terms, which in the Weyl case means quantifying over all observers and in the almost-product case means either an invariant condition or a preferred frame. Any candidate built on a spacetime split must meet this.

Second, the scope of the duality obstruction is now precise: only the conjugate branch is closed by theorem; the independent branch is case-by-case, and global or relational pairs escape it but fail on derivation and observability. So escaping the duality no-go is necessary but far from sufficient.

The gap in its sharpest current form: GV needs an invariant (observer-independent), globally well-defined pair that is independent yet jointly required, whose vanishing locus is not physically essential, that descends to a sharp observable, and that is derived from the GV premises rather than posited. The strongest survivor, the invariant Weyl condition, meets every requirement except the last two — derivation and sharp observability. Those two are now the entire remaining distance, and they are where any next attempt must aim.

---

## 10. Bottom line

The three overgeneralizations are corrected. Case B's global character withdraws the Weyl falsification, and the electric/magnetic condition is reformulated invariantly as "for every observer both parts are nonzero," which is observer-independent by construction; under the correct global reading it is consistent with observation, excluding only globally purely-electric or purely-magnetic spacetimes, and it is the strongest surviving candidate. The almost-product structure is generic, not restrictive, since every time-orientable Lorentzian manifold admits \(P(v)=v+2g(u,v)u\); it fails instead on non-canonicity and vacuity, sharing with the Weyl route a dependence on choosing a timelike vector field. The duality obstruction is narrowed to the conjugate case as a theorem, with the independent case a diagnostic, and global or relational pairs (Poincaré duality, complementarity) do escape it while failing on derivation and observability.

The net scientific position is unchanged in kind but much better supported: the strongest candidate is an invariant, observer-independent, nonvacuous, observationally consistent Weyl condition that is nevertheless a posit with no sharp test. The remaining distance to a bridge is exactly two things — a derivation from GV, and a sharp observable — and neither is supplied.

No changes were made to either repository.

---

## Sources

- Hodge star eigenvalues by signature, \(\star^2=-1\) in Lorentzian on two-forms: [Hodge star operator](https://en.wikipedia.org/wiki/Hodge_star_operator)
- Lorentzian self-dual variables, \(\ast^2=-1\): [Revisiting LQG with self-dual variables](https://iopscience.iop.org/article/10.1088/1361-6382/ad2cec)
- Lorentzian self-dual/anti-self-dual parts are complex conjugates; instantons require Euclidean signature: [Self-duality and signature](https://arxiv.org/html/2604.20772)
- Euclidean \(\ast^2=1\) and real self-dual/anti-self-dual splitting: [Fermionic instantons](https://arxiv.org/pdf/1604.05400v2)
- Instantons as (anti)self-dual finite-action Euclidean solutions: [Yang–Mills equations](https://en.wikipedia.org/wiki/Yang%E2%80%93Mills_equations)
- Instantons and the axial anomaly / \(\eta'\) mass: [axial anomaly and \(\eta'\)](https://arxiv.org/html/2105.00923v2), [prodigal Goldstone boson](https://arxiv.org/html/hep-ph/9507343), [anomalies, topology, and hadron structure](https://arxiv.org/html/2606.13908)
- Weyl electric/magnetic split; Schwarzschild purely electric; radiation has both parts: [Maartens–Bassett, Gravito-electromagnetism](https://the-center-of-gravity.com/documents/138/Maartens-Bassett_Gravito-electromagnetism.pdf), [gravito-electromagnetic analogy](https://arxiv.org/html/gr-qc/0612140)
- Magnetic part vanishes for shear- and vorticity-free congruences: [gravitomagnetism and curvature invariants](https://arxiv.org/html/1603.03143)
- "Purely electric/magnetic" defined by existence of an observer with vanishing part: [spacetime dynamics of spinning particles](https://arxiv.org/html/1207.0470v3)
- Schwarzschild Weyl purely electric in its rest frame: [arXiv:1312.6871](https://arxiv.org/pdf/1312.6871)
- Spherically symmetric source has vanishing magnetic Weyl part: [anisotropic stellar model](https://arxiv.org/pdf/2208.10260v1)
- Magnetic part vanishes iff static, axisymmetric vacuum: [frame dragging and vorticity](https://arxiv.org/pdf/gr-qc/0602040)
- Almost-product structure definition, \(P^2=\mathrm{Id}\), \(P\neq\pm\mathrm{Id}\): [almost product structures](https://arxiv.org/pdf/0707.3360v1)
- Almost-product structure as complementary distributions, integrability: [almost-complex and almost-product Einstein manifolds](https://arxiv.org/pdf/dg-ga/9612009)