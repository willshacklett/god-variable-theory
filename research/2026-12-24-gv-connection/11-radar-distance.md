# GB-17: Can measurable spatial separation emerge from time and causal relations by round-trip signal time?

Local working note, 2026-12-24. Read-only. Nothing was written, pushed or opened on GitHub, and no repository was modified.

User request, verbatim:

> "Grok, run the next GV test: can measurable spatial separation emerge from time and causal relationships between two internal manifestations, without assuming a pre-existing spatial metric?
>
> Treat elapsed round-trip signal time as a candidate operational definition of separation. Use independently measured constants only if explicitly identified as inputs. Determine which spatial properties actually follow, which require additional assumptions, and whether the result differs from conventional radar distance in relativity.
>
> Do not assume dimension, preset geometry, or fit the outcome. If the construction only reproduces ordinary physics, say so. If the premises cannot define the measurement, identify exactly what is missing.
>
> No tuning. Run the test."

Sources read: /workspace/gv-spatial-hypotheses/REPORT.md (GB-16), /workspace/gv-archive-check/07.md (clock-rate underdetermination), /workspace/gv-clocks/REPORT.md.
Check script: checks.py, output checks.out (arithmetic illustrations of the counterexamples, not simulations).

## 1. Verdict

**No. The adopted premises cannot define the measurement, and where the measurement is defined by added assumptions, it reproduces conventional radar distance. It does not differ from it.**

- **From the adopted premises alone, the round-trip measurement is undefined.** The premises do not supply two internal manifestations, signals between them, emission, reflection or return, a causal relation between parts of the manifestation, or a clock that reads elapsed time. Section 3 lists exactly what is missing.
- **Conditioning on two internal manifestations does not close the gap.** Even if two internal manifestations are assumed for the test (they are not derived; GB-16), signals, return, a clock and a conversion from time to length are still missing.
- **With the missing ingredients added, the construction is Bondi radar distance.** If one assumes two worldlines, signals that are the fastest causal influence, immediate reflection, a proper-time clock on the emitting worldline, and the constant c as a conversion input, then d = c·τ/2 is exactly the conventional radar distance. Every one of those ingredients is imported. None comes from GV.
- **No spatial metric follows, even then.** Radar distance is an observer-relative operational number. In general it is not symmetric between the two ends, need not satisfy the triangle inequality, fixes no dimension, and depends on the emitting clock. It also leaves the one-way split of the round trip open.
- **Derived physical consequence:** none about space. The only consequences are the ones already adopted about time and dependence (Section 8).

## 2. Adopted premises used, and nothing else

- **A1 (source, 0).** Eternal, unchanged, loses no energy, not necessarily spatial. 0 and 1 can be distinguishable without being two spatial points.
- **A2 (creation, postulate).** History T = [0, ∞). The first moment is the unique least element t = 0. Continuous time is admissible. Why the source creates is not asked.
- **A3 (first manifestation, 1).** One complete initial state, not necessarily one spatial point. Its physical nature is unspecified.
- **A4 (continuous sustenance).** The manifestation depends on the source at every moment, including t = 0.
- **A5 (connection = dependence).** Dependence of the manifestation on the source. Not an internal spatial relation, and not a stated interaction between parts.
- **A6 (invariant view, candidate).** Sustaining constrains possible configurations without fixing one.

Not adopted: any meaning of 2. "2 is the first spatial relationship within the manifestation" remains a hypothesis.

From GB-16: neither "space emerges after t = 0" nor "spatial relationships exist at t = 0" yields two distinguishable parts, adjacency or measurable distance. From report 07: the premises contain no clock and no rule for clock readings, and several clock-rate laws are compatible with them.

## 3. Can the premises define the measurement?

The candidate definition needs all of the following. The table checks each against A1–A6.

