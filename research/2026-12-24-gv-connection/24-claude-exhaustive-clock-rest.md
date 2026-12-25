# Claude follow-up: exhaustive clock–rest split and relational change

December 24, 2026. Claude response forwarded by Will Shacklett. Preserved as received, with this provenance header added. The described model uses conventional quantum mechanics; calculations are reported by Claude and have not been independently rerun here.

---

**Yes, the full state of R changes.** Your exhaustive R removes the hidden-environment loophole for that conclusion, but not for what any part of R can see.

**Derivation** (standard quantum mechanics)

Take H = H_C + H_R and

**Ψ = √p |−E⟩_C |χ₊⟩_R + √(1−p) |+E⟩_C |χ₋⟩_R,  0 < p < 1**

where H_R χ± = ±E χ± and E ≠ 0. One more assumption is needed: the clock reading state α|−E⟩ + β|+E⟩, evolved by H_C, has both α and β nonzero. Then

**ψ_R(t) ∝ α\*√p e^(−iEt/ħ) χ₊ + β\*√(1−p) e^(iEt/ħ) χ₋**

The χ states are orthogonal and their relative phase varies, so

**|⟨ψ_R(0)|ψ_R(t)⟩|² = 1 − 4w(1−w) sin²(Et/ħ)**

Here w is the normalized weight of the χ₊ term, with 0 < w < 1. The state changes with period πħ/E.

**Global versus local**

Let χ₊ = |+E⟩|e₁⟩ and χ₋ = |−E⟩|e₂⟩, with a system S and a zero-energy environment e.

- **S alone is static**, because orthogonal environment states remove its coherence.
- **e alone is static** too.
- **Their correlations oscillate:** ⟨X_S X_e⟩ = 2√(w(1−w)) cos(2Et/ħ), taking α and β real and positive.

Seeing this takes access to both and a comparison of their records over repeated runs. With a large, uncontrolled environment, that can be practically impossible.

**Where the loophole moves**

- **Exhaustiveness:** "C and R are everything" and "everything is pure" are postulates that an internal observer can't fully verify.
- **Access:** change in R doesn't guarantee change in any observer's subsystem.
- **The split:** moving degrees of freedom between C and R can change the description of the dynamics.

**What GV still doesn't derive**

- Hilbert space and the Born rule.
- The zero-total-energy constraint.
- The C/R split and suitable clock states.
- Purity of the whole.
- Two correlated energy branches. Case B supplies an abstract pair, not these.
- That ψ_R(t) is what GV means by "manifestation."
- A first moment, since this model is periodic.

So the conditional theorem is sound: **these assumptions give a changing R inside a stationary whole.** It is Page–Wootters physics with no new prediction, and it makes a good stopping point for this route.
