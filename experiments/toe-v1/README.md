# The God Variable · TOE v1.0 research notebook

**Sandboxes 01–60 · December 2026 · Exploratory mathematics**

Can relationships alone determine the state of a switch, make lost information recoverable, or require motion? The strongest positive result here concerns **which evidence forces a unique reconstruction**. A comparison of two states gives no law that moves a system between them. The physical origin of a transition remains open.

TOE v1.0 names this notebook series. It makes no claim to a completed theory of everything, physical confirmation of GV, or changes to the existing hardware and benchmark verdicts.

[Browse all 60 experiments](INDEX.md) · [Check file integrity](SHA256SUMS) · [Inspect the independent calculation](verify.py) · [Evidence ledger](../../evidence/evidence_ledger.json)

## Start with a counterexample

In [Sandbox 58](viewers/GV-Sandbox-58.html), start with **Four suffice** and select **Swap one**. Four descriptions can force the entire family. Exchanging just one can leave two possible answers. Even eight descriptions sometimes leave ambiguity. Which facts survive matters as much as the count.

To try a viewer, download its raw HTML and open it locally. Each file contains its own data. The corresponding ZIP contains the experiment materials. The index links both for every sandbox.

## What changed over the series

| Runs | Question | What survived scrutiny |
| --- | --- | --- |
| 01–06 | Can a static pattern encode a clock? | Correlations can label positions in a pattern. A clock reading, a selected geometry and actual elapsed time are separate claims. |
| 07–12 | Can maintenance, resilience, exchange or conflict start motion? | Compare the allowed structures with the assumptions selecting loops, nonzero differences and trajectories. An admissible pattern supplies no trigger. |
| 13–19 | Does a source require a second role, a path or accessible energy? | Self-relations and distinct participants require different assumptions. Possibility, an open path and a realized transition must be evaluated separately. |
| 20–27 | Can zero be excluded? | A constraint can exclude a particular zero. Exact balance can coexist with nonzero local values. Instability alone gives no departure from an exact static solution. |
| 28–34 | Can relations force a number or a direction? | Particular finite rules select sizes and distinguish positions. Neither four dimensions nor a universal seven follows. An identifiable middle need not pick an earlier end. |
| 35–43 | Can winding, overlap and records define an arrow? | Reconstruction depends on what an encoding retains. Reversing labels and testing alternatives distinguishes relational information from an assumed history. |
| 44–52 | Can a framework exclude its own absence? | The empty domain, an empty assignment and an existing switch reading zero differ. An external description of absence does not establish actual existence. |
| 53–56 | Can relations require participants and completion? | An indivisible split is binary when every intermediate partition is allowed. Restricting admissibility changes the answer. Pairwise overlap can fit a triangle or a star. Mandatory coverage in 55 selects three roles per side as its only nonempty solution. Removing coverage in 56 admits unbounded examples. |
| 57–60 | Does recoverability force direction or motion? | The model has an exact boundary and asymmetric information order. It also admits a static labeling. No physical transition was derived. |

## The four-role model and its limits

Four roles admit 13 partial groupings after excluding all-together and all-separate. A family must distinguish each pair somewhere. For two represented groupings it must include their common refinement and common coarsening whenever the result is partial. Those assumptions leave **275 families**.

A fragment supplies trustworthy positive evidence. Missing entries are unknown. A candidate is any admissible family containing the fragment. Since the full family always fits, a unique answer can only be the full family. Smaller originals cannot be uniquely identified by this evidence convention alone. Giving a size hint changes the problem.

| Sandbox | Result and control |
| --- | --- |
| [57](reproduction/GV57-Reproduction.zip) | Of 1,266 single-omission trials, 645 force the omitted fact without a loss hint. Only 13 recover the entire family. All 13 have the same full source. |
| [58](reproduction/GV58-Reproduction.zip) | 5,832 of 8,192 fragments are unique and 2,360 ambiguous. There are 8,760 one-description boundary edges. Losses of zero through four always allow recovery of the full source. Five through nine depend on the pattern. Ten or more never suffice. Removing either closure rule permits failure after one omission. |
| [59](reproduction/GV59-Reproduction.zip) | The 331 distinct candidate sets have 1,139 immediate order links. The endpoints have 13 and 43 neighbors, ruling out an order-reversing bijection. A comparison can be read either way. No preferred motion follows. |
| [60](reproduction/GV60-Reproduction.zip) | After dropping the arrows, a five-cycle rules out a two-coloring **only under the extra condition that neighbors differ**. A static three-coloring satisfies every link. A failed binary assignment does not supply dynamics. |

The counts describe enumerated cases. No probability measure, timing data, sensor trace or measured GV constant enters these results. A potential third physical state remains speculative. The next test is whether any such three-way distinction survives the removal of the neighboring-difference condition.

## Reproduce and challenge

From the repository root with Python 3.11 or later, run:

```bash
python experiments/toe-v1/verify.py
```

This checks all 120 file hashes and archive integrity, parses the Python sources, independently recounts the four-role recovery boundary, and checks the archived five-cycle and three-label witness. It does not execute every historical experiment.

For a deeper check, unpack one ZIP into a fresh directory and follow its README or source header. For example, the last sandbox can be rebuilt with:

```bash
work=$(mktemp -d)
python -m zipfile -e experiments/toe-v1/reproduction/GV60-Reproduction.zip "$work"
(cd "$work" && python run.py && python witness.py && python verify.py)
```

Some earlier notebooks use NumPy, a C++ compiler, Node.js or Graphviz. Early viewers 01–12 were rebuilt from the working files for this edition. Runs 01–06 were packaged with their available scripts and runs 07–12 with their plans and outputs. The remaining ZIPs preserve the prior research bundles. Early titles are normalized in the index. The standalone viewers can be used even if an older build script assumes its original working directory.

For criticism, identify the exact sandbox, hold its assumptions fixed and supply a counterexample or an independent count. For a changed rule, document the change and report both outcomes. A physical claim would require a separate prospective test against ordinary explanations.
