# GV: sustaining as an invariant maintained by the source

Local working note, 2026-12-24. Nothing on GitHub was changed or written.
Script: `invariant_check.py`. Output: `invariant_check.out` (standard library only).
Builds on `/workspace/gv-sustenance/REPORT.md`, `/workspace/gv-necessities/REPORT.md`, `/workspace/gv-reciprocity/REPORT.md`, `/workspace/gv-symmetric-change/REPORT.md`, `/workspace/gv-balance-test/REPORT.md`, `/workspace/gv-formalize/FORMALIZATION.md`, and the local copies of the GV repos in `/workspace/god-variable-theory` and `/workspace/gv-source`.

## 1. Question

User, verbatim:

> "My view is that sustaining should constrain which physical states are possible, rather than fix the universe in one particular state. Otherwise an unchanged source might imply an unchanging manifestation.
>
> I'd model the source as maintaining an invariant that every physical configuration must satisfy, while the configurations themselves are free to change. Conservation is one possible example, but not necessarily the answer.
>
> Then test whether the proposed invariant yields a prediction beyond what ordinary physics already explains."

Earlier premise, adopted by the user: "I'd explicitly define the connection as dependence of the manifestation upon the source, rather than merely a link. That's a foundational GV premise, not a proven physical mechanism."

Standing constraints: switch-on postulate (exactly one first moment; time not assumed discrete or continuous); source eternal and unchanged, and does not lose energy; continuous sustenance ("zero powers one"); no assumptions added to make a result appear; no tuning; mathematical consequences kept separate from observable predictions; a prediction counts only if it goes beyond ordinary physics; do not repeat existence-predicate tests as the main work.

## 2. Formalization

**Standing postulates and premise.**
- **A1 (source).** The source S is eternal and unchanged: it carries no moment index.
- **A2 (SW).** A history has a set of moments T with exactly one first moment b. T may be discrete, continuous or dense. Checked: ℕ, a [0, 6] grid with step 0.25, and the rationals k/3 in [0, 6] each have exactly one least element, 0 (section 1 of output).
- **A3 (continuous sustenance).** The manifestation exists at every moment of its existence only through its dependence on the source.
- **DEP (dependence premise, adopted).** The connection is the manifestation's dependence on the source, not merely a link.

**The user's invariant proposal (INV), formalized.**
- Q is the set of possible physical configurations. A configuration q may include positions, velocities, fields, and so on; GV does not specify Q.
- An invariant I is a condition on configurations: I(q) is true or false.
- The allowed set is A_I = { q in Q : I(q) }.
- INV: for every moment m in T at which the manifestation exists, its configuration q(m) is in A_I.

**How the source enters.** To express "the source maintains I", the invariant is attached to the source: I = I_S, fixed because S is unchanged. This is a modelling choice for writing the proposal down, and it is the most literal reading. It gives one consequence: because S does not vary, A_I does not vary with the moment. That is compatible with q(m) varying inside A_I.

**Dependence, read through the invariant.** With DEP, the proposal says that the manifestation depends on the source by being confined to A_I. The premise supplies the dependence; the invariant supplies its proposed physical content. Nothing below disputes DEP; it is taken as given.

**What INV does not contain.** INV says which configurations are allowed. It says nothing about which allowed configuration occurs at which moment, how configurations change, or whether they change. Any rule of change is a separate ingredient.

## 3. Does an invariant freeze the configuration? No, unless its allowed set is a singleton

An invariant fixes one state only if A_I has exactly one element. Otherwise many configurations satisfy it.

Toy check on Q = {−6,…,6}² (section 2 of output):

| Invariant | Size of allowed set | Fixes one state? |
| --- | --- | --- |
| trivial (always true) | 169 | no |
| x + y = 3 (conservation-like) | 10 | no |
| x² + y² ≤ 9 (a bound) | 29 | no |
| x = −y (mirror-pair set) | 13 | no |
| (x, y) = (1, 2) (singleton) | 1 | yes |

So the user's concern is answered: "the source is unchanged" does not imply "the manifestation is unchanged" if sustaining means maintaining an invariant whose allowed set has more than one state. The constant-history worry arises only for an invariant that picks out a single configuration.

Physics example (section 6 of output). In a flat dust universe, general relativity imposes the Hamiltonian constraint H² = 8πGρ/3. It holds at every sampled time (maximum deviation 3.6e-15) while the scale factor grows from 1 to 5.82 between t = 0 and t = 3. The constraint restricts which combinations of expansion rate and density are allowed; it does not fix the configuration. This is ordinary physics, used only as an illustration that invariants and change coexist.

