# GV: what necessarily follows from continuous source sustenance

Local working note, 2026-12-24. Nothing on GitHub was changed or written.
Script: `sustenance_check.py`. Output: `sustenance_check.out` (standard library only).
Builds on `/workspace/gv-necessities/REPORT.md`, `/workspace/gv-formalize/FORMALIZATION.md`, `/workspace/gv-balance-test/REPORT.md`, `/workspace/gv-symmetric-change/REPORT.md` and `/workspace/gv-reciprocity/REPORT.md`.

## 1. Question

User, earlier: "The report is fair, but I think its broadest model leaves out something central to my original GV idea: zero powers one."

Asked whether the manifestation needs the source only to come into existence, or continuously to remain in existence, the user answered:

> "the source sustains the manifestation at every moment of its existence.
>
> Mathematically, manifestation exists ⇒ connection exists. No connection ⇒ no manifestation.
>
> That doesn't mean the source changes or loses energy. It means the manifestation never becomes independent of it.
>
> Let's test what necessarily follows from that."

Standing constraints: the switch-on is a postulate (exactly one first moment; time not assumed discrete or continuous); the source is eternal and unchanged; the origin of creation stays open; no assumptions added to make a result appear; each claimed necessity tested with a counterexample attempt; mathematical necessities kept separate from observable predictions; no tuning.

The phrase "zero powers one" was not found in the local GV files, so this note relies on the user's statements above.

## 2. Formalization

**Moments.** A history H has a set of moments T with an order. Nothing is assumed about the order type of T beyond SW.

**Predicates.**
- E(m): the manifestation exists at moment m.
- C(m): the connection between the manifestation and the source exists at moment m.

"Connection" is left undefined beyond that. It is not given a direction, a strength, a dynamics, an energy flow or a causal role.

