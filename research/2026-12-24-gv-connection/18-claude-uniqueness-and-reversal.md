# Claude follow-up: uniqueness versus reversal symmetry

December 24, 2026. Claude response forwarded by Will Shacklett. Preserved as received, with this provenance header added. Repository review and any calculations described below are reported by Claude; not independently rerun here.

---

**In (A), every state is neutral. In (B), neutrality doesn't follow, either per state or on average.** This also exposes two errors in what I told you last time.

Take states as finite multisets of values, up to carrier renaming, with net N(X). Let σ be an *actual* sign reversal that leaves the source unchanged, and assume the admissibility rule respects it.

**(A) Unique state**

σX is also admissible, so σX = X. Each value occurs as often as its opposite, and N(X) = 0 at every moment where this holds. No probability is needed.

**(B) Several states, set closed under σ**

Let the admissible set be {X, σX}, with X = {+q, +q, −q}.

- Both states satisfy Case B, their nets are +q and −q, and **neither is neutral**.
- Without a measure there is no average. Closure says only that each possible net N has a partner −N.
- A measure needn't be symmetric: weights 0.9 and 0.1 give a mean of +0.8q.
- If you *separately* postulate μ(σS) = μ(S) for every event S, then N and −N have the same distribution. E[N] = 0 follows only if E|N| is finite, and individual states can still be non-neutral.

So my earlier example {+q, −q, +q} doesn't by itself violate covariance, as I claimed. It violates covariance *combined with uniqueness*.

**Relabeling versus reversal**

- **Relabeling** changes the names and the measurement convention together. Nothing observable changes, and it restricts no state.
- **Reversal** changes the state while the measurement convention stays fixed. An odd observable then flips, O(σX) = −O(X).

My question "are the signs just names?" was therefore the wrong one. If they are only names, X and σX are the same state, which can be unique while |N| = q. Neutrality needs σ to be a real transformation, with X and σX counted as different unless their values match under carrier renaming alone. The premises don't yet define a reference that makes that distinction physical.

**What would justify uniqueness?**

Nothing adopted so far does. An eternal, unchanged source can still permit several states, and symmetry doesn't choose among them.

- **A determination postulate:** the source fixes every feature of the manifestation. This is coherent, but it is an assumption.
- **A specified law with a uniqueness proof:** this is the strongest route, provided the law is motivated without reference to neutrality. If no σ-invariant state satisfies it, uniqueness and reversal symmetry can't both hold.
- **Repeated observations:** these could support uniqueness empirically, but they need an observable and comparable preparations, and GV has neither yet.

**My revised recommendation:** don't adopt neutrality or uniqueness yet. First define one odd observable and what fixes its orientation independently of the names + and −. If GV can't supply that, the sign symmetry remains formal and has no physical consequence.
