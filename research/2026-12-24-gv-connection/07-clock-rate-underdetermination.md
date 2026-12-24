# GV: do the adopted premises determine a clock-rate relationship between two clocks in relative motion?

Local working note, 2026-12-24. Nothing on GitHub was changed or written.
Check script: `clock_compat.py`. Output: `clock_compat.out` (standard library only; compatibility checks, not a simulation).
Context read: `/workspace/gv-invariant/REPORT.md`, `/workspace/gv-sustenance/REPORT.md`, `/workspace/gv-necessities/REPORT.md`, `/workspace/gv-formalize/FORMALIZATION.md`.

## 1. Question

User, verbatim:

> "Yes, but make it a narrowly defined test. Start with the adopted GV premises only. See whether they determine a relationship between two clocks in relative motion, without assuming the Lorentz transformation, spacetime metric, or a fitted clock-rate function.
>
> If two different clock-rate laws satisfy all the same GV premises, provide those countermodels and conclude that the rate is underdetermined. If a relationship is uniquely derived, compare it with established time-dilation measurements. No tuning."

Forbidden inputs, respected: the Lorentz transformation, a spacetime metric, and any fitted clock-rate function. No tuning, and no generic simulations.

## 2. Premises used, and nothing else

1. **P1 (source).** The source is eternal and unchanged, and does not lose energy.
2. **P2 (switch-on).** A history has exactly one first moment. Time is not assumed discrete or continuous.
3. **P3 (continuous sustenance).** The source sustains the manifestation at every moment of its existence: manifestation exists ⇒ connection exists; no connection ⇒ no manifestation.
4. **P4 (dependence).** The connection is defined as dependence of the manifestation upon the source. This is a foundational premise, not a proven mechanism.
5. **P5 (premise under test).** "Time is the ongoing connection that sustains physical existence, rather than something separate from it." This is treated as a premise under test, not as established.
6. **P6 (invariant view).** Sustaining constrains which physical states are possible rather than fixing one state. The source may maintain an invariant. Whether the source also constrains transitions was left open, but the user asked for no more generic simulations, so that is not explored here.

Nothing else is used as a premise. In particular, no space, position, distance, velocity, clock, metric, or synchronization rule is taken from GV, because none is stated in P1–P6.

## 3. What a clock-rate relationship would mean, and whether relative motion can be expressed

**Target.** A relationship between two clocks in relative motion would be a rule that, given the readings of clock A along its history and a description of how A and B move relative to each other, fixes the readings of clock B, or the ratio of their rates. Examples: B = A always; B = A·f(v) for some function f of the relative speed; B a nonlinear function of A.

To state such a rule, one needs at least:
- **Two distinguishable clocks**, each with its own reading that accumulates along its history.
- **A notion of relative motion**, which needs positions or a separation that can change, hence some spatial or configurational structure, and a notion of speed, hence a way to compare change of separation with elapsed time.
- **A way to compare the two readings**, for example by bringing the clocks together or by signalling, which in ordinary physics involves a synchronization convention.

**Can the premises express relative motion? No.**
- P1 describes the source: eternal, unchanged, no energy loss. No space or velocity.
- P2 describes the order of a history: moments with one first element. An ordered set of moments gives temporal order, not spatial position or relative speed.
- P3 and P4 describe existence and dependence on the source. They concern whether the manifestation exists and that it depends on the source, not where it is or how it moves.
- P5 identifies time with the sustaining connection. It adds an identification, but still no space, velocity, or clocks.
- P6 says configurations are constrained by an invariant. A configuration *could* include positions and velocities, but GV does not specify the configuration space, and an invariant on states says nothing about rates of clocks.

So "two clocks in relative motion" cannot even be formulated using P1–P6 alone. It requires extra structure: distinguishable clocks, spatial or configurational separation, and relative speed. This is already a sign that the premises cannot fix the relationship, because a relationship cannot be determined by premises that cannot state its terms. For the countermodels below, that extra structure is added only as labels, and it is labelled as added, not derived.

