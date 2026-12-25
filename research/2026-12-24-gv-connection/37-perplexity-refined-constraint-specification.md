# What a GV Constraint \(C=0\) Would Have to Accomplish

**Standalone research memo — specification, not a proposal**

Date: 24 December 2026
Scope: the mathematical requirements a candidate constraint \(C=0\), motivated by the God-Variable (GV) premises, would have to satisfy to connect GV to physical geometry or to string theory.
Status: no constraint is derived here. This memo specifies the target and the tests; it deliberately does not manufacture a candidate, a coefficient, or a prediction.

---

## 0. Purpose and standing

Earlier rounds established that the strongest surviving bridge between GV and physics is geometric connectivity, and that its only rigorous, non-vacuous realization is the constraint structure of gravity and gauge theory. A prior memo then concluded that turning this into a bridge "requires a new symmetry principle," on the grounds that first-class constraints generate gauge transformations. That conclusion was too strong. A constraint need not be first-class, and it need not generate any new redundancy: it can be invariant under the existing symmetries and simply restrict which physical configurations are admissible. This memo replaces the too-strong requirement with the correct minimal one and specifies it precisely.

The memo preserves every correction and negative finding from the preceding rounds (Sections 1 and 2) and treats them as binding constraints on any candidate.

---

## 1. Corrections carried forward (binding)

These are not negotiable restatements; any candidate that violates them is rejected on sight.

1. **Exchange is not a grading.** For \(Z_2=\{e,\sigma\}\) acting on the label set \(\{+q,-q\}\) by transposition, the linearization on \(V=\mathbb{C}e_+\oplus\mathbb{C}e_-\) decomposes as \(V\cong\mathbf{1}\oplus\varepsilon\), with the symmetric combination spanning \(\mathbf{1}\) and the antisymmetric combination spanning \(\varepsilon\). This is a splitting of the two-dimensional label space. It is not a classification of physical states into even and odd sectors. An exchange symmetry (like charge conjugation \(C\)) relates two sectors; a grading symmetry (like \((-1)^F\)) assigns \(\pm1\) to each state. These are inequivalent structures. GV's \(\sigma\) is an exchange. Case B ("neither contribution is absent") is a support/multiplicity condition, strictly weaker than \(\sigma\)-invariance, and is never an eigenstate condition.

