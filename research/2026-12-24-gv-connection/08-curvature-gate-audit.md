# Does the GV curvature gate C(R) predict anything different from GR, without tuning?

Date: 2026-12-24. Read-only analysis. Nothing was written, pushed or opened on GitHub.

## Sources

| File | Commit | Date |
|---|---|---|
| Constraint-Field-Theory `theory/gv_constraint_activation_in_gravity.md` | 609349f | 2026-02-28 |
| gv-field-equations `cosmology/gated_fr_growth.md` (companion, "v2") | 8664795 | 2026-02-28 |
| Constraint-Field-Theory `theory/04_predictions.md`, `05_falsification.md`, `02_axioms.md`, `06_cft_to_gv.md` | 609349f | 2026-02-28 |

`git ls-remote` shows both local clones match GitHub `main` HEAD, so no refresh was needed. The nearby cosmology files (`flrw_embedding.md`, `dark_energy.md`, `inflation.md`) treat GV as a scalar field with a potential and do not mention the gate.

## Verdict

**The curvature gate does not predict anything genuinely different from general relativity without tuning.** C(R) is not a law by itself. It is a switch, S = 1 − C, multiplied onto a function g(R) that is only given as an "example". Five parameters (p, R_*, Λ_eff, α, n) are left free. By choosing them, the model can be made exactly GR (no Λ), exactly ΛCDM, GR with a Λ that switches off over cosmic history, or a generic dark-energy f(R) model. The documents never derive any of these parameters from GV. Nothing in the gate singles out one value, a size for the deviation, or a signature that belongs to GV rather than to metric f(R) gravity in general.

## 1. What is claimed

The short document defines

    x ≡ R/R_* ,   S(x) ≡ 1/(1 + x^p) ,   C(R) ≡ 1 − S = x^p/(1 + x^p).

C(R) never appears in an action or a field equation on its own. The "GV Constraint Activation Postulate" (§2) says only that the field equations "admit additional curvature operators" that C(R) suppresses. "Admit" and "permitted" describe what is allowed, not what must happen.

The only concrete realization is the example in §3, which the companion §6 writes as a model:

    f(R) = S(R/R_*) g(R) ,   g(R) = −2Λ_eff + α R_* (R/R_*)^n ,

inside the metric f(R) action (companion §1)

    𝒮 = (1/16πG) ∫ d⁴x √(−g) [ R + f(R) ] + 𝒮_m .

So the physical claim is a gated f(R) model, and that model is one member of the standard metric f(R) family. C(R) only enters as the factor S = 1 − C on g(R).

## 2. Free parameters

| Parameter | Role | Fixed by the documents? |
|---|---|---|
| p | steepness of the gate | No. Companion: "p > n (typically p ≥ 6)" |
| R_* | curvature where the gate switches | No. Companion "safe region": "R_* ≲ R_0", with R_0 never defined |
| Λ_eff | size of the constant (dark-energy) term | No |
| α | size of the power-law IR correction | No. Only "α > 0 and \|α\| ≪ 1" |
| n | power of the IR correction | No. Only "n = 2" in the safe region |
| shape of S, form of g | functional choices | Called an "example" |

That is **five free continuous parameters** (p, R_*, Λ_eff, α, n), plus the choice of functional form. For comparison, ΛCDM needs one dark-energy parameter, Λ.

Limits that the free parameters allow (all are inside metric f(R)):

- **α = 0, Λ_eff = 0:** f ≡ 0. Exactly GR with no cosmological constant.
- **α = 0, Λ_eff = Λ_obs, R_* → ∞:** S → 1 at every curvature that has been observed, so f → −2Λ_obs. This is ΛCDM.
- **α = 0, R_* → 0:** S → 0 at every R > 0, so f → 0. GR without Λ.
- **α = 0, R_* ~ R_0:** a Λ that switches off as R grows. This is a departure from ΛCDM, but it comes from choosing R_*.
- **α ≠ 0:** adds an R^n term at low curvature. This is generic f(R) / dark-energy freedom.

Because the size and location of any deviation depend on parameters that nothing fixes, **there is no parameter-free prediction.**

## 3. Equations used

