# Global and local polarity balance, with Case B adopted

Local working note, 2026-12-24. Read-only toward GitHub. Nothing was written, pushed or opened on GitHub, and no repository was modified.

User message, verbatim:

> "Grok, Case B is now adopted: the manifestation continuously preserves both distinct, equal-and-opposite source contributions, even if their carriers change.
>
> Next question: is that balance a property of the entire manifested system, or must it also hold within each distinguishable part?
>
> Compare three cases: preservation of the original opposite pair; global net-zero polarity; and local net-zero polarity in every part. Determine whether these conditions differ, whether local imbalance can coexist with global balance, and whether any imbalance necessarily requires a compensating counterpart elsewhere. Identify which conditions are compatible with distinct positive and negative carriers.
>
> Use abstract partitions only, without assuming spatial geometry, physical charge, or a transfer law. Do not silently adopt global or local neutrality. Report the necessary consequences and counterexamples. No tuning. Work, Grok, work! 😂"

Sources read: /workspace/gv-continuous-preservation/REPORT.md, /workspace/gv-source-zero/REPORT.md.
Check script: checks.py, output checks.out. Enumeration of abstract states and of all partitions of their aspects. No dynamics.

## 1. Verdict

**Case B is adopted. It places the preserved pair in the manifested state as a whole. It does not require that balance inside each distinguishable part, and it does not require the net of the whole state to be zero.**

Direct answer to the question: under Case B, the balance is a property of the entire manifested system. At every moment, the whole manifestation contains both source contributions as distinct, equal-and-opposite aspects. Case B does not say that each distinguishable part contains both, and it does not say that each part, or the whole, has net zero. Whether balance must also hold within parts is left open by Case B. It is not decided, and it is not adopted here.

The three conditions differ:

- **Pair preservation (P)** and **global net-zero (G)** are independent. Each holds in states where the other fails.
- **Local net-zero** depends on which partition is meant. On the one-block partition it is exactly G. On the partition into single aspects it conflicts with P, because a single carrier of +q or −q is not net zero.
- Any local net-zero condition, on any partition, implies G. The converse fails.

Local imbalance coexists with global balance, and with pair preservation. The state {+q, −q} has global net zero and a preserved pair, while the parts {+q} and {−q} are each imbalanced.

An imbalance requires a compensating counterpart elsewhere only if global net-zero is assumed. Pair preservation alone does not require it. With neither global neutrality nor a transfer law, an imbalanced part does not force a counterpart.

Compatible with distinct positive and negative carriers: P, yes; G, yes; local net-zero on a partition that keeps the two carriers together, yes; local net-zero in every distinguishable part, including single carriers, no.

## 2. What is adopted, and what is not

**Hypothesis 1.** The eternal source is zero, the unchanged intrinsic balance (+q, −q), q ≠ 0. The polarities are abstract. They are not electric charges.

**Creation.** At t = 0 the first manifestation contains both source contributions as distinct, equal-and-opposite aspects. Neither is depleted. The encoding is not indistinguishable.

**Case B, now adopted.** At every moment of manifested existence, both distinct, equal-and-opposite source contributions are preserved, even if their carriers change. This is preservation of the two values as a distinct opposite pair. It is not preservation of the same carriers, and it is stronger than preservation of a net.

**Not adopted.** Global net-zero. Local net-zero. A rule that every part is itself a manifestation subject to Case B. A transfer law. Spatial geometry. A metric. Physical charge.

**Time.** T = [0, ∞). The conditions below are conditions on a manifested state at one moment. Case B applies them at every moment. Nothing here depends on whether time is continuous.

## 3. Formalization

A manifested state is a finite set of distinguishable aspects. Each aspect carries an abstract polarity value: +q, −q, 0, or another value such as +2q, +r, −r, where r is independent of q. The net of a collection is the abstract sum of its values, with +q + (−q) = 0. The sum is a bookkeeping device for "net". It is not a physical charge.