## 4. Derivation attempt

Start from P1–P6 and try to reach a rule relating the readings of two clocks.

**Step 1: what the premises give about time.** P2 gives a history with one first moment and an order of moments. P3 and P4 give that whenever the manifestation exists, it depends on the source. P5 says time is that ongoing dependence. Together these say that time, in the GV sense, is present whenever the manifestation exists, starting at the first moment. They say nothing about how much time a particular physical clock records.

**Step 2: clocks.** The premises do not define a clock. Suppose, as an added interpretation, that a clock is a physical process within the manifestation whose accumulated change is read as time. Then P3–P5 say the clock exists only while it depends on the source. They do not say how fast its process runs, or that its rate depends on anything about its motion.

**Step 3: the unchanged source.** P1 says the source is unchanged. If the sustaining connection is tied to the source, one might argue the connection is the same everywhere and for every clock, hence all clocks advance alike. But this does not follow:
- "Unchanged" means the source does not vary; it does not say the manifestation's processes run at any particular rate, or at the same rate in different conditions.
- P6 allows the configurations to change while an invariant holds, so an unchanged source is compatible with changing processes whose rates are not fixed by the premises.
- Even if the connection were "the same" for all clocks, sameness of the connection is not sameness of clock readings unless a rule maps the connection to readings, and no such rule is in the premises.

**Step 4: relative motion.** As shown in section 3, the premises contain no relative velocity. A rule whose content depends on relative velocity cannot be derived from premises that do not contain relative velocity, unless some other premise links the two. No such link is in P1–P6.

**Step 5: P5 under test.** Even granting P5, identifying time with the connection says what time is, not how clock rates compare. To get a rate comparison from P5, one would need the connection to come in degrees that differ between clocks in relative motion, and a rule turning those degrees into readings. P5 states neither. (The user previously set aside the word "strength" for this reason.)

**Result of the attempt.** No clock-rate relationship is derived, unique or otherwise. The premises are compatible with many different relationships, as the countermodels show.

## 5. Countermodels

Each countermodel below has the same GV content: an eternal unchanged source that loses no energy; a history with exactly one first moment; the manifestation existing at every moment of its history and depending on the source at each of them; time identified with that ongoing dependence (P5); and an invariant constraining states, here illustrated by constant total momentum of a toy pair. They differ only in the clock-rate law, which is added as an extra ingredient not taken from GV. The clocks and the relative-motion label v are also added structure, as in section 3.

| Countermodel | Clock-rate law | B's reading when A reads 6 (v = 0.6 where v enters) | Depends on relative motion? |
| --- | --- | --- | --- |
| CM1 | Galilean common time: B = A, whatever the relative motion | 6.000 | no |
| CM2 | Nonlinear, motion-independent: B = A² | 36.000 | no |
| CM3 | Special-relativistic factor: B = A·√(1 − v²/c²) (imported, **not derived**) | 4.800 | yes, moving clock slower |
| CM4 | Opposite velocity dependence: B = A/√(1 − v²/c²) | 7.500 | yes, moving clock faster |
| CM5 | Constant ratio, motion-independent: B = 2A | 12.000 | no |
| CM6 | Rate depends on the reading itself: B = A + 0.1·A² | 9.600 | no |

**Compatibility with the premises, for every countermodel.**
- **P1.** The source is the same unchanged source in every countermodel. It carries no moment index and loses no energy. None of the clock-rate laws says anything about the source.
- **P2.** Each countermodel uses a history with exactly one first moment. Checked on a discrete set (7 moments), a continuous grid (25 moments), and a dense rational set (19 moments); each has exactly one least element (section 1 of output). Both clocks start at the first moment with reading 0.
- **P3 and P4.** In each countermodel, at every moment either clock exists, the manifestation depends on the source, so the connection exists. The clock-rate law changes what the clocks read, not whether the dependence holds. So continuous sustenance holds in all of them.
- **P5.** In each countermodel, time can be identified with the ongoing dependence, since that dependence is present throughout. The identification does not say how the readings compare, so it does not exclude any of the laws.
- **P6.** In each countermodel, an invariant can hold at every moment (constant total momentum in the toy example). The invariant constrains states, not clock rates, so it does not exclude any law.