The derivatives in companion §7 were checked against finite differences. The largest relative error was 1.3×10⁻⁹ for f_R and 3.6×10⁻⁷ for f_RR.

    S'(x)  = −p x^{p−1}/(1+x^p)²
    S''(x) = −p(p−1) x^{p−2}/(1+x^p)² + 2p² x^{2p−2}/(1+x^p)³
    f_R  = S'(x)/R_* · g + S(x) α n x^{n−1}
    f_RR = S''(x)/R_*² · g + 2 S'(x)/R_* · α n x^{n−1} + S(x)/R_* · α n(n−1) x^{n−2}
    g(x) = −2Λ_eff + α R_* x^n

For the background, I used the standard 00 field equation of metric f(R) with Lagrangian R + f:

    −3F(Ḣ + H²) + R/2 + f/2 + 3H Ḟ = 8πG ρ ,   F = 1 + f_R ,   R = 6(Ḣ + 2H²).

**Documentation error:** the companion's field equation (§1) writes "+½(f − R f_R) g_{μν}". The standard form is "+½(R f_R − f) g_{μν}". Its trace equation, "3□F + FR − 2f = 8πG T", does not match the standard trace "3□F + FR − 2(R + f) = 8πG T" either, and it does not follow from its own field equation. I used the standard equations. The companion's scalaron-mass and μ, Σ formulas match the usual f(R) literature.

**Background test.** I put the ΛCDM history into the 00 equation and computed the residual divided by 3H². A residual of 0 means the ΛCDM expansion history solves the gated model. As a check, constant f = −2Λ_obs gives residuals at the 10⁻¹⁶ level.

Values used, all standard cosmology and none fitted: Planck 2018 Ω_m = 0.315, flat, so Ω_Λ = 0.685. Ω_r ≈ 9.2×10⁻⁵, used only for H at z > 30. Λ_eff was set equal to the observed Λ only as a reference point, because the documents give no value. R_0 is the GR+Λ Ricci scalar today, R_0 = 9.165 H_0². Local densities are order-of-magnitude reference values: Milky Way disk ~0.1 M_sun/pc³, giving R ~ 1.3×10⁵ R_0, and the Sun's mean density, giving R ~ 3×10²⁸ R_0.

## 4. Calculation results

Background residual of the gated model on the ΛCDM history (α = 0, p = 6, Λ_eff = Λ_obs unless noted):

| R_*/R_0 | z=0 | z=0.5 | z=1 | z=2 | z=1100 | Reading |
|---|---|---|---|---|---|---|
| 10⁻³ | +0.685 | +0.392 | +0.214 | +0.075 | +1.2×10⁻⁹ | same as GR with no Λ |
| 1 (suggested "safe" R_* ≲ R_0) | +0.196 | +1.626 | +0.740 | +0.079 | +1.2×10⁻⁹ | ΛCDM history fails, order-1 |
| 1, Λ_eff retuned to 2Λ_obs | −0.294 | +2.861 | +1.266 | +0.084 | +1.2×10⁻⁹ | retuning Λ_eff does not fix it |
| 1, α = 0.01, n = 2 | +0.217 | +1.621 | +0.725 | +0.079 | +1.2×10⁻⁹ | small α barely changes it |
| 10 | −4.9×10⁻⁶ | | −2.8×10⁻⁴ | | | close to ΛCDM |
| 100 | −4.9×10⁻¹² | | −2.8×10⁻¹⁰ | | | ΛCDM |
| ≥ 10⁴ | ~10⁻¹⁶ | | ~10⁻¹⁶ | | ~10⁻¹⁶ | indistinguishable from ΛCDM |

At R_* = R_0 and z = 0, the gate gives S = 0.5 and f_R = +0.673. That is not a small correction.

Health condition f_RR > 0 (companion §9 says the safe region "ensures no tachyon"):

| p | α | R_*/R_0 | Where f_RR < 0 (in R/R_0) |
|---|---|---|---|
| 6 | 0.01 | 1 | 0.942 to 9.70 |
| 6 | 0.1 | 1 | 0.908 to 3.07 |
| 8 | 0.01 | 1 | 0.967 to 8.77 |
| 6 | 0.01 | 0.1 | 0.0945 to 3.07 |
| 6 | 0 | 1 | 0.9455 upward (negative at all higher R, though tiny) |