| Ingredient needed | Supplied by adopted premises? | Why |
|---|---|---|
| Two internal manifestations, a and b, persisting so that each has a history | **No** | GB-16: two distinguishable parts do not follow under either spatial hypothesis. A3 gives one complete initial state, not parts. The archive leaves "two manifestations joined" as an unfixed reading of 2. |
| A causal relation between a and b | **No** | The only relation in the premises is dependence of the manifestation on the source. The archive says two manifestations connected to a common source "have an indirect relationship; this does not imply a direct interaction." |
| Signals: something emitted by a, propagating, and received by b | **No** | No premise mentions signals, propagation or interaction. |
| Reflection or return: b sends, or reflects, a signal back to a | **No** | Nothing supplies a response at b. |
| Emission and reception as datable events on a's history | **No** | T orders moments of the history. It does not say that a has events of emitting or receiving. |
| Elapsed time τ between emission and return | **No** | T = [0, ∞) gives an order with a least element. Order alone does not fix durations (counterexample C3). A clock reading is needed, and report 07 found no clock in the premises. |
| A conversion from time to length | **No** | No premise contains a speed or a length unit. |
| Identification of the resulting number as spatial | **No** | No premise distinguishes spatial from non-spatial separation (GB-16, spatiality criterion). |

**Result:** the premises cannot define the measurement. What is missing, exactly:

1. **M1.** Two internal manifestations a and b, each with its own persisting history (worldline).
2. **M2.** Signals between them, and a causal relation carried by those signals, distinct from common dependence on the source.
3. **M3.** Emission at a, reception at b, and a return from b to a (reflection or re-emission).
4. **M4.** A clock on a's history whose reading gives the elapsed time τ between emission and return.
5. **M5.** A conversion constant from time to length, such as c, identified as an input.
6. **M6.** A reason to read the resulting number as a spatial separation rather than a delay of some other kind.

## 4. The conditional construction

For the rest of the test, M1 is **assumed**: two internal manifestations a and b exist and persist. This is a condition of the test, not a derived result. M2–M6 are then examined one at a time.

### 4.1 Signals and causal order

Assume signals exist (M2, M3). The events are: emission e on a, reception and return r on b, reception f on a. The causal order gives e ≺ r ≺ f. This is an order statement. It says f is later than e. It does not give a number.

### 4.2 Elapsed round-trip time τ

Assume a clock on a (M4). Then τ = (reading at f) − (reading at e).

- If τ is read from the label t of T, it is not fixed. Any order-preserving relabelling of T that fixes 0 keeps the least element, the order and the causal order e ≺ f, but changes t(f) − t(e). Check C3, with e at t = 1 and f at t = 3:

| Relabelling of T | Elapsed label difference |
|---|---|
| t | 2.0000 |
| t² | 8.0000 |
| √t | 0.7321 |
| 2t | 4.0000 |
| 3t/(1+t) | 0.7500 |

  So the order structure of the history, including its unique least element, does not define elapsed time. A clock is an extra input.
- Which clock matters. Report 07 found that several clock-reading laws are compatible with the premises. Check C5 applies some of them to the same events:

| Clock reading h | τ | τ/2 |
|---|---|---|
| h(t) = t | 2.000 | 1.000 |
| h(t) = t² | 8.000 | 4.000 |
| h(t) = 2t | 4.000 | 2.000 |
| h(t) = t + 0.1t² | 2.800 | 1.400 |

  The same causal relations give different τ under different admissible clocks. Conventional radar distance uses the emitting observer's **proper time**. Nothing in GV selects proper time, or any other reading.

### 4.3 The conversion d = c·τ/2

- **c is not supplied by the premises.** If c is used, it is an **input**: an independently measured constant, identified as such. It is not derived.
- **Using c imports the conventional conversion.** In ordinary metrology the metre is defined by fixing c, so multiplying a time by c is the standard way to express a light-travel time as a length. It adds no GV content.
- **The factor 1/2 is a convention.** It splits the round trip into equal outbound and inbound parts. The round trip fixes only the sum. With Reichenbach's ε, outbound time = ε·τ and inbound time = (1 − ε)·τ, and every ε in [0, 1] gives the same τ (check C6). ε = 1/2 is the Einstein convention. Nothing in the premises selects it. For the round-trip formula itself the split cancels, because d = c·τ/2 uses the whole trip. The split matters if one-way travel times, or simultaneity at b, are claimed.
- **Which signals.** d = c·τ/2 measures a separation by light-travel time only if the signals used travel at c and are the fastest available. If slower signals are used, c·τ/2 is not the radar distance. The premises say nothing about signal speeds, so "use signals at c" is an added assumption.

### 4.4 What the conditional construction yields