## 4. The converse risk: an invariant does not force change

- If q₀ is in A_I, the constant history q(m) = q₀ for every m satisfies INV, A1, SW and DEP. An invariant forbids configurations outside A_I; it does not forbid staying at one allowed configuration.
- Checked for x + y = 3 on all three order types: a constant history satisfies the invariant, and a changing history also satisfies it (section 3 of output).
- Physics example: the GR constraint above is also satisfied by a static empty universe (a constant, ρ = 0), and by a contracting solution.
- So whether the configuration changes depends on a law of evolution (plus initial data), not on the invariant. This matches the earlier result that symmetry permits change but does not require it.

## 5. An invariant does not determine the dynamics

Different laws of change can preserve the same invariant. Two unit masses on a line, state (x₁, v₁, x₂, v₂), initial (1, 0.3, −1, −0.1). Invariant: total momentum P = v₁ + v₂ (section 4 of output).

| Dynamics | max deviation of P | Behaviour of separation d = x₁ − x₂ |
| --- | --- | --- |
| no interaction (k = 0) | 0 | drifts apart, d(6) = 4.40 |
| reciprocity k = +1 | 5.3e-15 | oscillates, d(6) = −0.95 |
| reciprocity k = −1 | 1.8e-13 | runs apart, d(6) = 5528 |
| nonlinear F = d³ − d | 1.1e-15 | d(6) = 0.58 |
| same-direction accelerations (not reciprocal) | P changes by 6.0 | P not conserved |

All four reciprocal-type laws keep P constant while producing different histories. So knowing that P is invariant does not say which law holds, what k is, or what the history does. This is the same freedom found in the reciprocity test: the form fixed k only in combination with linearity and other inputs, and left its sign open.

Energy is likewise conserved for each sign of k and for a nonlinear potential bounded below (section 5 of output): maximum energy drift 1.7e-14 (k = +1), 0 (k = 0), 2.5e-8 (k = −1, potential unbounded below), 3.7e-12 (V = −d²/2 + d⁴/4). Energy conservation does not select the sign of k either.

## 6. Candidate invariants

For each candidate: does it constrain states without fixing one; is it independently motivated or chosen; does ordinary physics already contain it; does it predict something beyond ordinary physics.

| Candidate | Constrains without fixing one state? | Motivation | In ordinary physics? | Beyond ordinary physics? |
| --- | --- | --- | --- | --- |
| Conservation of energy | Yes, when the energy surface has more than one state | Standard; follows from time-translation symmetry (Noether) | Yes | No. Reproduces known conservation |
| Conservation of momentum | Yes | Standard; spatial-translation symmetry | Yes | No |
| Conservation of angular momentum | Yes | Standard; rotational symmetry | Yes | No |
| Conservation of charge and other gauge charges | Yes | Standard | Yes | No |
| Symmetry of the laws (invariance under a transformation) | Yes; constrains the form of laws, not one state | Standard | Yes | No, unless GV names a symmetry ordinary physics lacks |
| Bounds, e.g. potential bounded below | Yes | Earlier clue from the reciprocity report; not derived from GV | Often assumed for stability | No; and it does not force attraction |
| Constraint set A ⊆ U (constraint mathematics, axioms 1–5) | Yes if \|A\| > 1 | GV material, but general: any restriction is a constraint set | Yes; every physical law or constraint defines an allowed set | No. It is a framework, and no specific A is given |
| CFT axioms (constraints exist, structured, propagate, saturate, observable projection) | Qualitative | GV/CFT material | Compatible with ordinary constrained systems | No specific invariant or value |
| Historical scalar Gv = ∫ρ_total dV + α | Depends | Historical; repo marks it unverified and α tuned in simulations | For dust in a comoving volume, ∫ρ dV is constant (checked: 1, 1, 1 at a = 1, 2, 4); for radiation it falls as 1/a (1, 0.5, 0.25) | No. Where constant it is ordinary conservation of comoving mass; where not constant it is not an invariant |
| Runtime invariants in gv-runtime (constraint level non-decreasing, capped at 1.0) | Yes | Software rules for runtime constraint levels | Not physical invariants | No; and they build in monotone growth, which is an arrow |
| GR-type constraints (e.g. Hamiltonian constraint) | Yes | Standard | Yes | No |
| Trivial invariant (everything allowed) | No constraint at all | — | — | No |
| Singleton invariant | Fixes one state | — | — | Contrary to the user's intent; also static |

