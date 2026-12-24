# GB-16: Do the adopted GV premises give the initial manifestation spatial structure?

Local working note, 2026-12-24. Read-only. Nothing was written, pushed or opened on GitHub. Fetching only updated remote-tracking references; the working tree was not changed.

User request, verbatim:

> "Grok, explore both GV hypotheses: (1) the first manifestation starts with no internal spatial distinction, and space emerges afterward; (2) the first manifestation already contains internal spatial relationships at the unique first moment.
>
> For each, separately test whether two distinguishable parts, adjacency between them, and measurable distance can follow from the adopted premises. Do not assume a metric, dimension, preferred direction, or preset multiplicity. Identify exactly which additional assumptions would be required, and look for counterexamples. Report any genuinely derived physical consequence, or state that it remains underdetermined.
>
> No tuning. Run both tests."

Sources read: `/workspace/gv-archive-check/README.md`, `/workspace/gv-formalize/FORMALIZATION.md`, `/workspace/gv-necessities/REPORT.md`, `/workspace/gv-phenomenon/REPORT.md`, and the archive branch `origin/archive/gv-connection-2026-12-24` at `ba524bdf0` (reports 01–09 and README), including the updated README follow-up.

## 1. Verdict

**Both hypotheses are underdetermined at all three claims.** From the adopted premises alone, neither hypothesis yields two distinguishable parts of the manifestation, adjacency between them, or a measurable distance. This holds at \(t = 0\) and at every later moment.

- **Hypothesis 1 (no internal spatial distinction at \(t = 0\); space emerges afterward):** Claims 1–3 do not follow. The "emerges afterward" clause is part of the hypothesis as stated, so this test treats it as assumed, not derived. Even with that clause granted, it does not say *what* emerges. A one-point state that never changes satisfies the adopted premises and the initial clause, so emergence itself does not follow from the premises. Hypothesis 1 needs an emergence law and an onset, on top of the structure assumptions that Hypothesis 2 also needs.
- **Hypothesis 2 (internal spatial relationships present at \(t = 0\)):** At \(t = 0\), Claim 1 follows *from the hypothesis itself*, but only if "spatial relationship" is read as requiring at least two distinguishable relata inside the manifestation. That reading is not part of the adopted premises, and it is not forced. The term is not defined in the adopted material. Claims 2 and 3 do not follow even from the hypothesis. A spatial relationship can be a non-adjacency relation, and it can be non-metric. Models of both kinds satisfy Hypothesis 2 and the premises.
- **No winner.** Neither hypothesis is selected by the adopted premises. Hypothesis 1 needs strictly more assumptions than Hypothesis 2 to reach the same spatial structure: an emergence law, and a time or condition of onset. Hypothesis 2 needs strictly more initial content than Hypothesis 1, because it puts spatial structure in at \(t = 0\). These are differences in *where the assumptions go*. They are not evidence for either hypothesis, and neither set is supplied by GV.
- **Derived physical consequence:** none about space. The only consequences are the ones already adopted about time and dependence (Section 7).

## 2. Adopted premises used, and nothing else

- **A1 (source, 0).** The source is eternal and unchanged and loses no energy. It is not necessarily spatial. The archive says: "**0:** eternal, unchanged source; zero is a label, not a claim of zero energy."
- **A2 (creation, postulate).** The history is \(T = [0, \infty)\). The first moment is the **unique least element** \(t = 0\): \(0 \le t\) for every \(t \in T\). It is not "a moment without a predecessor". Continuous time stays admissible. Creation is taken as the foundational postulate; why the source creates is not asked.
- **A3 (first manifestation, 1).** 1 is the first manifestation, meaning one complete initial state, not necessarily one spatial point. The archive says: "**1:** singularity or first manifestation. Its physical nature remains unspecified."
- **A4 (continuous sustenance).** "The manifestation depends on the source throughout its existence, not only at creation." This includes \(t = 0\). No connection means no manifestation, and the source does not change.
- **A5 (connection = dependence).** "I'd explicitly define the connection as dependence of the manifestation upon the source, rather than merely a link. That's a foundational GV premise, not a proven physical mechanism."
- **A6 (invariant view, candidate).** Sustaining constrains which configurations are possible without fixing one. It is a candidate interpretation, and no specific invariant has been derived.