The script checks, for each law and each order type, that readings are monotone, start at 0 at the first moment, and sit alongside one first moment, continuous dependence, an invariant, and an unchanged source. All passed (section 2 of output). The script records compatibility; it does not prove the premises, and the dependence and source properties are assigned as model data, since the premises state them.

**The premises do not mention relative velocity.** Listing the terms in each premise: P1 has source, eternal, unchanged, energy; P2 has history, moments, first moment; P3 has manifestation, exists, connection; P4 has connection, dependence, manifestation, source; P5 has time, connection, existence; P6 has invariant, configurations, states. None mentions velocity, speed, position, space, metric, or clock (section 3 of output). So the premises cannot tell apart laws that differ only in how they depend on v, such as CM1, CM3 and CM4. For v = 0.0, 0.3, 0.6, 0.9, CM3 gives B/A = 1.0000, 0.9539, 0.8000, 0.4359 and CM4 gives 1.0000, 1.0483, 1.2500, 2.2942, while CM1 gives 1.0000 throughout (section 4 of output). All of these satisfy the same premises.

CM3 is included only to show that the relativistic law is *compatible* with the premises. It is not derived from them, and its compatibility gives it no support over the others.

At least two different clock-rate laws satisfy all the same premises: CM1 (both clocks advance equally regardless of relative motion) and CM3 (the special-relativistic factor). CM2, CM4, CM5 and CM6 are further distinct examples.

## 6. Verdict

**Underdetermined.** The adopted premises P1–P6 do not determine a relationship between two clocks in relative motion.

Two reasons:
1. The premises cannot express relative motion, clocks, or a comparison of clock readings, because they contain no space, velocity, clock, or synchronization structure.
2. Even when that structure is added as labels, different clock-rate laws, including Galilean common time, a nonlinear motion-independent relation, the special-relativistic factor, and a law where the moving clock runs faster, all satisfy the same premises.

Because the relationship is not uniquely derived, no comparison with established time-dilation measurements is made. Such a comparison would only be meaningful for a relationship GV actually derives.

**Observable prediction:** none follows.

## 7. What would be needed for a derivation

Not proposals to adopt, only a statement of what is missing:
- A GV definition of a clock, and of what its reading counts.
- A GV account of space or separation, and of relative motion, not borrowed from relativity.
- A rule linking the sustaining connection, or the dependence on the source, to a clock's rate, stated without reference to clock readings, so it is not circular.
- A stated way of comparing two clocks' readings.

If any of these is introduced, it should be labelled as an added premise, and the resulting law should be derived without fitting to the dilation data, then compared with it.

## 8. Limitations

- P5 is a premise under test. The conclusion holds whether or not P5 is granted, because P5 adds no rate information either way.
- The countermodels are schematic. The clocks, the relative-motion label v, and the clock-rate laws are added structure, not GV content. They show compatibility, not physical plausibility. CM4, for example, contradicts time dilation, but that is irrelevant to whether the GV premises allow it.
- "Dependence" is taken as the adopted premise; no mechanism of dependence is assumed or derived.
- Constraining transitions was left open by the user and not explored, per the instruction not to run more generic simulations. A transition rule could in principle constrain clock rates, but none is stated in the premises.
- The compatibility script assigns the dependence and source properties as model data; it checks consistency of the bookkeeping, not the truth of the premises.
- Only the listed countermodels were checked. They suffice to show non-uniqueness.
- Nothing on GitHub was modified.

## Files

- `REPORT.md` (this note)
- `clock_compat.py` / `clock_compat.out`