Notes.
- The repo's own status documents say "No nontrivial cross-system transition invariant has been derived" (docs/THEORY.md, docs/GV_STATUS.md, docs/FALSIFICATION.md). That agrees with this survey.
- Runtime invariants that require the constraint level never to decrease would impose irreversibility, which the standing constraints exclude as an imposed feature.

## 7. Is a specific invariant fixed by GV?

No. The premises fixed so far are: an eternal unchanged source, the switch-on postulate, a first manifestation, continuous sustenance, and dependence of the manifestation on the source. Read as INV, they say that the source maintains some invariant I_S, and that I_S does not change with time. They do not say which condition I_S is.

Every candidate above is either an ordinary invariant of physics, a general framework that names no specific condition, or a historical expression that is not established. Picking one, for example energy conservation, and treating it as the GV invariant would be a choice, not a derivation. I did not pick one.

A further point: if the GV invariant turned out to be one of the ordinary invariants, GV would reproduce ordinary physics rather than add to it. If it were a new invariant, it would have to be specified before it could be tested.

## 8. Mathematical consequences and predictions, separated

**Mathematical consequences of INV plus the standing premises.**
1. Every configuration the manifestation takes, at every moment it exists, lies in A_I.
2. Because the source is unchanged, A_I does not change with the moment.
3. If A_I has more than one element, the invariant does not fix the configuration, so an unchanged source is compatible with a changing manifestation.
4. If A_I is nonempty, a constant history inside A_I satisfies INV, so the invariant does not force change.
5. INV does not determine the law of change: different dynamics can preserve the same invariant.
6. INV does not select a direction, a rate, or an initial configuration.

Consequences 1 and 2 restate the proposal with the unchanged source added. Consequences 3–6 are about what the proposal does not imply.

**Observable predictions.** None follows. INV names no specific I, gives no mapping from I to an observable, and gives no value, sign, scale or pattern. The candidates that are specific are ordinary invariants, so even if one were adopted, it would not go beyond ordinary physics.

## 9. What an invariant would need to count as a GV prediction

1. **Specified in advance.** I, the configuration space Q, and the allowed set A_I stated before looking at the data, with no parameter fitted to the outcome.
2. **Derived from GV.** A reason, from the source, sustenance or dependence premises, why this I and not another. Otherwise it is a chosen invariant.
3. **Different from standard invariants.** Either a condition ordinary physics does not impose, or a restriction on an ordinary invariant that ordinary physics does not make (for example, a specific value of a conserved quantity, or a relation between quantities that standard theory leaves free).
4. **Mapped to an observable.** A stated rule turning I into something measurable, with units, calibration and uncertainty.
5. **Compared with a baseline.** A quantitative comparison against the strongest ordinary model on held-out data, with rejection conditions fixed in advance, as the repo's own operational definition requires.

Until an invariant meets 1–3, there is nothing to map or compare.

## 10. Verdict

The user's distinction is correct: sustaining as an invariant need not freeze the manifestation. If the allowed set has more than one state, configurations can change while the invariant holds and the source stays unchanged. The converse also holds: an invariant does not force change, since a constant history inside the allowed set satisfies it, and an invariant does not determine the dynamics.

GV, as fixed so far, does not specify which invariant the source maintains. The candidate invariants surveyed either belong to ordinary physics (conservation laws, symmetries, bounds, GR-type constraints), are general frameworks with no specific condition (constraint sets, CFT axioms), or are historical and unestablished (the Gv scalar). **No prediction beyond ordinary physics follows.**

## 11. Limitations

- "The source maintains I" was written as I = I_S, with I fixed because the source is unchanged. Other readings of "maintains" are possible, for example a sustaining process, but they would add structure not stated by the user.
- Configurations were treated as states at a moment. Invariants on whole histories (for example, conserved quantities defined along a trajectory) are covered only insofar as they reduce to conditions on states; history-level invariants were not surveyed separately.
- The candidate list comes from the user's messages, earlier reports and the local GV material. Other candidates were not enumerated.
- The numerical checks illustrate analytic facts with standard toy models and ordinary cosmology. They are not proposed GV physics, and nothing was fitted.
- The phrase "zero powers one" is still not found in the local GV files; the user's own statements were used.
- Nothing on GitHub was modified.

## Files

- `REPORT.md` (this note)
- `invariant_check.py` / `invariant_check.out`