A **carrier** is an aspect that carries a value. A carrier of +q is one aspect with value +q.

A **part** is a block of a partition of the aspect set. Parts are abstract collections of aspects. They are not spatial regions. A partition may put several aspects in one block, or put each aspect in its own block.

A **subset** used as a part below is one block, together with its complement as the rest of the partition, or one block among others. "Elsewhere" means the complement.

Three conditions, at one manifested moment:

**(P) Pair preservation.** There are two distinct aspects, one carrying +q and one carrying −q. Both source contributions are present as distinct aspects somewhere in the state. This is Case B at that moment.

**(G) Global net-zero.** The sum of the polarities of all aspects in the state is zero.

**(L_Π) Local net-zero on a partition Π.** Every block of Π has net zero.

Two readings of "local net-zero in every part" are kept separate, because the phrase does not choose a partition:

- **L_every-partition:** every block of every partition has net zero. This includes the partition into single aspects.
- **L_some-partition:** there is a partition, possibly with more than one block, in which every block has net zero.

If single aspects are distinguishable parts, "each distinguishable part" is the strong reading, L_every-partition. That is equivalent to every single aspect having net zero: every singleton is a block of the discrete partition, and if every singleton has net zero then every block, being a sum of singletons, has net zero.

## 4. The states used

| Id | State | Net | P | G |
|---|---|---|---|---|
| S1 | {+q, −q} | 0 | yes | yes |
| S2 | {+q, −q, +q} | +q | yes | no |
| S3 | {0} | 0 | no | yes |
| S4 | {+r, −r} | 0 | no | yes |
| S5 | {+q, −q, 0} | 0 | yes | yes |
| S6 | {+q, −q, +r, −r} | 0 | yes | yes |
| S7 | {+q, −q, +q, −q} | 0 | yes | yes |
| S8 | {+q} | +q | no | no |
| S9 | {+q, −q, +r} | +r | yes | no |
| S10 | {+2q, −q, −q} | 0 | no | yes |
| S11 | empty | 0 | no | yes |
| S12 | {+q, +q, −q, −q, +r} | +r | yes | no |

S10 has global net zero, but it does not contain +q as a distinct aspect. The value +2q is not the source contribution +q. So S10 fails P. If +2q were read as containing +q, that would be an extra assumption about composition of values, and it is not made.

## 5. Whether the three conditions differ

They differ. The inclusion relations are these.

**P does not imply G.** S2 = {+q, −q, +q} contains both source contributions as distinct aspects, and its net is +q. S9 = {+q, −q, +r} is the same point with a different extra value. This is the earlier result that a pair can balance while the whole does not have net zero.

**G does not imply P.** S3 = {0} has net zero and neither contribution. S4 = {+r, −r} has net zero and a different balanced pair. S10 = {+2q, −q, −q} has net zero and no distinct +q aspect.

So P and G are independent. Both hold in S1. Neither holds in S8.

**L_Π implies G, for every partition Π.** The block nets sum to the whole net. If every block net is zero, the whole net is zero.

**G does not imply L_Π for a finer partition.** S1 has G. Its discrete partition is {+q} | {−q}, with block nets +q and −q. Neither block is zero.

**L_every-partition implies G, and excludes P.** If every single aspect has net zero, every aspect has value 0. Then no aspect carries +q, and no aspect carries −q. So P fails. In the exhaustive check of all 2801 states with up to 4 aspects drawn from {+q, −q, +2q, −2q, +r, −r, 0}, no state satisfies both P and "every singleton has net zero" (checks.out).

**L_some-partition with more than one block can hold together with P.** S5 = {+q, −q, 0} has the partition {+q, −q} | {0}, and both blocks have net zero. S7 = {+q, −q, +q, −q} has the partition {+q, −q} | {+q, −q}. In both, the distinct carriers are kept inside one block. They are not themselves the parts.