2. **Superselection does not forbid opposite constituents.** Physical states are total-charge eigenstates and coherent superpositions of different total charge are forbidden ([Physical Observables and Superselection](https://arxiv.org/html/2611.17051)). But a definite-total-charge state can contain constituents of opposite charge: the charge-\(q\) sector is spanned by \(|\tilde q\rangle_A|q-\tilde q\rangle_B\) ([superselection and error correction](https://arxiv.org/html/2306.17230)), so a net-neutral state built from a \(+q\) and a \(-q\) constituent is the \(\tilde q=0\) case. Per-state co-presence of both signs is therefore fully consistent with superselection. The earlier "conflict" is retracted.

3. **Gauge redundancy is not sustenance.** A gauge redundancy identifies two descriptions of the same physical state; first-class constraints encode redundancies of description rather than physical restrictions ([Error Correction in Lattice QED](https://arxiv.org/pdf/2604.06149v1)). Mutual existential dependence is an ontological relation about what depends on what for its existence. No descriptive redundancy follows from it, and no existential dependence follows from a redundancy. Equating them is a category error and a smuggled premise.

---

## 2. Negative findings preserved (binding)

1. GV-CST as audited is a bistable reaction–diffusion system (Laplacian plus a cubic reaction term) with roughly six fitted coefficients; it contains no string content (no worldsheet, Virasoro, compactification, central-charge, moduli, graviton, or supersymmetry structure outside titles and a hardcoded dimension limit).
2. The "finite-size shock" is a four-parameter fit to five points with no error bars and an asymptote inconsistent with its own last two data points.
3. The "duality" \(k_c=1/b_k,\ \lambda_c=1/b_\lambda\) gives a baseline product \(\approx 1.699\); the reported \(\varepsilon\) values are deviations from that same baseline, so the "small \(\varepsilon\)" claim is circular. The earlier "\(+0.88\)" figure was an arithmetic error; the actual range is approximately \(-0.159\) to \(+0.182\).
4. Several analysis scripts do not parse (committed merge-conflict markers); there is no baseline comparison; some axes are labeled "proxy dimensions for now."
5. The foundational GV checkpoint states it has no new empirical prediction, that every specific candidate it examined is ordinary physics, and that no prediction beyond ordinary physics follows. Its only worked illustration of "invariant plus change" is the general-relativistic Hamiltonian constraint, which is ordinary physics.
6. No-global-symmetry, completeness, and positivity routes all fail as bridges: each requires identifying \(q\) as a conserved charge, a gauge charge, or an energy, which the GV premises forbid, and each restates a known consistency condition while constraining how GV may be read rather than restricting the string landscape.

---

## 3. Mathematical setup: what a constraint is

### 3.1 Spaces

Let \(\mathcal{C}\) be a configuration space: for physical geometry, Lorentzian metrics and matter fields on a manifold; for string theory, the space of consistent backgrounds (metric, dilaton, form fluxes, compactification data). Let \(\mathcal{G}\) be the group of gauge transformations acting on \(\mathcal{C}\) — diffeomorphisms and gauge transformations for geometry, and the appropriate duality/gauge group for string backgrounds. The physical configuration space is the orbit space

\[ \mathcal{P}=\mathcal{C}/\mathcal{G}. \]

A condition on physical configurations must descend to \(\mathcal{P}\); equivalently it must be invariant under \(\mathcal{G}\).

### 3.2 Three inequivalent senses of "\(C=0\)"

The notation \(C=0\) covers three mathematically distinct objects, and conflating them is a source of error. In the Dirac classification of constrained systems ([Error Correction in Lattice QED](https://arxiv.org/pdf/2604.06149v1); [Dirac conjecture](https://arxiv.org/html/2201.06558)):

- **First-class constraint.** \(C\) has weakly vanishing brackets with all constraints, \(\{C,\chi\}\approx 0\). First-class constraints are the generators of gauge transformations and encode redundancies; this correspondence holds in essentially all physical systems, though Dirac's conjecture that it always holds is not a theorem in full generality. This is the "new symmetry" route.
- **Second-class constraint.** Some brackets with other constraints are nonzero. Such a constraint does not generate a gauge transformation; it restricts the physical phase space and replaces Poisson brackets by Dirac brackets. Its presence changes the algebra of observables, which is itself a physically detectable effect.
- **Restriction on the solution space.** A gauge-invariant condition that selects a subset of physical solutions, without necessarily being a canonical constraint at all. This is the loosest and most general sense of "admissibility."

### 3.3 Why a new gauge symmetry is not mandatory

The prior memo's claim that a bridge "requires a new symmetry principle" implicitly assumed the first-class route. That assumption is unnecessary. A constraint that is invariant under the existing \(\mathcal{G}\), and that restricts the admissible physical configurations, is a legitimate object of the second-class or solution-space type. It introduces no new redundancy and generates no new gauge transformation. The minimal requirement is therefore weaker than a new symmetry: it is an independent, gauge-invariant admissibility condition. This memo adopts that weaker requirement as correct.

### 3.4 It is the admissible set that must be gauge-invariant

What must descend to \(\mathcal{P}=\mathcal{C}/\mathcal{G}\) is the admissible set, not the functional \(C\) itself. It is sufficient that the vanishing locus \(\mathcal{Z}_C=\{c:C(c)=0\}\) be invariant as a set, \(\mathcal{G}\cdot\mathcal{Z}_C=\mathcal{Z}_C\). A functional that transforms covariantly under \(\mathcal{G}\) still defines a gauge-invariant zero set whenever its zero section is preserved: the Einstein equation \(G_{ab}-8\pi G\,T_{ab}=0\) is a tensor equation that transforms covariantly, yet its solution set is diffeomorphism-invariant because the zero tensor is invariant. So \(C\) may be a tensor, a section of an associated bundle, or any object whose vanishing is gauge-independent. Only a functional whose zero set fails to be gauge-invariant is rejected (Section 8).

### 3.5 Topological type: equality versus inequality

A subtle but decisive point. GV's co-presence condition ("neither contribution is absent at any manifested moment") has the natural form of an inequality: if the two aspects are represented by densities \(\phi_+,\phi_-\), co-presence is \(\phi_+\phi_-\neq 0\), which defines an open subset of configuration space. A Dirac-type constraint \(C=0\) defines a closed subset. These have different topological types. A naive template that sets \(C=\phi_+\phi_-\) has zero set exactly where co-presence fails, so "\(C=0\)" would exclude precisely the admissible states — a sign inversion that a careless template will make and that the nonvacuity test in Section 5 must catch. Converting an open co-presence condition into a closed constraint requires an auxiliary derived functional, and any such conversion must be shown to preserve the intended admissible set rather than its complement. Candidate formulations must state explicitly whether admissibility is the zero set or its complement, and must verify the direction.

---

## 4. What a candidate \(C\) must accomplish

A candidate must supply four things, in order. Failing any one disqualifies it.

**4.1 A map from the GV structure to geometric data.** The GV premises provide: a two-element set \(Z=\{+q,-q\}\) with \(q\neq 0\) abstract and unidentified; mutual existential dependence between source and manifestation; continuous preservation of distinct opposite contributions (Case B). A candidate must specify a map \(\rho\) assigning to this abstract structure concrete geometric or string-theoretic data — for instance two fields, a bitensor, or a decomposition of a geometric quantity into two conjugate parts — such that Case B becomes a well-defined condition on that data. Without an explicit \(\rho\), the constraint cannot be evaluated on any configuration and is not a constraint. GV-CST supplies no such map (Section 2), so any \(\rho\) is new input and must be declared as such.

**4.2 A functional with a gauge-invariant zero set.** Given \(\rho\), a candidate must exhibit a functional \(C\) on the target configuration space such that its vanishing locus \(\mathcal{Z}_C\) (or, for an avoidance condition, its complement) is invariant under the existing symmetries (Section 3.4). \(C\) itself may transform covariantly. The admissibility set must be stated with the correct topological direction (Section 3.5).

**4.3 An independent derivation, or an honest label of axiom.** The candidate must either derive \(C\) from the stated GV premises by an explicit argument, or declare \(C\) a new independent axiom. In the second case it must not be presented as following from GV; the link to GV is then only a structural analogy and must be labeled as such.

**4.4 A testable consequence.** The candidate must yield either an exclusion prediction or a quantitative deviation against a stated baseline (Sections 6 and 7). Absent this it has no physical content, whatever its mathematical interest.

---

## 5. Nonvacuity test (operational)

Nonvacuity is the requirement that \(C\) actually do something. It is tested by exhibiting configurations, not by assertion.

**5.1 The pair test.** Exhibit explicitly:

- one physical configuration \(c_1\in\mathcal{P}\) with \(c_1\) admitted (i.e., \(C(c_1)=0\), or in the admissible set once the direction of Section 3.5 is fixed), where \(c_1\) is otherwise admissible under the known constraints; and
- one physical configuration \(c_2\in\mathcal{P}\) that is excluded by \(C\), where \(c_2\) is otherwise admissible under the known constraints and is not already ruled out by observation.

If no such pair can be exhibited, \(C\) is either vacuous (admits everything) or total (admits nothing). Both are rejected.

**5.2 Vacuity relative to known physics.** It is not enough that \(C\) be nonzero somewhere. If the only configurations \(C\) excludes are already excluded by the known constraints, or are already unphysical or observationally ruled out, then \(C\) adds nothing and is vacuous relative to known physics. Formally, with \(\mathcal{Z}_{\mathrm{known}}\) the solution set of the established constraints, \(C\) has content only if

\[ \mathcal{Z}_C\cap\mathcal{Z}_{\mathrm{known}}\ \subsetneq\ \mathcal{Z}_{\mathrm{known}} \]

with the excluded set nonempty and not already removed by other means. The excluded set need not have nonzero measure. A condition that forbids a special class of configurations — a symmetric class, a distinguished topology, a BPS or self-dual sector — is physically meaningful even when that class is measure-zero or lower-dimensional, because such classes are often exactly the ones singled out physically. Measure is not the criterion of significance; distinguishability is.

**5.3 Robustness (only if \(C\) has free parameters).** If \(C\) contains free parameters, nonvacuity must hold for generic values, not only at a fine-tuned slice; a constraint nonvacuous only at a tuned parameter value is a fitted artifact. A constraint whose coefficients are fixed by an independent principle, or which has no parameters, is not subject to this test.

**5.4 Independence.** \(C\) must not lie in the ideal generated by the known constraints. If \(C\) is proportional to, or implied by, an existing constraint, it is not new and at best restates known physics.

---

## 6. Conventional baseline

Every candidate is judged against an explicit baseline, and the comparison must be stated.

- **Geometric baseline:** general relativity with the Standard Model, including the ADM Hamiltonian and momentum constraints \(H_\perp=0,\ H_i=0\) and the Gauss law, which are established admissibility conditions that do not fix the state ([Hamiltonian formulation of GR](https://www.degruyterbrill.com/document/doi/10.2478/s11534-010-0072-2/pdf)).
- **String baseline:** a specified consistent background and its low-energy effective description, against which any landscape restriction is measured.

Two questions decide the baseline comparison:

1. Does the baseline solution set lie inside the admissible set? If yes, \(C\) is a restriction that forbids some otherwise-allowed configurations, and it predicts their absence (Section 7). If no, \(C\) excludes established physics and is rejected unless it predicts compensating deviations within observational bounds.
2. Does \(C\) reduce identically to a known constraint? If yes, it is not new; it either restates known physics (consistent but not a bridge) or, if presented as a GV result, is a relabeling and is rejected as a bridge.

---

## 7. Observable consequence

A constraint has physical content only through what it forbids or shifts. Two admissible forms:

**7.1 Exclusion prediction (the cleaner form).** If \(C\) excludes configurations in \(\mathcal{Z}_{\mathrm{known}}\) that are otherwise allowed and in principle observable, then \(C\) predicts that no such configuration will be observed. This is falsifiable: a single observed configuration of the excluded class falsifies \(C\). To count, the candidate must specify the observable class — what measurement would reveal a configuration of the excluded type — and confirm that no already-observed configuration lies in the excluded set.

**7.2 Deviation prediction.** If \(C\) is second-class or otherwise modifies the dynamics or the algebra of observables, it predicts a quantitative deviation from the baseline: a modified relation among observables, a modified constraint propagation, or a shifted spectrum. To count, the candidate must state the observable, the predicted relation or value, the baseline value, the regime where the effect is largest, the magnitude fixed by independent inputs, and the current observational bound the prediction must respect. A deviation whose magnitude is fixed only by fitting to the data it is meant to explain is not a prediction.

**7.3 What does not count.** A constraint with no stated observable, or whose only "prediction" is a restatement of its own definition, or whose magnitude is a free parameter, has no falsifiable content and cannot be counted as physical.

---

## 8. Explicit rejection criteria

A candidate is rejected if any of the following holds. Each maps to a failure of a requirement above.

1. **No map.** No explicit \(\rho\) from GV structure to geometric or string data (fails 4.1).
2. **Admissible set not gauge-invariant.** The vanishing locus (or avoidance set) of \(C\) is not preserved by the existing symmetries, so it does not define a condition on physical states (fails 3.4, 4.2). Covariant transformation of \(C\) itself is permitted; only a non-invariant zero set is rejected.
3. **Wrong topological direction.** The admissible set is taken to be the complement of the intended one, e.g., \(C=\phi_+\phi_-\) used with admissibility at \(C=0\), which excludes exactly the co-present states (fails 3.5, caught by 5.1).
4. **Vacuous.** \(C\) admits every configuration, or excludes only configurations already excluded or already unphysical (fails 5.1, 5.2).
5. **Total.** \(C\) admits no configuration, or excludes all observed configurations (fails 5.1; also contradicts observation).
6. **Fitted.** Free coefficients or free functional form are tuned to reproduce a desired outcome or to match the data they are meant to predict (fails 5.3, 7.2).
7. **Not independent.** \(C\) is literally identical to, or algebraically reducible to, a known constraint with no additional content (fails 5.4); if presented as new, it is a relabeling. Being expressible in the same variables as a known constraint is not by itself disqualifying; the test is whether adjoining \(C\) shrinks the solution set.
8. **Restates known physics.** \(C\) reduces identically to an established constraint with no additional content; consistent, but not a bridge (fails 6, question 2).
9. **Contradicts observation.** \(C\) excludes configurations that are observed, without a compensating deviation within bounds (fails 6, question 1).
10. **Forbidden identification.** The candidate requires identifying \(q\) as a conserved charge, a gauge charge, a chirality, or an energy (violates the standing premise; Section 1 and the user's constraint).
11. **No observable.** No exclusion or deviation with a stated observable, baseline, magnitude, and bound (fails 7).
12. **Category error.** The candidate equates gauge redundancy with ontological sustenance, or derives a constraint from mutual existential dependence alone (violates correction 3).

---

## 9. Template versus derived constraint

The distinction is the difference between a schema and a result, and it must be stated for every candidate.

**A proposed template** is a functional form with unspecified content: for example, \(C=\sum_i\lambda_i\,\mathcal{O}_i[\rho]\) with free coefficients \(\lambda_i\) and unspecified invariant operators \(\mathcal{O}_i\), or a condition \(C[\Phi]=0\) whose functional dependence is not fixed. A template:

- has no predictive content until its form and coefficients are fixed by something other than the data;
- cannot be tested, because different parameter choices give different admissible sets;
- may be useful to display the structure of the problem, but is never a result;
- must be labeled "template" explicitly and must not be reported as a constraint, a derivation, or a prediction.

**A genuinely derived constraint** satisfies all of:

- it follows from explicitly stated premises by an explicit derivation, with every step checkable;
- it contains no coefficient fitted to the data it is meant to explain, and any coefficient is fixed by independent input;
- it passes the nonvacuity test with an exhibited configuration pair (Section 5);
- it passes the baseline comparison, either reducing correctly or predicting a bounded deviation (Section 6);
- it yields a stated observable consequence (Section 7);
- it survives all rejection criteria (Section 8).

Anything between these two — a form suggested by analogy but not derived and not yet tested — must be labeled as a template, not a constraint. The distinction is not cosmetic: it is the difference between a claim that can be falsified and one that cannot.

---

## 10. What the GV premises can and cannot motivate

To keep the derivation honest, the premises delimit what a candidate may claim.

**Available from the premises.** The abstract pair \(Z=\{+q,-q\}\) with \(q\) unidentified; mutual existential dependence; continuous preservation of distinct opposite contributions (Case B). These can motivate a condition of co-presence and a structural analogy to an admissibility condition that does not fix the state. They support the type of the constraint, not its specific form.

**Not available from the premises.** Any identification of \(q\) with a physical charge, energy, chirality, or quantum number; any symmetry principle; any dynamics; any specific geometric or string data. These must be supplied as new, independent input and declared as such. In particular, the premises cannot generate a first-class constraint, because that would require a symmetry the premises do not contain, and they cannot by themselves generate any constraint at all beyond a restatement of co-presence.

**Consequence.** Any viable candidate will be, at minimum, GV premises plus new independent input: a declared map \(\rho\), and either a declared derivation step or a declared new axiom. The honest description of such a candidate is "GV plus an added principle," never "derived from GV alone."

---

## 11. Bottom line

A candidate GV constraint \(C=0\) connects GV to physical geometry or string theory only if it supplies an explicit map from the GV pair structure to geometric or string data, a functional whose admissible set is gauge-invariant, nonvacuous, and correctly oriented, an honest declaration of whether it is derived or axiomatic, and a testable consequence against a stated baseline. A new gauge symmetry is not required; a constraint invariant under the existing symmetries, of second-class or solution-space type, is sufficient and is the correct minimal target.

No such constraint is derived in this memo, and none is proposed with coefficients. What is fixed here is the specification and the tests: the nonvacuity pair test, the baseline comparison, the observable requirement, and the twelve rejection criteria. A form that satisfies the schema but lacks a derivation and a test is a template, not a constraint, and must be labeled as such. The open problem is now precise: exhibit a \(\rho\) and a \(C\) that pass Sections 5 through 8, or show that the GV premises cannot support one without importing an independent principle that does the real work.

No changes were made to either repository.

---

## Sources

- Dirac classification, first-class constraints as redundancies of description: [Error Correction in Lattice QED](https://arxiv.org/pdf/2604.06149v1)
- Dirac conjecture and its status: [arxiv 2201.06558](https://arxiv.org/html/2201.06558)
- Superselection, no superposition of distinct total charge: [Physical Observables and Superselection](https://arxiv.org/html/2611.17051)
- Definite-total-charge sectors from opposite-charge constituents, \(|\tilde q\rangle_A|q-\tilde q\rangle_B\): [superselection and error correction](https://arxiv.org/html/2306.17230)
- Hamiltonian formulation of general relativity and the ADM constraints: [Hamiltonian formulation of GR](https://www.degruyterbrill.com/document/doi/10.2478/s11534-010-0072-2/pdf)
- No global symmetries in quantum gravity: [Harlow–Ooguri, PRL](https://journals.aps.org/prl/abstract/10.1103/PhysRevLett.122.191601)
- Swampland review, no-global-symmetries and completeness: [Swampland review](https://arxiv.org/html/2102.01111)
- Completeness of charge spectra: [Banks–Seiberg](https://arxiv.org/pdf/1011.5120)
- Positivity bounds from unitarity and causality: [Causal EFT, PRD](https://journals.aps.org/prd/abstract/10.1103/PhysRevD.106.105018)
- Cobordism connectivity of the landscape: [Gauge It or Break It](https://arxiv.org/html/2610.31749v1), [Andriot](https://arxiv.org/html/2204.00021)