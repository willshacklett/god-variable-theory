# GV balance-departure test

Local working note, 2026-12-24. Nothing on GitHub was changed or written.
Script: `balance_test.py`. Output: `balance_test.out`. The script uses fixed-step RK4 (step 1e-3) because scipy is not installed on the box.

## 1. Question

Take switch-on as a postulate: a history has exactly one first moment, with time not assumed discrete or continuous. Start from exact balance, with the eternal source unchanged.

Can an independently justified principle make exact balance impossible, or produce a departure from it, without imposing a perturbation, a preferred direction, an external trigger, or irreversible dynamics? Instability alone is not sufficient. The static counterexample is tested explicitly.

## 2. Postulate and assumptions

**Postulate SW (switch-on).** A history is a nonempty set of moments T with an order "no later than", written ≤. SW(H): T has a unique least element b (the first moment): b ≤ m for every m in T, and no other moment has this property.
- This does not say whether T is discrete, continuous, or dense. [0, ∞), ℕ = {0, 1, 2, …} and ℚ≥0 all have a unique least element 0.
- Per the user's correction, SW does not require immediate predecessors, finite step counts back to b, or well-foundedness. ℚ≥0 satisfies SW but is not well-founded, because (0, 1] has no least element.
- The origin of SW is left open, as the user decided.