**The one-block partition.** L on the partition whose only block is the whole state is exactly G. Calling that "local" does not add a local condition.

So the three named conditions are not the same condition, and local net-zero is not one condition until the partition is named.

## 6. Whether local imbalance can coexist with global balance

**Yes.**

S1 = {+q, −q}. Global net is 0. Pair preservation holds. Partition into single aspects: part {+q} has net +q, part {−q} has net −q. Both parts are imbalanced.

S7 = {+q, −q, +q, −q}. Global net is 0. Partition {+q, +q} | {−q, −q}: block nets +2q and −2q. Local imbalance, global balance, and the pair is preserved.

S6 = {+q, −q, +r, −r}. Global net is 0. Part {+q} has net +q.

Local imbalance also coexists with pair preservation when the whole is not globally neutral. S2 = {+q, −q, +q}: the pair is preserved, the whole net is +q, and the single-aspect parts are imbalanced.

So local imbalance is compatible with global balance, and with Case B.

## 7. Whether an imbalance requires a compensating counterpart elsewhere

Three statements, kept apart.

**If global net-zero is assumed, yes, in the sense of nets.** For any part, net(part) + net(complement) = net(whole). If the whole net is zero, the complement's net is the negative of the part's net. An imbalanced part then has a complement whose net cancels it. The complement need not be one opposite aspect. In S10, part {+2q} has net +2q, and the complement {−q, −q} has net −2q. In S1, part {+q} is compensated by {−q}.

This equivalence was checked on every subset of every enumerated state: the complement compensates every part if and only if the whole net is zero. Violations: 0 (checks.out).

**If only pair preservation is assumed, no.** S2 = {+q, −q, +q} preserves the pair, and its whole net is +q, not zero. Part {+q} (either one) has net +q. Its complement {−q, +q} has net 0, which does not cancel +q. Part {+q, +q} has net +2q. Its complement {−q} has net −q, which does not cancel +2q. Part {−q} has net −q. Its complement {+q, +q} has net +2q, which does not cancel −q.

Pair preservation does put the opposite contribution somewhere in the whole state. That is a counterpart of the contribution +q, namely some aspect carrying −q. It is not a compensation of an arbitrary part's net. In S2 the −q is present, and the extra +q is not cancelled. If a part contains +q and not −q, the −q is outside that part, so that contribution has its opposite elsewhere. The part's net can still fail to be cancelled, if the part contains more than that one contribution.

**If neither global neutrality nor a transfer law is adopted, no.** An imbalanced part, by itself, does not force anything elsewhere. S8 = {+q} is an imbalanced state with nothing else in it. It fails P and fails G, and nothing adopted before Case B required a counterpart. Under adopted Case B, S8 is excluded as a whole manifested state, because −q is absent. That exclusion is about the whole state lacking a contribution. It is not a rule that every imbalanced part has a compensating complement. S2 satisfies Case B and still has imbalanced parts whose complements do not compensate them.

A transfer law is not used. Nothing here says that polarity moves between parts.

## 8. Compatibility with distinct positive and negative carriers

Distinct positive and negative carriers means two distinct aspects, one carrying +q and one carrying −q. That is exactly what P requires, and what Case B requires at every moment.

| Condition | Compatible with distinct +q and −q carriers? |
|---|---|
| P, pair preservation | Yes. It requires them. S1. |
| G, global net-zero | Yes. S1. Also compatible with their absence: S3, S4. |
| L on the one-block partition | Same as G. Yes, S1. |
| L on a partition that keeps both carriers in one block | Yes. S5, partition {+q, −q} \| {0}. S7, partition {+q, −q} \| {+q, −q}. |
| L on a partition that separates a +q carrier from a −q carrier | No. The block containing only the −q carrier has net −q. Checked: 0 of 472 enumerated states that contain both carriers have all blocks zero on such a split. |
| L_every-partition, every distinguishable part including single carriers | No. Every aspect would have to be net zero. |