With M1–M6 all assumed, and with the signals, clock and reflection chosen as in relativity, the construction yields

  d_radar(a, b) = c · (τ_f − τ_e) / 2,

which is the conventional Bondi radar distance from a to b. Nothing in the construction changes the formula, the inputs or the result. **It reproduces ordinary physics.**

## 5. Which spatial properties follow

All rows assume the conditional construction of Section 4. None follows from A1–A6 alone.

| Property | Follows? | Notes |
|---|---|---|
| A number for the pair (a, b) | Only conditionally | Needs a clock (M4) and, for a length unit, c (M5). Without a length conversion, τ is a time, not a spatial separation. |
| d ≥ 0 | Conditionally | If the clock is increasing along a and f is not before e, τ ≥ 0. This is a property of the clock and causal order. |
| d(a, a) = 0 | Conditionally | Only if a signal returned from a to itself takes zero time, which is a convention about reflection at the same worldline. |
| Symmetry d(a, b) = d(b, a) | **No** | Radar distance is measured on the emitting clock. If a and b have different clock rates, or the configuration changes, the two disagree. Check C7: static observers at r = 3M and r = 10M in Schwarzschild (G = c = M = 1) give d(A→B) = 6.4426 and d(B→A) = 9.9808, ratio 0.6455. |
| Triangle inequality | **No** | Check C8: in Minkowski space, A inertial, B and C uniformly accelerated, d(A,C) = 5.0000 while d(A,B) + d(B,C) = 1.0000 + 1.0986 = 2.0986. Check C9: a delay network with half round trips 1, 1, 3. |
| Metric on a set of manifestations | **No** | Fails symmetry and triangle inequality in general. It can behave like a spatial distance in special cases (for example inertial observers at rest relative to each other in flat spacetime), but those cases are conditions on the motion and geometry, which are not given. |
| Dimension | **No** | One pair gives one number. Pairwise round-trip times among several manifestations do not fix an embedding dimension (check C10). |
| Simultaneity convention | **Not fixed** | Assigning the reflection event the time halfway between emission and return is the Einstein convention, ε = 1/2. The round trip allows any split (C6). |
| Dependence on the observer's clock | **Yes, it depends** | τ is read on the emitting clock. Different clocks give different τ for the same events (C5). Which end emits also matters (C7). |
| Spatial, rather than a delay of another kind | **No** | A round-trip delay can be a processing delay, a network latency or a non-spatial causal delay (C4, C9). Calling it spatial needs M6. |

## 6. Comparison with conventional radar distance

Conventional definition (Bondi): an observer on worldline a emits a light signal at proper time τ_e, it is reflected at b, and it returns at proper time τ_f. The radar distance is c(τ_f − τ_e)/2, and the radar time assigned to the reflection event is (τ_e + τ_f)/2.

| Element | Conventional radar distance | Conditional GV construction |
|---|---|---|
| Two persisting objects | Worldlines of observer and reflector | Two internal manifestations, assumed (M1) |
| Signals | Light, null curves of the spacetime | Signals, assumed (M2); speed not supplied |
| Return | Reflection at b | Assumed (M3) |
| Clock | Proper time of the emitting observer | A clock, assumed (M4); proper time not selected by GV |
| Conversion | c | c, input (M5) |
| Factor 1/2 | Convention | Same convention |
| Result | c·τ/2 | c·τ/2 |

**The construction does not differ from conventional radar distance.** Once the missing ingredients are filled with the standard choices, it is the same definition with the same inputs. If the ingredients are filled with non-standard choices (another clock reading, slower signals, a different split), the result changes, but those choices are not fixed by GV either, so they do not give a GV prediction. No independently fixed difference from ordinary physics appears.

One observation, not a derivation: radar distance is operational and does not need a spatial metric as an input. It needs a spacetime causal structure and null signals instead. So it avoids assuming a spatial metric only by assuming a causal structure in spacetime, which the GV premises also do not supply.

## 7. Counterexamples

