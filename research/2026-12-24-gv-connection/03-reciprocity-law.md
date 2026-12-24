# GV reciprocity law: does anything fix the sign of k?

Local working note, 2026-12-24. Nothing on GitHub was changed or written.
Script: `reciprocity_test.py`. Output: `reciprocity_test.out`. ODEs are integrated with fixed-step RK4, step 1e-4 (scipy is not installed). Builds on `/workspace/gv-symmetric-change/REPORT.md`, `/workspace/gv-balance-test/REPORT.md` and `/workspace/gv-formalize/FORMALIZATION.md`.

## 1. Question

The proposed connection law is

    x₁″ = −k (x₁ − x₂)
    x₂″ = +k (x₁ − x₂)

The questions are:
1. How does the pair behave for k > 0, k = 0 and k < 0?
2. Is total momentum conserved, and is either direction favored, for each sign of k?
3. Does anything in the source, the switch-on postulate, symmetry, reciprocity or conservation require k > 0 rather than 0 or < 0?
4. Can the law generate the initial distinction?
5. Does distinctness (x₁ ≠ x₂) plus this law force change?
6. Does any measurable prediction follow?

Standing constraints: the switch-on is a postulate (exactly one first moment; time not assumed discrete or continuous); the eternal source is unchanged; no perturbation, preferred direction, external trigger or irreversible dynamics is imposed; no tuning.

## 2. Assumptions

- **SW (switch-on postulate).** A history has a unique first moment b. Time may be continuous, discrete or dense.
- **S1 (source).** The source is unchanged and carries no moment index. It does not appear in the proposed law.
- **L (proposed law, not derived).** The two equations above, with k a real constant. The law is second order in time, so the initial data are positions and velocities at b.
- **L1 (setting).** x₁ and x₂ are real coordinates of two manifestations on a line, with equal unit "masses". This is the minimal setting in which the user's equations make sense. GV does not specify it.
- **L2 (uniqueness).** The law is linear with constant coefficients, so for given initial data the solution is unique, in continuous time and in the discrete analogue.
- **D (distinctness, optional).** "The two ones must remain distinct" is treated as a possible extra condition, x₁ ≠ x₂. It is not assumed unless stated.

Not assumed: the sign or size of k; that k ≠ 0; any initial distinction or velocity; any preferred direction.

## 3. Derivations

Define the difference d = x₁ − x₂ and the centre X = (x₁ + x₂)/2.

**Difference.**
d″ = x₁″ − x₂″ = −k(x₁ − x₂) − k(x₁ − x₂) = −2k d, so

    d″ + 2k d = 0.

**Centre.**
X″ = (x₁″ + x₂″)/2 = [−k(x₁ − x₂) + k(x₁ − x₂)]/2 = 0, so

    X(t) = X₀ + V₀ t,    V₀ = (v₁(b) + v₂(b))/2.

The centre moves uniformly for every k. The interaction drops out of it entirely.

**Momentum.** With unit masses, P = x₁′ + x₂′ = 2X′, so P′ = 2X″ = 0. Total momentum is conserved for **every** k, including 0 and negative values. Conservation follows from the equal-and-opposite form of the law, not from the sign of k.

**Relative energy.** Multiply d″ = −2k d by d′: d/dt [ ¼ d′² + (k/2) d² ] = 0. So E_rel = ¼ d′² + (k/2) d² is constant for every k. For k < 0 the "potential" (k/2)d² is unbounded below, which allows unbounded separation, but it is still conserved.

**Exact solutions** (t measured from b):

| k | d(t) | Behaviour |
| --- | --- | --- |
| k > 0 | d₀ cos(ωt) + (u₀/ω) sin(ωt), ω = √(2k) | bounded oscillation, period 2π/√(2k) |
| k = 0 | d₀ + u₀ t | uniform relative drift; constant if u₀ = 0 |
| k < 0 | d₀ cosh(γt) + (u₀/γ) sinh(γt), γ = √(−2k) | exponential separation (unless d₀ = −u₀/γ, which decays toward 0) |

Here d₀ = d(b) and u₀ = d′(b).