So for every "safe region" example I tested, **f_RR is negative across a band that includes today's cosmological curvature and the background up to about z ≈ 2.** At low curvature, f_RR(0)·R_* = 2α > 0 for n = 2, which matches companion §8. At galactic and solar-system curvature, f_RR is positive but extremely small when α > 0, for example +4×10⁻³² R_0⁻¹ in the galaxy for p = 6, α = 0.01.

I did not solve the modified background for H(z) and did not compute growth (μ, Σ, fσ₈). The background test only shows whether the ΛCDM history satisfies the gated equations.

## 5. Regime by regime

| Regime | What the written model does | Forced, allowed, or GR? |
|---|---|---|
| Solar system (R ~ 10²⁸ R_0) | For R_* near cosmic values and p > n, \|f_R\| ~ 10⁻³⁰ or smaller, so GR is recovered | **Reduces to GR** (by design). If R_* were chosen near local curvatures, this would change, but nothing fixes R_*. |
| Galaxies (R ~ 10⁵ R_0) | Same suppression, \|f_R\| tiny | **Reduces to GR** for R_* near cosmic values |
| Expansion history | Depends entirely on R_*, Λ_eff, α. It can be ΛCDM (R_* ≫ R(z≈1100)), GR without Λ (R_* → 0), or order-1 different (R_* ~ R_0) | **Allows** a difference. Does not force one. |
| Growth / lensing (μ, Σ) | Set by the scalaron mass ~ 1/(3f_RR), which depends on α, p, n, R_*. The checklist requires μ ≈ Σ ≈ 1 | **Allows** a difference. The checklist asks for none. |
| Health | In the suggested safe region, f_RR < 0 near today's curvature | The companion's own stability claim fails for the examples tested |

## 6. Is any difference distinctive of GV?

No. Every departure the model can produce is a property of a chosen f(R) function: a curvature-dependent effective Λ, a scalaron, and possible changes to growth. These are the same things studied in standard dark-energy f(R) models, such as Hu–Sawicki and Starobinsky, which also recover GR at high curvature and can differ at low curvature. The gate is written in terms of the Ricci scalar R, which is standard GR curvature. The GV premises adopted in the Dec 24 archive (source, switch-on, sustenance, connection) are not used to derive C(R), p, R_*, or g. The GV language in §5 ("constraint-locked phase") is an interpretation placed on top of f(R).

The CFT `04_predictions.md` and `05_falsification.md` do not mention gravity, curvature, or C(R). They list generic signatures (saturation, coupling, boundary stability, compression, cross-domain transfer) with no quantitative link to the gate, so they add no prediction here.

## 7. Falsification

The checklist (§4) lists conditions for the model to *remain viable*: F > 0, f_RR > 0, H(z) close to ΛCDM, μ ≈ Σ ≈ 1, and |f_R| ≪ 1 at R ≫ R_*. These are requirements to agree with GR/ΛCDM. They are not predictions of a difference, and GR/ΛCDM passes all of them.

- **If the parameters stay free:** no observation can falsify the claim as written. If data match GR/ΛCDM, choose R_* large (or α = 0 with R_* large). If data show a low-curvature deviation, choose parameters that produce it. Either way the outcome is absorbed.
- **Only if p, R_*, Λ_eff, α, n and the form of g are fixed in advance,** from something other than the data, does the model make a definite prediction that could be tested against GR/ΛCDM.
- With the companion's suggested settings (R_* ≲ R_0, p ≥ 6, n = 2, small α > 0), the model fails its own checklist. It misses ΛCDM at the background level by order 1 and has f_RR < 0 near today's curvature. So those settings are disfavored by the model's own criteria. That rules out those parameter choices, not GV, and the documents do not commit to them.

## 8. What would change the verdict

A GV-derived rule that fixes R_* (for example, as a specific multiple of a curvature scale), p, n and α, and the form of g, stated before looking at data. The resulting f(R) would then need to differ from ΛCDM in a way that current data can test, and differ from existing f(R) dark-energy models in a way that identifies it as GV.

## Files

- `/workspace/gv-curvature-gate/REPORT.md` (this report)
- `check.py`, `check2.py`, `check4.py`, `check6.py`: the scripts used. `check3.py` used a wrong rearrangement of the 00 equation and was replaced by `check4.py`. Its numbers are not used.