So local net-zero conflicts with distinct positive and negative carriers only when the parts are allowed to be the single carriers, or when the partition separates those carriers. It does not conflict when each part is a collection that contains a balancing set, and the single carriers are not themselves required to be neutral parts.

"Part" and "carrier" are not the same thing. A carrier is one aspect. A part is a block of a chosen partition, and a block may contain one carrier or several. The conflict appears when a part is a single carrier of nonzero polarity.

## 9. Whether Case B decides between global and local balance

**No. Case B decides neither.**

Case B requires P at every manifested moment. P does not imply G, by S2 and S9. P does not imply local net-zero on the discrete partition, by S1, and it is incompatible with every single aspect being net zero.

Case B is compatible with global net-zero: S1, at every moment, unchanged.

Case B is compatible with global imbalance: S2, at every moment, with the pair still present.

Case B is compatible with parts that each carry only one polarity: S1, parts {+q} and {−q}.

Case B excludes a manifested state that lacks either contribution, or in which the two are not distinct. It does not exclude extra content that makes the whole net nonzero.

An extra assumption would be needed to get global neutrality: that the manifested state contains nothing beyond the preserved pair, or that every extra aspect is balanced. That assumption is not adopted. An extra assumption would be needed to get local neutrality: that every part is itself a manifestation to which Case B applies, or that every part has net zero. Neither is adopted. If every part were required to contain both contributions, single-polarity carriers could not be parts. That reading is not in Case B.

## 10. Necessary consequences

Derived, under adopted Case B, with no added neutrality:

1. At every manifested moment, the whole state contains both +q and −q as distinct aspects. This is Case B itself.
2. The whole net need not be zero. S2.
3. A distinguishable part need not contain both contributions, and need not have net zero. S1, parts {+q} and {−q}.
4. Local imbalance can coexist with the preserved pair, and with global net zero.
5. An imbalanced part need not have a compensating complement. S2.
6. If, in addition, global net-zero were assumed, then every part's complement would compensate that part's net. This is conditional on G, which is not adopted.
7. Local net-zero on every partition, including single carriers, cannot hold together with Case B.

No interaction, no transfer, no dynamics, and no observable follows.

**New consequence.** Case B, now adopted, does not make the preserved balance a condition on each distinguishable part, and does not make the whole net zero. The balance it requires is presence of the distinct opposite pair in the whole manifested state. Local neutrality of every single carrier is incompatible with that presence. Global neutrality and local neutrality remain separate, unadopted conditions.

## 11. Derived versus assumed

| Statement | Status |
|---|---|
| Source is the unchanged balance (+q, −q) | Working model, hypothesis 1 |
| At t = 0 both contributions are distinct equal-and-opposite aspects | Adopted creation condition |
| Both contributions preserved at every manifested moment, carriers may change | Case B, now adopted |
| Global net-zero | Not adopted. Not implied by Case B |
| Local net-zero in every part | Not adopted. Strong reading incompatible with Case B |
| Every part is a manifestation subject to Case B | Not adopted |
| P and G are independent | Derived, S2 and S3/S4/S10 |
| L on any partition implies G | Derived |
| G implies L on finer partitions | False, S1 |
| Local imbalance coexists with global balance | Derived, S1 |
| Complement compensates every part iff G | Derived, and checked |
| Pair preservation forces compensation of every imbalance | False, S2 |
| Distinct carriers compatible with P and with G | Derived |
| Distinct carriers compatible with neutrality of every singleton | False |
| Case B decides global versus local balance | No. It leaves both open, and excludes only the strong local reading that neutralizes every carrier |

## 12. Guardrails

Global neutrality and local neutrality were not adopted. Partitions are of aspects, not spatial regions. No physical charge, metric, preferred direction, transfer law, or dynamics. No tuning. Nothing was written to any repository.