Not adopted: any meaning of **2**. The archive says: "**2:** proposed direction, relationship, or two manifestations joined. The meaning is not yet fixed. If it denotes the dependence of 1 on 0, that relationship exists whenever 1 exists; if it denotes a second manifestation, a further account is needed." The reading "2 is the first spatial relationship within the manifestation" is treated as a hypothesis only (Section 8).

Also kept apart, as the user asked:
- The distinction between source and manifestation is not an internal spatial distinction. 0 and 1 can be distinguishable without being two points in space.
- One temporal beginning is not one spatial point. \(X(0) = \{A\}\), \(X(0) = \{A, B\}\) and a whole configuration each have exactly one beginning.

## 3. Definitions used for the three claims

These definitions are mine, chosen to be as weak as possible so that a negative result is not an artefact of a strong definition. No metric, dimension, preferred direction or preset multiplicity is built in.

- **Configuration.** \(X(t)\) is the manifestation's state at moment \(t\). The premises do not say what kind of object it is.
- **Part.** A part is anything counted as a constituent of the manifestation at a moment. The premises do not define constituents, so "part" is already extra vocabulary. The tests use it only to state the claims.
- **Claim 1, two distinguishable parts.** At some moment the manifestation has constituents \(a \ne b\) that differ in some respect *within the manifestation*. Differing from the source does not count.
- **Internal distinction vs spatial distinction.** Two parts can be distinguishable without being spatially distinct, for example by a non-spatial label or property. A spatial distinction needs the distinguishing respect to be spatial (position, separation, location). The premises contain no such respect.
- **Claim 2, adjacency.** A binary relation \(R\) on parts, read as "next to" or "in contact", with no distance attached. Distinctness alone is not adjacency: \(R\) may hold between some distinct pairs and not others, or between none.
- **Claim 3, measurable distance.** A numerical separation \(d(a, b)\) assigned to pairs of parts, comparable across pairs, with a unit or scale in which it is measured. A metric (symmetry, triangle inequality) is a further requirement, not assumed here. A weaker numerical structure is enough to state the claim, and even that does not follow.
- **Adjacency vs distance.** Adjacency can exist without any number (a graph). A distance can exist without a designated adjacency relation. Neither implies the other without a rule linking them, for example "adjacent iff \(d = \ell\)" with a fixed \(\ell\).

## 4. What the adopted premises constrain

The premises constrain three things:
1. **Temporal order.** \(T\) has the unique least element 0.
2. **Existence.** The manifestation exists at each \(t \in T\).
3. **Dependence.** The manifestation depends on the source at each \(t \in T\).

They do not mention parts, constituents, positions, neighbours, separation, units or dimension. Report 07 reached the same inventory for clocks: "no space, position, distance, velocity, clock, metric, or synchronization rule is taken from GV, because none is stated". The archive's next-question note agrees: "define what the first manifestation is physically".

Two further observations matter for both tests.

- **Sustenance is a relation between manifestation and source, not among parts.** Dependence relates 1 to 0. Even if the manifestation has parts, "each part depends on the source" gives each part a relation to 0. It gives no relation between the parts. The archive says: "Two manifestations connected to a common source have an indirect relationship; this does not imply a direct interaction."
- **An unchanged source does not fix whether the configuration changes.** By the invariant view (A6), configurations may change inside an allowed set, but nothing requires them to. Report 01 found that "Exact equilibrium can remain static", and Report 02 that "Symmetry permits change but does not require it". So persistence of the initial state is always compatible with the premises.

## 5. Test of Hypothesis 1

**Hypothesis 1 (H1).** \(X(0)\) has no internal spatial distinction, and space emerges at some later stage.

### 5.1 Claim 1 under H1: two distinguishable parts

**At \(t = 0\).** If "distinguishable parts" means *spatially* distinguishable parts, H1 rules them out at \(t = 0\) by its own statement. If it means parts distinguishable in any respect, H1 neither requires nor forbids them. A state with no spatial distinction can still have non-spatial internal distinctions, for example two properties or two labels with no spatial meaning. The premises say nothing either way.

