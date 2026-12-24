# GV symmetric-change test

Local working note, 2026-12-24. Nothing on GitHub was changed or written.
Script: `symmetric_change.py`. Output: `symmetric_change.out`. ODEs use fixed-step RK4 with step 1e-3. Builds on `/workspace/gv-balance-test/REPORT.md` and `/workspace/gv-formalize/FORMALIZATION.md`.

## 1. Question

The previous test defined exact balance as an equilibrium (its assumption A6). Under that definition a static solution follows by construction. This test drops A6.

Define balance only as a **symmetric initial configuration**, which need not be an equilibrium. Then ask: can symmetry persist while the configuration changes in a measurable way, without selecting a preferred direction?

Standing constraints: switch-on is a postulate (exactly one first moment, time not assumed discrete or continuous); the eternal source is unchanged; no perturbation, preferred direction, external trigger or irreversible dynamics is imposed; instability alone is not sufficient; no tuning; the origin of the switch stays open.

## 2. Assumptions

- **SW (switch-on postulate).** A history has a unique first moment b. Nothing is assumed about whether time is discrete, continuous or dense.
- **S1 (source).** The source G carries no moment index and does not change.
- **S2 (configuration).** Each moment carries a configuration C(m) of the manifestation. A configuration may be a single value, a pair, a set of points, or a distribution.
- **S3 (symmetry).** A symmetry is a transformation σ of configurations with σ ≠ identity and σ applied twice giving the identity (for example reflection q → −q, or swapping two labels). A configuration is **symmetric** if σ(C) = C. For a set or distribution this means σ maps it onto itself as a whole, not that each part is fixed.
- **S4 (balance, redefined).** "Balanced at the first moment" means C(b) is symmetric. It does **not** mean C(b) is an equilibrium. This replaces A6.
- **S5 (law, where used).** Statements about change need a law of evolution. Where a law is used it is stated explicitly, and it is assumed **equivariant**: it commutes with σ, so it treats a configuration and its mirror image the same way. A law that is not equivariant already contains a preferred direction.
- **S6 (uniqueness, where used).** Where stated, the law has unique solutions for given initial data (Lipschitz ODE, or a discrete update function).

Not assumed: that any symmetric configuration is an equilibrium; that time is discrete or continuous; any perturbation, preferred direction, trigger or irreversibility.

## 3. Logical results

**R1. Symmetry is preserved by an equivariant law (when solutions are unique).**
If C(t) solves the law and σ(C(b)) = C(b), then σ(C(t)) is also a solution (equivariance), with the same initial data. By uniqueness σ(C(t)) = C(t) for all t. So a symmetric initial configuration stays symmetric.
This says nothing about whether C(t) is constant. *Symmetry preserved does not mean static.*

**R2. Whether a symmetric configuration is an equilibrium depends on what the symmetry fixes.**
- If the symmetry fixes only one configuration, as parity q → −q does for a single signed scalar (only q = 0 is fixed), then for an equivariant (odd) first-order law F(−q) = −F(q), so F(0) = −F(0), hence F(0) = 0. The only symmetric configuration is an equilibrium. The old A6 case returns.
- If the symmetry fixes a whole set of configurations, symmetric configurations need not be equilibria. A mirror pair {+a, −a} is symmetric as a set for every a, but only a = 0 is fixed pointwise. A swap-symmetric pair (x, y) with x = y is symmetric for every common value.

**R3. Symmetric non-equilibrium configurations can change while staying symmetric.** Shown by examples in section 4.

**R4. The change requires inputs beyond symmetry.** In every example the change comes from at least one of:
- an evolution law with a time or step parameter (the law supplies the dynamics);
- an initial configuration that is symmetric but not stationary (for example a ≠ 0 at rest under a repulsive law);
- initial rates that are symmetric but nonzero (for example equal outward velocities).
SW, S1 and symmetry alone contain no rate of change.

**R5. A static symmetric solution still exists in every example.** The configuration fixed by the symmetry itself (a = 0, or the zero state) is symmetric, and for equivariant laws it is an equilibrium (R2, or direct check). So symmetric change is *allowed* alongside a static symmetric solution. Nothing in SW, S1, symmetry or the laws examined excludes the static one or forces the changing one.