**Case A: distinct and at rest** (d₀ ≠ 0, u₀ = 0).
- k > 0: d(t) = d₀ cos(√(2k) t). The two approach, meet at t = π/(2√(2k)), pass through each other, separate on the other side, and keep oscillating.
- k = 0: d(t) = d₀. They stay distinct and stationary.
- k < 0: d(t) = d₀ cosh(√(−2k) t). They move apart, faster and faster.

**Case B: identical and at rest** (d₀ = 0, u₀ = 0).
d ≡ 0 solves d″ = −2k d for every k, and by uniqueness (L2) it is the only solution. So d stays 0 for every k. The law cannot create a distinction from none.

**Case C: identical, with symmetric opposite velocities** (d₀ = 0, u₀ ≠ 0). A distinction appears afterwards for every k: d = (u₀/ω) sin(ωt) for k > 0, u₀ t for k = 0, (u₀/γ) sinh(γt) for k < 0. But the distinction is then placed in the initial velocities, which is an initial condition, not something the law produces. The velocities are symmetric (equal and opposite), so this does not pick a direction, but it is still an input.

## 4. Numerical checks (reciprocity_test.out)

Values of k used: +1, +0.5, 0, −0.5, −1. They are representative signs only; nothing is fitted.

**Case A**, x₁ = +1, x₂ = −1, at rest. d at t = 0, 1, 2, 3, 4, 6:

| k | d(0) | d(1) | d(2) | d(3) | d(4) | d(6) |
| --- | --- | --- | --- | --- | --- | --- |
| +1 | 2.00000 | 0.31189 | −1.90273 | −0.90532 | 1.62037 | −1.18039 |
| +0.5 | 2.00000 | 1.08060 | −0.83229 | −1.97998 | −1.30729 | 1.92034 |
| 0 | 2.00000 | 2.00000 | 2.00000 | 2.00000 | 2.00000 | 2.00000 |
| −0.5 | 2.00000 | 3.08616 | 7.52439 | 20.13532 | 54.61647 | 403.43127 |
| −1 | 2.00000 | 4.35637 | 16.97793 | 69.60575 | 286.25026 | 4842.96016 |

The numerics match the exact solutions to between 0 and 8e-10.

**Case B**, x₁ = x₂ = 0.7, at rest: d = 0 at every printed time for all five values of k (max |d| = 0).

**Case C**, x₁ = x₂ = 0, v₁ = +0.5, v₂ = −0.5: d(1) = 0.69846 (k = 1), 0.84147 (k = 0.5), 1.00000 (k = 0), 1.17520 (k = −0.5), 1.36830 (k = −1). The distinction grows out of the initial relative velocity, not out of the law.

**Momentum and centre.** For all cases and all k, max |P − P₀| = 0 and the centre follows X₀ + V₀t exactly (error 0).

**Symmetry.** Swapping the labels (x₁ ↔ x₂, v₁ ↔ v₂) gives d → −d, and the joint reflection (x → −x) gives d → −d, with error 0 in every case. Neither manifestation and neither direction is favoured, for any sign of k.

**Relative energy.** E_rel is constant to within 6.6e-8 or better for every k (case A).

**Time reversal.** Case A, k = +1, run to t = 1.3, past the first crossing at π/(2√2) ≈ 1.11072. With velocities flipped, the reversed run returns to the start [1, 0, −1, 0] and retraces the forward history to 2.5e-13. The law is time-reversible, so no arrow follows.

**Crossings for k > 0.** Case A: sign changes of d occur near t = 1.11, 3.332, 5.553 for k = 1, and near 1.57, 4.712 for k = 0.5, matching π/(2√(2k)) and its odd multiples.

**Discrete time.** A velocity-Verlet analogue, dₙ₊₁ = 2dₙ − dₙ₋₁ − 2k h² dₙ with h = 0.01, gives the same pattern. Distinct and at rest: for k = +1, d goes 2 → 0.31186 → −1.90274 → …; for k = 0 it stays 2; for k = −1 it goes 2 → 4.35632 → 16.97754 → …. Identical and at rest: max |d| = 0 for every k. The conclusions do not depend on continuous time.