**Later.** The emergence clause asserts that spatial structure appears later. It does not follow from the premises:
- **Counterexample E1 (no emergence).** \(X(t) = \{A\}\) for all \(t \ge 0\). The source is unchanged, 0 is the unique least element, and the manifestation depends on the source at every \(t\), including 0. This satisfies A1–A6 and H1's initial clause. It never has two parts, and space never emerges. So the premises plus "no internal spatial distinction at \(t = 0\)" do not give emergence.
- **Counterexample E2 (non-spatial distinction only).** \(X(0) = \{A\}\), and for \(t > 0\), \(X(t) = \{A, B\}\), where A and B differ by a non-spatial label and carry no spatial relation. Two distinguishable parts appear, but no spatial distinction does. This shows that the appearance of parts is not yet the emergence of space.
- **Counterexample E3 (parts by an added law).** Take a law that adds one constituent per step, as in the user's `pre_spacetime_constraints.py`, where transitions "add exactly one feature". Two parts then appear, but only because the law was added. FORMALIZATION.md records that the growth comes from "the add-only rule plus the chosen origin, both inputs", and that in a symmetric variant allowing addition or removal "no state lacks an incoming transition". An add-only law is also an irreversible dynamic, which the guardrails exclude unless it is independently motivated.

**Additional assumptions needed for Claim 1 under H1:**
- (H1-a) **Emergence itself**, if it is not simply granted as part of H1. This needs a transition rule under which a configuration with no internal spatial distinction is followed by one with spatial structure. The rule must be stated without a perturbation, trigger, preferred direction or imposed irreversibility.
- (H1-b) **Onset.** In continuous time there is no moment immediately after 0. So "afterward" leaves open whether space is present for all \(t > 0\), appears at some \(t_* > 0\), or appears gradually. Any choice of \(t_*\) is an added input.
- (H1-c) **Constituents.** A notion of what counts as a part of the manifestation, and a criterion of distinguishability.
- (H1-d) **Spatiality.** A criterion that makes a distinction spatial rather than merely a difference of labels or properties.

### 5.2 Claim 2 under H1: adjacency

Adjacency needs two parts and a relation between them. Neither follows.

- **Counterexample E4 (distinct, not adjacent).** A later state \(\{A, B\}\) whose parts are spatially distinct but unrelated, or related only by "different". Two distinguishable parts exist and adjacency does not.
- **Counterexample E5 (adjacency by an added graph).** A later state with parts as vertices and an edge \(A \!-\! B\). Adjacency holds, but only because the edge relation was added.
- **Common dependence is not adjacency.** If A and B both depend on the source, that is two source-directed relations. It is not a relation between A and B (Section 4).

**Additional assumptions needed for Claim 2 under H1:** all of H1-a to H1-d, plus (H1-e) an adjacency or incidence relation on the parts of the manifestation, defined without presupposing a metric, and a rule saying which pairs are adjacent.

### 5.3 Claim 3 under H1: measurable distance

- **Counterexample E6 (adjacency without distance).** A later state whose parts form a graph with an edge \(A \!-\! B\) and no lengths. Adjacency holds and measurable distance does not.
- **Counterexample E7 (order without number).** A later state with a betweenness or proximity order ("B is closer to A than C is") but no numerical separation. Comparisons exist and measurement does not.
- **Counterexample E8 (distance by an added metric).** A later state that is \(\mathbb{R}^3\) with the Euclidean metric, or an expanding FLRW slice. Distances exist, but the metric, the dimension and the scale are all inputs. This is exactly the structure the guardrails forbid assuming.

**Additional assumptions needed for Claim 3 under H1:** all of the above, plus:
- (H1-f) a numerical separation on pairs of parts;
- (H1-g) a unit or scale, which may be an independently measured constant, but must be supplied from somewhere;
- (H1-h) optionally, metric axioms, if a metric is wanted.

Dimension and preferred direction are *not* needed to state a distance. They would be further assumptions if a specific geometry were claimed.

**Verdict for Hypothesis 1:** Claims 1, 2 and 3 are all underdetermined. At \(t = 0\) the spatial versions are excluded by H1 itself. Later, nothing in the premises produces them.