**R6. No preferred direction and no arrow follow.**
- Spatial/sign direction: by R1 the configuration and its mirror image evolve identically as sets, so neither side is selected.
- Temporal direction: the laws in the examples are time-reversible. The time reverse of a symmetric expanding history is a symmetric contracting history, also a solution. Symmetric change can also be periodic (oscillation). Preserving symmetry does not pick expansion over contraction, or a one-way change.

## 4. Examples and numerical checks

### 4.1 Single signed scalar (section 1 of output)
Parity P: q → −q fixes only 0. For F(q) = −q + q³ and F(q) = sin q (2 cos q − 1): F(0) = 0.
So if the manifestation is one signed scalar, "symmetric" means q = 0, which is an equilibrium. The user's distinction opens a new avenue only when a configuration can be symmetric without being fixed pointwise, as in 4.2–4.6.

### 4.2 Mirror pair {+a, −a}, at rest, a = 1 (section 2)
Equations: x₁″ = f(x₁), x₂″ = f(x₂), with f odd so the law is equivariant under reflection.

| Law | Separation at t = 0, 1, 2, 3 | Mean | Mirror error |
| --- | --- | --- | --- |
| Inverted oscillator, x″ = +x | 2.00000, 3.08616, 7.52439, 20.13532 | 0 | 0 |
| Harmonic oscillator, x″ = −x | 2.00000, 1.08060, 0.83229, 1.97998 | 0 | 0 |
| Free, x″ = 0 | 2.00000 throughout | 0 | 0 |

Exact solutions: x(t) = a cosh t (inverted), x(t) = a cos t (harmonic). In all three, the label-swapped start (−a, +a) gives the same unordered pair at every t (difference 0).
- Inverted: the pair separates. Symmetric and changing.
- Harmonic: the pair oscillates and crosses; the separation ranges from 0.00041 to 2. Symmetric and changing, not monotone.
- Free: the same symmetric non-central configuration stays put. So a symmetric configuration that is not the centre is **not automatically** a non-equilibrium. Whether it changes depends on the law.

**Static symmetric counterexample:** a = 0 gives max |x| = 0 over [0, 3] in all three laws. It is symmetric, satisfies SW, leaves the source unchanged, and is static.

### 4.3 Expansion versus contraction (section 3)
Inverted oscillator, a = 1. Expanding: separation 2 → 20.13532 over [0, 3]. Contracting: start at separation 20.13532 with inward speeds, arriving at separation 2 at rest. The reversed expanding history matches the contracting one to 2.4e-13. Both are mirror-symmetric at every moment. The law does not choose between them.

### 4.4 Symmetric distribution, variance grows, mean fixed at 0 (section 4)
400 points placed symmetrically (x and −x), inverted-oscillator dynamics, at rest initially. Mean stays 0 (printed +0.00e+00) and the parity error is 0, while the variance grows: 0.45717, 0.58131, 1.08857, 2.52990, 6.47084 at t = 0, 0.5, 1, 1.5, 2.
Free dynamics with symmetric outward velocities v = x₀: variance 0.45717 → 4.11453 over [0, 2], mean 0. Here the change is in the initial velocities, which are symmetric but not zero.

### 4.5 Unsigned radial scalar (section 5)
s = |x|, with s″ = s. s(0) = 1, s′(0) = 0 gives s(3) = 10.06766. s(0) = 0 stays 0. The magnitude can change while reflection symmetry holds, but s = 0 is still static. Also, describing the state by s alone discards the sign, so it records symmetry by construction.

### 4.6 First-order laws on a swap-symmetric set (section 6)
State (x, y), swap symmetry. Symmetric states are x = y = c.
- x′ = x, y′ = y: equivariant. Start (1, 1) ends at (7.38906, 7.38906) = (e², e²), swap error 0. Start (0, 0) stays 0. Symmetric change allowed, static symmetric solution kept.
- x′ = 1, y′ = 1: equivariant under swap, and (0, 0) moves to (2, 2). But it is not equivariant under the joint sign flip (x, y) → (−x, −y): the drift +1 picks + over −. It is a preferred direction built into the law, which the constraints exclude. A constant drift also has no symmetric static solution, so it assumes change rather than deriving it.