## 5. Does anything require k > 0?

No. Checked one by one:

- **Source.** The source does not appear in the law, and "unchanged" constrains the source, not the coupling between manifestations. Nothing about the source distinguishes the signs.
- **Switch-on.** It constrains the order type of the history (a unique first moment). It says nothing about how configurations at different moments are related, so it does not constrain k.
- **Symmetry.** The law is equivariant under label swap and under joint reflection for every k. Symmetry permits all three signs.
- **Reciprocity.** "Responds to their difference, with neither manifestation preferred" fixes the *form*: equal-and-opposite forces depending on d. It does not fix the sign or size of the response. k < 0 is just as reciprocal as k > 0: each pushes the other away equally.
- **Conservation.** Momentum is conserved for every k (section 3), and so is E_rel. Conservation does not select a sign.

The most general law that is linear, depends only on positions, is translation-invariant, conserves momentum, and treats the two manifestations symmetrically is exactly x₁″ = −k(x₁ − x₂), x₂″ = +k(x₁ − x₂), with k free. Those requirements fix the form and leave k arbitrary.

**Sign of k is a free parameter.** Choosing k > 0 would be choosing attraction, which is an input, not a result.

One observation, stated without using it to choose: if distinctness D is imposed at every moment, then case A with k > 0 violates it, because the pair meets at t = π/(2√(2k)). For k ≤ 0, case A stays distinct. This would count *against* k > 0 for distinct starts at rest, not for it. It is not a reason to pick k < 0 either, since D is not an established GV postulate and other initial velocities change the picture.

## 6. Can the law generate the initial distinction?

No. If d(b) = 0 and d′(b) = 0, then d ≡ 0 for every k (case B, exact and numerical, continuous and discrete). The law responds to the difference, so when there is no difference it does nothing. Where the initial distinction comes from remains open.

## 7. Does distinctness plus this law force change?

It depends on k and on the initial velocities.
- At rest, with x₁ ≠ x₂: change occurs if and only if k ≠ 0. For k > 0 the pair oscillates and crosses; for k < 0 it separates; for k = 0 it stays stationary. This is the user's nuance: two distinct manifestations at rest stay put under the free (k = 0) case.
- With relative velocity, change occurs even for k = 0.
- So distinctness plus the law forces change only if k ≠ 0 is assumed, and k ≠ 0 is not derived.
- If distinctness excludes the identical state, it removes the collapsed d = 0 solution, but it does not remove the stationary distinct solution at k = 0.

## 8. Measurable prediction

None follows. The behaviour depends on k, whose sign and size are free, and on initial data d₀ and u₀, which the law does not supply and GV does not fix. There is also no specified map from x₁, x₂ to an observable. Even if k and the initial data were fixed, the law is time-reversible and symmetric, so it gives no arrow or preferred direction.

## 9. Verdict

The proposed reciprocity law is a consistent, symmetric, momentum-conserving connection law, but it does not settle the GV question.
- For k > 0, two manifestations that start distinct and at rest oscillate toward and through each other. For k = 0 they stay where they are. For k < 0 they separate exponentially.
- Total momentum is conserved and neither direction is favoured for every sign of k.
- Nothing in the source, the switch-on, symmetry, reciprocity or conservation requires k > 0. **k is a free parameter.**
- The law cannot generate the initial distinction: identical and at rest stays identical for every k.
- Distinctness forces change only when k ≠ 0, which is not derived. For k = 0, distinct and at rest stays stationary.
- No measurable prediction follows.

## 10. Limitations

- The law is treated as proposed. Its linear, position-only, continuous-time form is the user's minimal candidate, not a derived GV law.
- Nonlinear reciprocal laws (forces given by an odd function of d) were not analysed in detail. For them too, the sign of the response near d = 0 is not fixed by reciprocity.
- The checks are illustrative numerics. The exact statements are analytic (section 3).
- Principles not examined here could still constrain k. This test does not rule that out.
- The origin of the switch and of the initial distinction remain open.