## 6. Test of Hypothesis 2

**Hypothesis 2 (H2).** \(X(0)\) already contains internal spatial relationships.

### 6.1 Claim 1 under H2: two distinguishable parts

**From the adopted premises alone: no.** The premises do not mention spatial relationships, so they neither assert H2 nor derive parts from it.

**From H2 as stated: only conditionally.** If "internal spatial relationship" means a relation whose relata are at least two distinguishable constituents of the manifestation, then H2 gives two distinguishable spatial parts at \(t = 0\) *by stipulation*. That is the hypothesis's own content. It is not a derivation from the adopted premises, and the premises do not define the term.

That reading is not forced:
- **Counterexample F1 (relation without distinct relata).** A state described as one whole with a global spatial property, for example "has a topology" or "is extended", with no decomposition into parts specified. Whether this counts as an "internal spatial relationship" depends on the definition, which is not given. So H2 does not by itself fix that parts exist.
- **Counterexample F2 (parts not spatially distinct).** \(X(0) = \{A, B\}\) where A and B differ only by a non-spatial label. There are two distinguishable parts and no spatial distinction. This meets Claim 1 in its weak form without meeting its spatial form.
- **Multiplicity not fixed.** Even under the relational reading, H2 does not say how many parts there are. Two points, a finite set, a continuum and a field configuration all contain internal relations. No preset multiplicity is allowed, and none follows.

**Additional assumptions needed for Claim 1 under H2:** (H2-a) a definition of "internal spatial relationship" that requires distinguishable relata inside the manifestation; (H2-b) a criterion that makes the distinction spatial. Multiplicity stays open unless separately fixed.

### 6.2 Claim 2 under H2: adjacency

Spatial relationship does not imply adjacency.

- **Counterexample F3 (spatial relation that is not adjacency).** \(X(0)\) is a set of parts with a separation *order* or a betweenness relation, but no neighbour relation. Or it is a metric space in which every pair of distinct parts has positive distance and no pair is singled out as adjacent. There are internal spatial relationships and no adjacency.
- **Counterexample F4 (distinction only).** \(X(0) = \{A, B\}\) with only "A is spatially distinct from B". A distinction is a relation, but it is not adjacency.
- **Counterexample F5 (indiscrete structure).** A set with several points whose only open sets are empty and the whole. The points are distinct as elements but not separated, and there is no nontrivial neighbour structure. Distinctness does not give spatial separation.
- **Counterexample F6 (adjacency added).** A graph on the parts with edges declared. Adjacency holds by the added relation.

**Additional assumptions needed for Claim 2 under H2:** (H2-c) an adjacency or incidence relation on the parts, distinct from mere distinctness, stated without a metric; (H2-d) a rule saying which pairs are adjacent. No preferred direction is needed for an undirected adjacency relation. A directed one would add orientation.

### 6.3 Claim 3 under H2: measurable distance

- **Counterexample F7 (adjacency graph at \(t = 0\)).** Parts with adjacency edges and no numbers. This satisfies H2 with internal spatial relationships, and has no measurable distance.
- **Counterexample F8 (topological space at \(t = 0\)).** A topological space that is not metrizable, or one that is metrizable but carries no chosen metric. Neighbourhood relations exist and numerical distance does not. Even when a metric exists, many inequivalent metrics can induce the same topology, and nothing selects one.
- **Counterexample F9 (distance added).** \(\mathbb{R}^3\) with the Euclidean metric at \(t = 0\), or any metric configuration. Distance holds by the added metric and scale.

**Additional assumptions needed for Claim 3 under H2:** (H2-e) a numerical separation on pairs; (H2-f) a unit or scale; (H2-g) optionally, metric axioms and a link between adjacency and distance if both are used.

**Verdict for Hypothesis 2:** From the adopted premises, Claims 1, 2 and 3 are underdetermined. Claim 1 at \(t = 0\) follows from H2 only under a relational reading of "spatial relationship", which is a stipulation. Claims 2 and 3 do not follow from H2 even then.

## 7. Comparison