### 4.7 Discrete time (section 7)
Recurrence xₙ₊₁ = 2.5 xₙ − xₙ₋₁, pair started at rest. a = 0: (0, 0) throughout. a = 1: (1, −1), (1.5, −1.5), (2.75, −2.75), (5.375, −5.375), (10.6875, −10.6875), (21.34375, −21.34375). Same pattern as the continuous case, so the conclusion does not depend on continuous time.

### 4.8 Periodic symmetric change (section 8)
Harmonic pair over [0, 2π]: separation ranges from 0.00041 to 2 and returns to its start (difference 3.4e-8). Symmetric change need not be one-way.

## 5. Answers to the separated questions

1. **Can a symmetric configuration fail to be an equilibrium, so the law drives change?** Yes, when the symmetry fixes a set of configurations rather than a single one (mirror pair, distribution, swap-symmetric pair). For one signed scalar under an odd law, no: symmetry forces q = 0, an equilibrium.
2. **Can it change while remaining symmetric?** Yes. Mirror pair under the inverted oscillator, symmetric distribution with growing variance, radial scalar, swap-symmetric pair under x′ = x. The mirror error stays 0 in the checks.
3. **What does the change require?** An evolution law with a time or step parameter, plus an initial configuration or initial rates that are symmetric but not stationary. None of these is supplied by SW, the unchanged source, or symmetry. Where they enter, change is part of the input.
4. **Does it produce an arrow or a departure from symmetry?** No. Symmetry is preserved. No side is selected. The laws are time-reversible, contraction is as valid as expansion, and the change can be periodic.
5. **Is the change forced or only allowed?** Only allowed. Every example also has a static symmetric solution (a = 0). Nothing examined rules it out.
6. **Is it measurable?** A changing separation or variance would be measurable *if* it occurred and *if* a mapping to an observation were given. But occurrence is not forced, and the rate, initial scale a, and law are not fixed by GV. So no measurable prediction follows.

## 6. Circularity risks

- **Change in the law.** Using any evolution law assumes that configurations are related across moments by a dynamical rule. The law supplies the "drive" in "the law itself drives change".
- **Change in the initial data.** Choosing a ≠ 0, or nonzero symmetric velocities, chooses a non-stationary start. It does not choose a direction, so it is not a preferred-direction input, but it is a choice of initial condition that GV does not fix. If "symmetric initial configuration" is read as including a ≠ 0 without justification, the changing case is selected by that reading.
- **Direction in the law.** A drift such as x′ = 1 makes even the centre move, but it breaks sign-flip equivariance and builds in both change and direction.
- **Symmetry by description.** Using an unsigned quantity such as s = |x| makes the state symmetric by definition and removes any question of sign.

## 7. Verdict

Yes, with limits. Symmetry can persist while a configuration changes, without selecting a preferred direction. This happens when a configuration is symmetric as a whole but is not an equilibrium, for example a mirror pair that separates, or a symmetric distribution whose variance grows with its mean fixed at zero. The user's distinction is therefore correct: keeping symmetry does not require staying static.

But the change is allowed, not forced. In every case checked, a static symmetric configuration (the centre, a = 0) is still a solution, and nothing in the switch-on postulate, the unchanged source, or symmetry rules it out. The change also needs an evolution law and a non-stationary symmetric start or symmetric initial rates, which are inputs. It gives no arrow: the examples are time-reversible, contraction is equally allowed, and the change can oscillate. No measurable prediction follows.

For a single signed scalar under an odd law, the distinction does not help: the only symmetric value is zero, and zero is an equilibrium.

## 8. Limitations

- The examples are standard symmetric toy laws chosen to test the logic. They are not GV dynamics, and GV does not currently specify a law.
- The checks are illustrative numerics (RK4, step 1e-3). The exact statements are analytic: equivariance plus uniqueness preserves symmetry; odd laws give F(0) = 0; the pair solutions are a cosh t and a cos t.
- "Measurable" was assessed without a GV map from configurations to observations, because none is specified.
- Other principles not examined here could still exclude the static symmetric case. This test does not rule that out.
- The origin of the switch remains open.