**Assumptions used.**
- A1. There is a source G. It carries no moment index and does not change: "eternal source unchanged".
- A2. SW holds (postulate).
- A3. Each moment m carries a state of the manifestation, written q(m). "Exact balance" means q(m) = q_bal, with the velocity or rate zero where a rate is defined. The balanced value is written 0.
- A4. The history starts balanced at the first moment: q(b) = 0 (and q'(b) = 0 where defined). This is the starting point the user set.
- A5. Where a law of evolution is used, it is the law already in the user's material (Sandbox 12) or a generic law of the same kind. Any law used is stated where it appears.
- A6. "Balance is an equilibrium" means the law gives zero change at q = 0. This is what "balanced" means for a law: the balanced state is one the law leaves unchanged. A law that does not leave balance unchanged is treated in section 4.2 (symmetry).

**Excluded by the question.** A perturbation or seed, a preferred direction, an external trigger, and irreversible dynamics imposed by hand. Also excluded: tuning, and renaming an assumption as a derivation.

**What would count as success.** A principle P such that (i) P is justified independently of the desired departure, (ii) P does not contain a perturbation, preferred direction, external trigger or imposed irreversibility, and (iii) SW ∧ A1–A4 ∧ P implies that q is not identically balanced, or that no balanced history exists.

## 3. Static counterexample, stated explicitly

**Continuous reading.** T = [0, ∞), ordered by ≤. Least element b = 0, unique. So SW holds. Set q(t) = 0 for all t ≥ 0, and G fixed. Checked on a grid of 500,001 points: max |q| = 0.

**Discrete reading.** T = ℕ = {0, 1, 2, …}. Least element b = 0, unique. SW holds. Set q(n) = 0 for all n, G fixed. Checked for n = 0..999: max |q| = 0.

**Dense reading (neither discrete nor continuous dynamics assumed).** T = ℚ≥0. Least element 0, unique. SW holds. q ≡ 0 on it.

In all three readings:
- SW is satisfied: exactly one first moment.
- The source is unchanged.
- The state is exactly balanced at b and at every later moment.
- No perturbation, direction, trigger or irreversibility is present.

The counterexample satisfies A1–A4 and SW. Whether it also satisfies a law of evolution depends on the law. Under any law for which balance is an equilibrium (A6), it does: section 4 checks this for the Sandbox 12 law and for generic laws.

## 4. Candidate principles

### 4.1 Conservation
Conservation says some quantity is the same at every moment. A constant history conserves every quantity trivially. Example: q'' = −V'(q) with V(q) = −q²/2 + q⁴/4 (balanced point at the top of a double well). E = q'²/2 + V(q). At (q, q') = (0, 0), E = 0 and stays 0. Numerical check: start (0, 0) gives max |q| = 0 on [0, 60]. Start 1e-6 grows to max |q| = 1.414, which shows conservation does not prevent a departure that is already seeded, and does not cause one.
**Result:** fails to exclude exact balance.

### 4.2 Symmetry
If the law is odd, F(−q) = −F(q), then F(0) = 0, so balance is an equilibrium (Sandbox 18). Symmetry protects balance rather than breaking it. A constant added term b breaks the oddness: F(0) = b ≠ 0, so 0 is no longer an equilibrium. Checked: b = 0 gives F(0) = 0; b = 0.01 and 0.1 give F(0) = 0.01 and 0.1. But b is an added input with a chosen size and sign (a preferred direction), and the new equilibrium is itself static. It moves the balance point; it does not create an onset.
**Result:** fails. Symmetry keeps balance; breaking it by hand is an excluded input and gives a static result.

### 4.3 Uniqueness of solutions (ODE/PDE)
Continuous: if q' = F(q) (or a second-order law written as a first-order system), F(0) = 0, and F is locally Lipschitz, then Picard–Lindelöf gives exactly one solution through q(b) = 0. That solution is q(t) = 0 for all t ≥ b. So under uniqueness, exact balance at the first moment implies exact balance forever.
Discrete: if q_{n+1} = f(q_n) and f(0) = 0, then q_0 = 0 implies q_n = 0 for all n by induction.
Note on neutrality: uniqueness is a statement about laws written with a time parameter. It is used here only to show that the static solution is not merely possible but the only solution. If no evolution law is assumed, the static assignment q ≡ 0 is still an admissible assignment, and nothing in SW forbids it.
**Result:** works against departure. It makes the static solution unique, not impossible.

### 4.4 Instability and linearization
Sandbox 12: q'' = sin q (2r cos q − 1). At q = 0 the right side is sin 0 · (…) = 0, so (0, 0) is an equilibrium for every r. Linearization: sin q ≈ q, cos q ≈ 1, so q'' ≈ (2r − 1) q. For r > 1/2 the balance is unstable, with growth rate √(2r − 1).
Numerical check, start (q, q') = (0, 0), [0, 60]: max |q| = 0 for r = 0.5, 1.0 and 2.0, including the unstable cases r = 1 and r = 2.
Seeded starts at r = 1: ±1e-2 first reach |q| = 30° at s = 4.693; ±1e-8 at s = 18.509. The + and − seeds leave at the same time in opposite directions, matching the earlier rerun (4.694 and 18.509; the 0.001 difference is the sampling grid).
Discrete expanding map q_{n+1} = 3q_n + q_n³: start 0 stays 0 for 1000 steps; start 1e-12 reaches |q| ≈ 0.873 after 25 steps.
**Result:** fails, as the user's guardrail says. Instability amplifies a departure that already exists. It does not produce one, and it does not fix a sign.

### 4.5 Non-uniqueness (Norton-dome type law)
If the Lipschitz condition fails, uniqueness can fail. For r'' = √r, both r(t) = 0 and, for any T ≥ 0,
r(t) = 0 for t ≤ T, and r(t) = (t − T)⁴/144 for t > T,
solve the equation with r(0) = r'(0) = 0. Check: for t > T, r'' = (t − T)²/12 = √r; residual at most 2.8e-14 for T = 1, 5, 20. At t = T, r = r' = r'' = 0, matching rest.
So a departure is possible without a seed. But the static solution is still a solution, so departure is not forced. The departure time T is arbitrary and nothing selects it. On a rotationally symmetric dome the direction is also arbitrary. A non-Lipschitz law is itself an added assumption not found in the GV material.
**Result:** fails to force departure. It allows departure, and keeps the static solution.

### 4.6 Quantum or vacuum fluctuations
To use fluctuations one must import: quantum dynamics, a time parameter for that dynamics, a probability interpretation, and a chosen initial state. None of these is part of GV as stated, and the time parameter is part of what the switch is meant to precede. Also, a fluctuation is a departure from exact balance by definition, so using it as the principle puts in the perturbation the question excludes.
Symmetry still applies. Illustration: an inverted oscillator i ∂ψ/∂t = −½ ψ'' − ½ x² ψ, with a Gaussian centred at 0 (split-step Fourier). The variance grows from 1.000 at t = 0 to 2.726 at t = 1 and 126.4 at t = 3, while ⟨x⟩ stays 0 (within 4e-12). The spread grows, but no sign is chosen.
In quantum theory the exactly balanced classical state is usually not a permitted state to begin with (uncertainty). That replaces the starting assumption rather than deriving a departure from it, and it presupposes the quantum framework.
**Result:** fails as an independently justified principle. It imports physics, time and probability, and amounts to a seeded departure.

### 4.7 Relational / constraint structure
User's test: S = {0}, M = {1}, S × M = {(0,1)}. Binary relations: ∅ and {(0,1)}. If connectedness is required, one relation remains. No distinctions are generated.
**Result:** fails; already established.

### 4.8 Many-to-one information loss
Case 1: A → (A, M), B → (B, M): outputs distinct, recoverable. Case 2: A → (S, M), B → (S, M): outputs identical, not recoverable. Checked.
Both are maps between states. A map says which outputs correspond to which inputs. It does not say that any state changes from one moment to another. A non-invertible map can hold, unchanged, across a whole history that is exactly balanced. Recoverability is also not the same as change: a reversible history can be static, and a non-invertible relation can be static.
**Result:** fails. It bears on reversibility, not on whether balance is departed from.

### 4.9 Shared source and shared constraints
Two manifestations linked only to the same source, 1 ↔ 0 ↔ 1, with no direct link, form a static allowed configuration unless an extra rule forbids it.
Shared constraint x₁ + x₂ = C: with C = 0, x₁ = x₂ = 0 satisfies it. A constraint restricts which configurations are allowed. It does not contain a rate, so fixed values that satisfy it stay fixed.
**Result:** fails. Gives interdependence at most.

### 4.10 Grounding and dependence
From the earlier formalization (R5): grounding rules out cyclic dependence, not a history without a first moment, and it constrains dependence rather than the state value. A dependence structure can be fully grounded while every moment carries the same balanced state. Nothing in "every moment depends on G" refers to q being nonzero.
**Result:** fails.

### 4.11 Well-foundedness
Well-foundedness is a condition on the order of moments. By the user's correction it is stronger than SW for dense or continuous orders, so it is not part of the postulate here. Even if added, it constrains order only. T = [0, ∞) or ℕ with q ≡ 0 is compatible with any order condition that T itself meets.
**Result:** fails.

### 4.12 The switch-on postulate itself
SW fixes that there is a first moment. It says nothing about the state at or after that moment. The static counterexample in section 3 satisfies SW in all three readings. So SW alone does not exclude balance. If one adds "the first moment is unbalanced" to SW, that is a perturbation or an initial condition put in by hand, which the question excludes, and it would be the conclusion assumed.
**Result:** fails.

### 4.13 "The source powers the manifestation"
If "powers" means the source influences the manifestation, this can be read as a dependence relation (4.10), which is compatible with constant states. If "powers" means a transfer that changes the manifestation, it already contains change and a from-to direction, which is what is to be explained.
**Result:** fails unless given a meaning that does not already include change or direction. No such meaning is stated in the material.

## 5. Summary table

| Candidate | Excludes exact balance? | Why |
| --- | --- | --- |
| Conservation | No | Constant histories conserve trivially |
| Symmetry | No | Odd laws keep F(0) = 0; a constant term is an added directed input and is static |
| Uniqueness of solutions | No, opposite | With balance an equilibrium, q ≡ 0 is the unique solution from exact balance |
| Instability / linearization | No | Amplifies an existing seed only; exact zero stays zero (Sandbox 12, r = 1, 2) |
| Non-uniqueness (Norton dome) | No | Allows departure at arbitrary T, but r = 0 remains a solution |
| Quantum / vacuum fluctuations | No | Imports quantum dynamics, time, probability, initial state; a fluctuation is a seeded departure; symmetric spread gives no sign |
| Relational structure | No | One connected relation between fixed endpoints |
| Many-to-one loss | No | Property of a map, not an onset; can hold statically |
| Shared source / constraints | No | Fixed values satisfying the constraint stay fixed |
| Grounding / dependence | No | Constrains dependence, not state values |
| Well-foundedness | No | Constrains order of moments, not state values; stronger than SW on dense orders |
| SW itself | No | Static counterexample satisfies SW |
| "Source powers" | No | Either dependence (static allowed) or change assumed |

## 6. Logical result

Let a law L be such that balance is an equilibrium (A6), and let the initial data at b be exactly balanced (A4).

1. The constant assignment q ≡ 0 satisfies the law, the initial data, A1 and SW, in the continuous, discrete and dense readings.
2. If L is deterministic in the usual sense (Lipschitz ODE, or a discrete update function), q ≡ 0 is the only solution.
3. If L is not deterministic (non-Lipschitz), departing solutions may also exist, but q ≡ 0 remains a solution.
4. A principle that excludes q ≡ 0 must therefore either make balance not an equilibrium, or change the initial data at b, or add a term that drives the state. Each of these is a perturbation, a directed input, a trigger, or an assumption of change, unless it is derived from something else. None of the candidates examined supplies that derivation.
5. Instability changes only the growth of deviations around balance. It does not change statement 1 or 2.

This is a result about the candidates examined and about laws for which balance is an equilibrium. It is not a proof that no principle could ever work. It shows that any successful principle must do one of the things in statement 4, and must justify it independently.

## 7. Verdict

The static solution still holds. With switch-on as a postulate, exact balance at the first moment, and the source unchanged, none of the candidate principles examined makes exact balance impossible or produces a departure without imposing a perturbation, a preferred direction, an external trigger, or change by assumption. Under deterministic laws with balance as an equilibrium, the exactly balanced history is the unique solution.

## 8. Prediction status

No measurable prediction follows. The static solution is allowed, and where uniqueness holds it is the only solution, so nothing derived here requires a departure, a sign, a size, a time, or a pattern that could be compared with observation. A prediction would need a principle that excludes balance and fixes at least one of those quantities in advance.

## 9. Scope and limits

- The test covers the candidates listed. Other principles were not ruled out in general.
- Numerical checks use RK4 with step 1e-3 and finite grids. The exact statements (equilibrium at zero, uniqueness, induction, the dome solutions) are analytic; the numerics illustrate them.
- The quantum illustration is a symmetric toy model, used only to show that spread does not select a sign.
- The origin of the switch remains open, as the user decided.