| Question | Hypothesis 1: no spatial distinction at \(t=0\), space emerges later | Hypothesis 2: spatial relationships at \(t=0\) |
|---|---|---|
| Claim 1: two distinguishable parts | Underdetermined. At \(t=0\) the spatial form is excluded by H1. Later parts need emergence (E1 shows none), constituents and a spatiality criterion | Underdetermined from the premises. Follows at \(t=0\) from H2 only if "spatial relationship" requires ≥2 internal relata (stipulation). Multiplicity open |
| Claim 2: adjacency | Underdetermined. Needs Claim 1 assumptions plus an adjacency relation (E4, E5) | Underdetermined. Spatial relations can be order, betweenness or distinction without adjacency (F3–F5) |
| Claim 3: measurable distance | Underdetermined. Needs a numerical separation and a scale (E6–E8) | Underdetermined. Graphs and topologies carry relations without numbers (F7, F8) |
| Emergence derived? | No. E1 persists as one point forever | Not applicable. Structure is placed at \(t=0\) by hypothesis |
| Extra assumptions beyond the premises | Emergence law; onset (\(t_*\) or "all \(t>0\)"); constituents; spatiality criterion; adjacency relation; numerical separation; scale | Definition of spatial relationship; spatiality criterion; adjacency relation; numerical separation; scale |
| Strictly more? | Needs an emergence law and an onset that H2 does not need | Needs initial spatial content that H1 denies at \(t=0\). No emergence law needed for structure at \(t=0\) |
| Derived physical consequence | None | None |

**On "strictly more assumptions".** To reach two spatially distinguishable parts, adjacency and distance *at some moment*, Hypothesis 1 needs everything Hypothesis 2 needs, plus an emergence law and an onset condition. In that sense Hypothesis 1 needs strictly more. Hypothesis 2 instead pays at \(t = 0\), by positing spatial content there. Neither cost is met by the adopted premises, so the difference does not favour either hypothesis. Choosing the one with fewer assumptions would be selecting by added structure or by economy, not by derivation.

## 8. The reading "2 = first spatial relationship within the manifestation"

This reading is a hypothesis, not an adopted definition. Under it:
- If 2 is present at \(t = 0\), the reading matches Hypothesis 2. If 2 is absent at \(t = 0\) and appears later, it matches Hypothesis 1.
- The reading does not decide between the two, because nothing adopted says whether 2 holds at 0.
- Even if 2 is identified with an internal spatial relationship, it inherits the same gaps. It does not say that the relation has two relata (Section 6.1), that it is adjacency, or that it is measurable. The archive's alternative reading, where 2 "denotes the dependence of 1 on 0", is the source–manifestation connection. That is not an internal relation, as the user noted.

## 9. Derived consequences

These follow from the adopted premises and hold under both hypotheses:
1. There is no manifested state before \(t = 0\). Initial conditions are conditions at \(t = 0\).
2. The beginning is unique. One history has one least moment.
3. The manifestation depends on the source at \(t = 0\) and at every later moment.
4. The state at \(t = 0\) is not produced by the source changing or losing energy.
5. The source–manifestation distinction is not an internal spatial distinction.

None of these is about space. **No physical consequence about parts, spatial distinction, adjacency, distance, dimension or scale is derived under either hypothesis.** Both remain underdetermined.

## 10. What would change the result

Without proposing them as GV, these are the kinds of additions that would be needed. Each would have to be independently motivated, not added to make a result appear:
- A definition of the first manifestation's physical content, including what counts as a part.
- A criterion separating spatial distinction from other distinctions.
- For Hypothesis 1, a transition law from no internal spatial distinction to spatial structure, with its onset, stated without a trigger, perturbation, preferred direction or imposed irreversibility.
- A relation of adjacency on parts, or a reason adjacency is not primitive.
- A numerical separation and a scale, ideally fixed by independent measurement, if a measurable distance is claimed.

Under the user's corrected standard, any such addition would also need to predict something not fitted to the test data before it could count as a physical result.

## 11. Guardrails check

No tuning. No metric, dimension, preferred direction or preset multiplicity assumed. No perturbation, trigger or irreversible dynamics imposed. No balance tests repeated. No simulations run. C(R) not revived. Nothing written to any repository.