**Standing postulates.**
- **A1 (source).** The source is eternal and unchanged: it carries no moment index and its state does not vary.
- **A2 (SW, switch-on postulate).** T has exactly one first moment b: a unique least element. Time may be discrete, continuous or dense.
- **A3 (first manifestation).** A first manifestation is present once creation has happened, so E holds at b (and, by the user's wording, at the moments of its existence).

**Adopted condition, sustenance (SU), as the user stated it:**

  SU:  for every m in T,  E(m) ⇒ C(m).

  Equivalently (contrapositive):  for every m in T,  ¬C(m) ⇒ ¬E(m).

  Equivalently (sets):  {m ∈ T : E(m)} ⊆ {m ∈ T : C(m)}.

SU does not say that the connection causes change, transfers energy, selects a direction, is constant, or runs in a dependence direction. Those are tested below as candidates, not built in.

**Contrast condition, origination-only (OO):** E(b) ⇒ C(b), with no requirement at later moments. OO is the other theory the user distinguished ("two very different theories").

**Status of SU.** SU is now stated by the user, so it is an **adopted condition**. Consequences of SU are separated below from SU itself restated.

## 3. Time neutrality

"At every moment of its existence" is a universal quantifier over the moments in T at which E holds. A universal quantifier needs a domain, not a successor relation, a metric or continuity. So "every moment" does not presuppose discrete or continuous time. It ranges over T whatever its order type, as long as SW holds.

Check (section 3 of output), on three order types, each with a unique least element 0:
- discrete ℕ = 0,…,9
- continuous grid [0, 9] with step 0.1
- dense rationals k/3 in [0, 9]

Six histories were evaluated on each. The SU and OO results are identical across the three order types:

| History | SU | OO (first moment) |
| --- | --- | --- |
| H1 connected throughout | holds | holds |
| H2 connection only at the first moment | fails | holds |
| H3 connection drops at t ≥ 5 | fails | holds |
| H4 manifestation ceases at t ≥ 5, connection stays | holds | holds |
| H5 manifestation ceases at t ≥ 5, connection ceases too | holds | holds |
| H6 manifestation absent at first moment, connected when present later | holds | holds |

H2 and H3 are the origination-only histories that SU excludes. H4 and H5 show SU is compatible with the manifestation ceasing: once it no longer exists, SU says nothing about the connection.

## 4. What follows logically

### 4.1 The condition and its equivalents (SU restated)

- **R1.** Whenever the manifestation exists, the connection exists.
- **R2.** Whenever the connection does not exist, the manifestation does not exist.
- **R3.** The moments of the manifestation's existence are among the moments at which the connection exists.

R1–R3 are one proposition. Section 1 of the output checks E ⇒ C and ¬C ⇒ ¬E agree in all four truth rows.

### 4.2 Consequences that go slightly beyond restating SU

- **D1. The connection is present at the first moment.** From A3, E(b). From SU, C(b). This combines SU with the first manifestation being present; it is not new content beyond SU applied at b.
- **D2. The connection is present at every later moment at which the manifestation exists.** From SU applied at those moments.
- **D3. SU = OO + "connection present at every later moment of existence".** Section 2 of the output checks, over all 64 assignments of (E, C) on three moments, that SU holds exactly when the first-moment condition and the later-moment conditions all hold. So the difference between the two theories is exactly the later-moment requirement. This is the precise content the user added by choosing continuous sustenance over origination only.
- **D4. The manifestation's existence depends on the connection's existence, in the counterfactual sense.** ¬C ⇒ ¬E says that if the connection were absent, the manifestation would be absent. This is dependence of existence on *the connection*. Whether it is dependence on *the source* is a separate question (C3 below).
- **D5. If "independent of the source" is defined as "existing without the connection to the source",** then "the manifestation never becomes independent of the source" is SU restated, which matches the user's own gloss.

### 4.3 What SU rules out

SU rules out histories in which the manifestation exists at a moment while its connection to the source does not (B1–B3 in the output: connection only at the first moment, connection dropping while the manifestation continues, no connection at all). That is the exclusion the previous broad reading lacked: the no-link model M0 of the necessities report is now inadmissible, **because SU excludes it by adoption**.

## 5. Candidate necessities and counterexample attempts

Each model below satisfies A1, SW and SU. Dependence directions, distinctness, relation type and energy are specified as part of each model's data; the feature columns are computed from that data by the script (section 4 of output).

| Model | Connection type | Manifestation | Notes |
| --- | --- | --- | --- |
| S1 | one-way dependence, M on S | static | constant connection |
| S2 | mutual dependence (Sandbox 01's M = C rule) | static | |
| S3 | symmetric relation, no dependence either way | static | |
| S4 | mode-of: manifestation is an aspect of the source | static | not distinct |
| S5 | one-way dependence | oscillates 1, 0, −1, 0 | reversible |
| S6 | one-way dependence | static | connection strength 1, 2, 1, 3 |
| S7 | one-way dependence | changing | energy flows source → manifestation; source energy constant |
| S8 | one-way dependence | static | no energy quantity defined |
| S9 | one-way dependence | ceases at t ≥ 2 | connection ends with it |
| S10 | one-way dependence | ceases at t ≥ 2 | connection remains |
| S11 | reverse dependence, S on M | static | |

### C1. A connection exists whenever the manifestation exists
- **Counterexample attempt:** none possible; this is SU.
- **Outcome:** necessary, **as SU restated**. It is now true of every admissible relationship, but by adoption, not derivation.

### C2. The connection is present at the first moment and at every later moment
- **At the first moment and at every later moment of the manifestation's existence:** follows (D1, D2). Again SU applied across the moments.
- **At every moment of the history, including moments after the manifestation has ceased:** **counterexample S9.** The manifestation ceases at t ≥ 2 and the connection ends with it. SU holds, because SU only constrains moments where E holds. S10 shows the connection may also remain.
- **Outcome:** necessary only relative to the moments of the manifestation's existence. Persistence of the manifestation through the whole history is not stated, so "present at every later moment" of the history does not follow.

### C3. The manifestation depends on the source
- **What follows:** the manifestation's existence depends on the *connection's* existence (D4).
- **Counterexample to "depends on the source":** S3, where the connection is a symmetric relation and neither side depends on the other; and S11, where the connection exists but dependence runs from the source to the manifestation. In both, E ⇒ C holds: the manifestation cannot exist without the connection. But nothing in "a connection exists" says which relatum depends on which, or that the relation is dependence at all.
- **Outcome:** not derived from SU alone. It follows if "connection" is read as "dependence of the manifestation on the source", or if "manifestation" is read as "what the source manifests". Either is an added reading. The user's gloss "never becomes independent of it" points toward this reading, but as written the mathematics is E ⇒ C, which concerns the connection.
- **Comparison with the necessities report:** there, dependence of the manifestation on the source was necessary only under a source-priority reading. SU narrows admissibility to connected relationships, but it does not fix the direction, so the same gap remains unless the connection is interpreted.

### C4. The source depends on the manifestation
- **Counterexample:** S1, S3, S4, S5 and others, where the source does not depend on the manifestation.
- **Also compatible:** S2, mutual dependence, which Sandbox 01 lists as a connection rule.
- **Outcome:** not necessary, and not excluded. SU is silent on the source's dependence.

### C5. The source does not depend on the manifestation
- **Counterexample:** S2, mutual dependence. Dependence need not involve change, so it is compatible with an unchanged source.
- **Outcome:** not necessary.

### C6. The connection is unchanged or constant
- **Counterexample:** S6. The connection exists at every moment, so SU holds, while a connection strength takes values 1, 2, 1, 3. SU constrains whether the connection exists, not what it is like.
- **Also:** S9, where the connection ends when the manifestation ceases.
- **Outcome:** not necessary. Only the existence of the connection, while the manifestation exists, is fixed.

### C7. The manifestation is static
- **Counterexample:** S5, an oscillating manifestation with the connection present throughout; and S7.
- **Outcome:** not necessary. Continuous sustenance is compatible with change: something can be sustained and still vary.

### C8. The manifestation changes
- **Counterexample:** S1–S4, S6, S8, S10, S11, all static with the connection present throughout.
- **Outcome:** not necessary. Continuous sustenance is also compatible with stasis. A sustained state need not vary.

### C9. Source and manifestation are distinct
- **Counterexample:** S4, the manifestation as a mode or aspect of the source. A mode is not independent of what it is a mode of, so it fits SU; it is not a separate entity.
- **Outcome:** not necessary unless distinctness is stipulated.
- **Note:** if "connection" is required to hold between two distinct relata, distinctness follows from that requirement, not from SU.

### C10. Conservation, or no energy loss by the source
- **Is "the source does not lose energy" a consequence of SU?** No. SU relates two existence predicates and contains no energy quantity. Energy is not defined in SU.
- **Where it comes from:** the user's sentence "That doesn't mean the source changes or loses energy" is a clarification that guards against misreading sustenance as depletion. "The source does not change" is the standing postulate A1. "Does not lose energy" is either part of A1 (if energy is a property of the source's state) or a separate statement. In neither case is it derived from SU.
- **Counterexamples:** S8, an SU model with no energy quantity at all; S7, an SU model in which energy flows from source to manifestation while the source's energy stays constant (a reservoir picture, as in Sandbox 18's "sustaining energy reservoir is assumed, never derived").
- **Outcome:** conservation and no energy loss are compatible with SU but do not follow from it. Whether sustenance involves any energy transfer is left open; SU neither requires nor forbids it.

### C11. Irreversibility or an arrow
- **Counterexample:** S5, reversible oscillation with the connection present throughout. Section "Time reversal" of the output: S5 satisfies SU forwards and reversed; S9's cessation history reversed becomes an onset partway through, and still satisfies SU.
- **The only asymmetry available** is SW's: reversing a history with a first moment and no last moment gives one with a last moment and no first, which SW excludes. That comes from SW, as in the earlier formalization, not from SU.
- **Outcome:** not necessary from SU.

### C12. A preferred direction
- **Counterexample:** S3, a symmetric connection; S5, symmetric oscillation. Nothing in E ⇒ C marks a direction.
- **Outcome:** not necessary.

### C13. Any measurable property
- **Counterexample:** every SU model above. SU fixes no value, rate, sign, scale or pattern, and gives no map from "connection exists" to a measurement.
- **Outcome:** none follows.

### Summary

| Candidate | Counterexample | Necessary? |
| --- | --- | --- |
| C1 connection whenever manifestation exists | none (it is SU) | Yes, SU restated |
| C2 connection at first and every later moment | S9, for moments after the manifestation ceases | Yes only for moments of the manifestation's existence (SU restated) |
| C3 manifestation depends on the source | S3, S11 | Only if "connection" or "manifestation" is read as dependence |
| C4 source depends on manifestation | S1, S3, S4, … | No |
| C5 source independent of manifestation | S2 | No |
| C6 connection unchanged | S6, S9 | No |
| C7 manifestation static | S5, S7 | No |
| C8 manifestation changes | S1–S4, S6, … | No |
| C9 distinct | S4 | No, unless stipulated |
| C10 conservation / no energy loss | S8 (no energy defined); not derivable from existence predicates | No; separate statement or part of A1 |
| C11 irreversibility or arrow | S5 | No (asymmetry comes only from SW) |
| C12 preferred direction | S3, S5 | No |
| C13 measurable property | all models | No |

## 6. Mathematical necessities versus observable predictions

**Necessary, given the adopted condition:**
- R1–R3: SU and its equivalents.
- D1–D2: the connection is present at the first moment and at every later moment of the manifestation's existence.
- D3: SU differs from origination-only exactly by the later-moment requirement.
- D4: the manifestation's existence depends on the connection's existence.

All of these are SU, or SU combined with A3, written in other forms.

**Not necessary:** dependence direction, constancy of the connection, stasis or change of the manifestation, distinctness, conservation or energy transfer, irreversibility, a preferred direction.

**Observable predictions:** none. "The connection exists whenever the manifestation exists" is structural. It names no quantity that could be measured, and no map from the connection to an observation is given. Nothing here fixes a number, sign, scale or pattern that differs from ordinary models. I have not invented a prediction. A prediction would need at least a specified nature of the connection, a law governing it, and a map to one observable with an ordinary baseline, none of which is given.

## 7. Stipulation check

- SU is an adopted condition. The necessities report found that a link becomes necessary only by stipulation. SU is that stipulation, stated by the user, extended to every moment of the manifestation's existence. So "a connection exists whenever the manifestation exists" is necessary now, but it is the adopted condition, not a discovery.
- The genuine change from the previous result: the no-link model is excluded, and the connection cannot drop out at later moments of existence. That is content the user added.
- Reading SU as dependence of the manifestation on the source would add a further stipulation about the meaning of "connection".

## 8. Verdict

From the sustenance condition E(m) ⇒ C(m), together with the unchanged source and the switch-on postulate, what necessarily follows is the condition itself and its equivalents: the connection exists at the first moment and at every later moment at which the manifestation exists, and the manifestation cannot exist without it. This is the difference from origination-only, stated precisely.

Nothing further follows about dependence direction, constancy of the connection, stasis or change, distinctness, energy, irreversibility or direction. Each has a counterexample that satisfies SU and the standing postulates. The source's not losing energy is a separate statement or part of "unchanged", not a consequence of SU.

**No observable prediction follows.**

## 9. Limitations

- "Connection" is undefined beyond existence. If the user defines it, for example as dependence of the manifestation on the source, C3 could change; that would be an added definition and should be stated as one.
- The models are schematic structures for testing candidates, not proposed GV physics. Dependence directions, distinctness and energy are assigned as model data, and the script computes features from them rather than proving the assignments.
- The candidates are those listed in the task. Others were not enumerated.
- Whether the manifestation persists through the whole history is not stated; C2 is reported both ways.
- The origin of creation stays open, as decided.
- Nothing on GitHub was modified.

## Files

- `REPORT.md` (this note)
- `sustenance_check.py` / `sustenance_check.out`