- **C1 (premises alone).** One manifestation, T = [0, ∞), depending on the source at every moment. No parts, no signals. Round-trip time undefined. Satisfies A1–A6.
- **C2 (two parts, no signals).** Two internal parts a and b that differ by a label, with no signal or causal link between them. τ undefined. Common dependence on the source does not create a signal.
- **C3 (causal order, no durations).** Events e ≺ r ≺ f. Order-preserving relabellings of T fix the order and the least element but change the elapsed label difference from 0.73 to 8.00 for the same events. No clock, no τ.
- **C4 (round-trip time, no spatial meaning).** a sends a request to b, b processes it and replies, and a receives the reply after time τ. τ is well defined. It can be a processing or transmission delay with no spatial separation. Nothing marks it as spatial.
- **C5 (same causal relations, different separations).** The same events e and f, with clock readings h(t) = t, t², 2t, t + 0.1t², give τ/2 = 1.0, 4.0, 2.0, 1.4. Report 07 showed such readings are not excluded by the premises.
- **C6 (one-way split open).** τ = 2 is compatible with outbound/inbound splits 0/2, 0.5/1.5, 1/1, 1.5/0.5, 2/0. The round trip does not fix one-way times or simultaneity at b.
- **C7 (asymmetry).** Static Schwarzschild observers: radar distance from r = 3M to r = 10M is 6.4426, and from r = 10M to r = 3M is 9.9808. A well-defined radar distance need not be symmetric, so it is not automatically a metric.
- **C8 (triangle inequality fails).** Minkowski space, A inertial, B and C on accelerated worldlines: 5.0000 > 1.0000 + 1.0986.
- **C9 (return or clock missing).** If b does not reflect or reply, there is no f and τ is undefined. If a has no clock, e and f are ordered but τ is not a number. A delay network can also have well-defined round trips that violate the triangle inequality (halves 1, 1, 3) with no spatial metric.
- **C10 (dimension).** Equal pairwise round-trip times among four nodes are compatible with a tetrahedron in 3D, a graph, or a simplex in higher dimension. Dimension does not follow.

## 8. What does follow

From the adopted premises, as in GB-16:
1. There is no manifested state before t = 0.
2. The beginning is unique.
3. The manifestation depends on the source at t = 0 and at every later moment.
4. The state at t = 0 is not produced by the source changing or losing energy.
5. The source–manifestation distinction is not an internal spatial distinction.

From the history's order: moments are ordered, and causal order between events, if events and signals are assumed, can say which is later. **No measurable spatial separation, metric, symmetry, dimension or scale is derived.**

## 9. Relation to the two spatial hypotheses and to 2

- **Hypothesis 1 (no internal spatial distinction at t = 0; space emerges later).** The measurement needs two internal manifestations. At t = 0, H1 excludes spatially distinct parts, so the measurement cannot be set up at t = 0 under H1. Later, two parts are not derived (GB-16, E1). Even if they appear, Sections 3–5 apply.
- **Hypothesis 2 (spatial relationships at t = 0).** Even if spatial relationships are present at t = 0, signals, return, clocks and conversion are not supplied. Sections 3–5 apply.
- **2 as the first spatial relationship within the manifestation.** Still a hypothesis. Even if adopted, it does not supply signals, reflection, a clock or c.

Neither hypothesis is favoured by this test.

## 10. What would change the result

Not proposals to adopt, only what is missing. Each would need independent motivation, and under the corrected standard would need to predict something not fitted to the test data:
- Two internal manifestations with persisting histories (M1).
- Signals and a causal relation between them, distinct from common dependence on the source (M2, M3).
- A clock, and a GV reason to use one reading rather than another (M4). Report 07 left this open.
- A conversion constant identified as an input (M5).
- A criterion that makes a round-trip delay spatial (M6).
- For a metric: conditions that give symmetry and the triangle inequality, which radar distance does not guarantee.

## 11. Limitations

- The counterexamples are schematic or standard relativistic illustrations. The relativistic ones (C7, C8) are used only to show what radar distance does and does not satisfy. They are not GV models, and they do not assume that GV has a spacetime metric.
- The two internal manifestations were assumed only in the conditional part, and are labelled as assumed.
- No claim is made that a future GV premise could not supply M1–M6. The result is that the adopted premises do not.

## 12. Guardrails check

No tuning. No metric, dimension, preferred direction or preset geometry assumed. c used only as an identified input in the conditional construction. No perturbation, external trigger or irreversible dynamics imposed. No balance tests repeated. No simulations. C(R) not revived. Nothing written to any repository.

## Files

- REPORT.md (this note)
- checks.py, checks.out