# Hu–Hwang–Wang research notebook

## Every boundary point from nine defectives onward

**$M(d,3d)\le 3d-2$ for every integer $d\ge9$.** Section 5 of
[the paper](paper/HHW.pdf) proves that if individual testing is not
optimal for d defectives among n items, with $0<d<n$, then it is not
optimal for $d+1$ among $n+3$. The largest n for which individual testing
is optimal grows by two or three when d increases by one. NickPlaysCrypto's (9,27) strategy
therefore already implies this family. [A second proof](BOUNDARY_FAMILY.md) uses
explicit base strategies and also gives **$M(10,30)=28$**. The [30-item tree](hhw_1030.bin.gz) is checked
on all 30,045,015 inputs. The induction uses a finite set of
smaller trees that can also be checked directly.

This work is unreviewed. The Lean proof covers only the upper bound
for nine defectives among 27 items.

## A counterexample at nine defectives

[Preprint (PDF)](paper/HHW.pdf) · [Version 1.4.0 and replication files](https://github.com/cspergel/hhw-conjecture/releases/tag/v1.4.0) · [Lean upper bound](formal/README.md)

Cite as: C. D. Spergel, *Counterexamples to the Hu–Hwang–Wang conjecture for adaptive group testing at every d ≥ 9*, v1.4.0 (2026), [doi:10.5281/zenodo.25603911](https://doi.org/10.5281/zenodo.25603911). This DOI covers all versions.

**Earlier counterexample.** NickPlaysCrypto posted [a different 25-test strategy for (9,27)](https://github.com/lefttosolve-bio/left-to-solve-biology/pull/933) on December 15, 2026, before this one. The note does not claim that 25 is optimal. That lower bound follows from [values reported by Yolanda101](https://github.com/Yolanda101/minimax-group-testing/blob/0529b290dde85ed7385f4d6ac3f02b4bf45c9589/paper/entropy-bound.md) on December 10. This repository gives a separate computation.

The Lean 4.12.0 proof establishes existence of a strategy using at most 25 tests.
Its finite computation uses `native_decide`. The exact lower bound is checked
separately by two programs. See the [reproduction and license notes](paper/README.md).

**December 23, 2026. Unreviewed computer-assisted research draft.**
[The result and proof](COUNTEREXAMPLE.md) give **M(9,27) = 25**.
The Hu-Hwang-Wang conjecture predicts 26. The [complete decision
tree](hhw_927.bin.gz) separates all 4,686,825 inputs using at most
25 adaptive OR tests. The tree alone suffices to check the counterexample.
The lower bound is separate.

~~~sh
python -B test_927.py
python -B -m unittest -v test_lower_927
~~~

The [C++ verifier](verify_927.cpp) and [tree builder](build_927.py)
provide additional checks. See [reproduction instructions](COUNTEREXAMPLE.md).
Older notes below record the investigation at earlier stages.
Their conditional reductions are unnecessary for the upper bound.

## Asymptotic research

The equality at $n=3d$ fails for every $d\ge9$. Whether individual testing
is optimal below every fixed ratio $n/d<3$ for large d remains open.
[Opening misses](REUSE_OPENING_MISSES.md) improve the conditional
return coefficient from .191423 to .179794 under the stated contact rules.

[Wu and Peng’s December 12 manuscript](https://github.com/zxcipo753/hu-hwang-wang-group-testing-bound-157-57/blob/8a584249f9492c7b6376982314318b81758edd27/main.tex) claims every fixed ratio below 2.984575189282555… for sufficiently large d, exceeding the targets here. [Earlier weighted Kraft work](https://github.com/Yolanda101/minimax-group-testing/blob/0529b290dde85ed7385f4d6ac3f02b4bf45c9589/paper/entropy-bound.md) also predates these notes. See [the audit](AUDIT.md) for reproduction details, the scope of the local ceilings, and limits on realizing their mask example.

The [neighbor argument](NEIGHBORS.md) targets 2.939 for sufficiently large d. Section 6 exhibits a 27-item obstruction to reaching 2.94 with the same two parameter inequalities. Section 7 describes independent finite attacks on the weighted lemma.

The [reuse note](REUSE.md) derives a lower bound of about 6% on simultaneous mask hits for a specific sequence of nearly balanced two-test blocks, allowing adaptive item reuse under the stated entropy hypothesis. The [three-probe note](CUT.md) converts this to a conditional depth bound at a common cut, with explicit penalties for hidden masks and items tested again before that cut. No unrestricted gain is established.

Two follow-ups study these penalties. [Rolling contractions](ROLLING.md) allow components to be charged at different times along a sequence of minimax reductions. [Sharing the count change](RESERVOIR.md) uses free items at a common cut. Its section 5 gives a conditional coefficient of 0.0709674 per qualifying block with two free items per retained pair, before disclosure and retesting losses. The hypotheses are stronger than in the arbitrary-exterior comparison. This is a local reward in bits, not a new ratio of population to defectives.

[Section 6](RESERVOIR.md#6-why-the-three-listed-payments-alone-fall-short) also gives a ceiling for just these three payments. Even with full pair credit and the hypothetical variable-spare local price on surviving triples, this score is below the golden-point requirement. Further progress needs a different payment or a change in the model.

The [disclosure note](DISCLOSURE.md) studies an additional cost from subsequent tests. When the first two probes reuse the same exterior item, it gives 0.098435 per qualifying block before the stated retesting and disclosure penalties. This clears the local target for a restricted pattern. The note also reduces the near-balanced two-probe masks to shared or distinct singletons up to a negligible fraction. The frequency of these patterns in optimal trees is unknown.

[Delayed disclosure and first returns](RETOUCH.md) gives a family where the original cut payments are vacuous. In a restricted shared-item protocol, a miss on a later query can instead expose an isolated pair. With twelve free items per retained pair and negligible losses the resulting local coefficient is 0.0878795. There is no proof that optimal trees satisfy those assumptions.

[Pooled tests](POOLS.md) explains how one large query defeats the raw first-return rule and gives a revised argument. It charges for private observations and preserves components skipped after a hit. Triples still waiting at the cut can still lose their credit.

[Distinct exterior masks](DISTINCT.md) gives a different route without free-item redistribution. For a single live first mask item excluded from the second mask, an average first-miss rate of at least 47% gives a local coefficient above 0.0880703 before losses. The estimate needs enough later queries assignable to individual blocks. The rolling version avoids a common cut but changes the tree being measured. Neither establishes a bound for arbitrary strategies.

[Terminal accounting](TERMINAL.md) follows distinct-mask blocks to identification. It bounds the expected number still open at the end by the initial divergence divided by $-\log_2(1-p)$. It also gives an explicit correction when one query serves multiple blocks. This replaces the disjoint-assignment assumption with costs for collisions and third-member contacts. No general upper bound on those costs is known here.

[Grouped returns](GROUPS.md) handles repeated first-return groups of up to three and second-return groups of up to two in the distinct-singleton setting. Under the specified opening rates, the coefficient before exception costs is 0.0880436 per block. Mixed groups, other contacts and the availability of the openings remain unresolved. Section 6 gives a counterexample to extending the same payment to three simultaneous second returns.

[Joint return accounting](JOINT.md) uses one price at both stages. Under its live-mask and opening assumptions it covers all nine mixtures of up to three returns. Section 7 also handles arbitrarily large pure second-return pools by inspecting groups of three and paying the entropy of the extra observations. The local coefficient remains 0.0880436 before exceptions.

[Four and five first returns](FIRST.md) extends that calculation to pure first-return queries through size five using a rational certificate for shared masks. Six disjoint triples can violate the local inequality. Section 5 constructs repeated failures at seven even with asymptotically balanced openings in a feasible, possibly nonoptimal prefix. Larger groups, third-member contacts and the prevalence of the opening pattern remain unresolved.

[Private groups of four or six](BATCH.md) resolves the repeated seven-return example by charging only part of a pool on a hit. It handles heterogeneous product groups, some shared masks, and later pure second returns with either label. General adaptive dependence is still open.

[The entropy bound for large pools](PINNING.md) removes the independence assumption for sufficiently large pure first-return queries at an aggregate cost that vanishes as the size cutoff grows. It leaves intermediate widths unresolved. The explicit cutoff is very large.

[Omitting positive answers from the comparison law](OMIT.md) gives an alternative aggregate rule for real nonopening queries touching at least 92 active registrations, including mixed and third-member contacts. It keeps the real answers and charges for the changed comparison law. The remaining exception counts and global endpoint are unresolved.

[Local surplus accounting](LOCAL.md) sharpens the omission rule to 38 qualifying first returns or 57 arbitrary active contacts under the same opening hypotheses. It retains .0877766 per opening before exceptions, leaving a narrow margin.

[A joint-miss criterion](MOMENT.md) handles dependent pools using two moments. A feasible mixture defeats all sequential private OR splits with the stated first-stage price for every width from seven onward. Its compatibility with frequent balanced openings in optimal trees is unresolved.

[Fair auxiliary tests and an edge martingale](GATE.md) realizes the difficult seven-member mixture after near-balanced openings, with asymptotically fair intervening tests. In a product opening model the conditional reach has a sharp upper bound of about 2.75% for a fixed candidate before direct mask or member contacts. The construction starts from a preconditioned history.

[Root analysis](ROOT.md) reduces a first counterexample to three normalized second-query shapes using Leu's equivalence. It gives an upper bound on long disjoint-hit paths and removes the prescribed rates from a conditional opening estimate. The linked-triple result in §IV is separate from that estimate.

[After two positive answers](THREE.md) keeps one triple intact in the prefix bound. In every normalized opening the third query takes at most one item from each earlier pool. The draft lists 27 remaining third-query types and restrictions on the fourth query.

[Replaying multiple positive tests](REPLAY.md) removes the four-item second query, leaving two normalized second-query shapes and 14 third-query types. It also gives an arbitrary-depth certificate and a sharp barrier for counting disjoint triples. The earlier THREE menu is superseded.

[First-touch labeling](PACKETS.md) gives a lower bound for simultaneous positive triples near 1.270715 defectives per triple. It excludes the long disjoint-triple counterpolicy from REPLAY, including arbitrary continuation tests. [Forcing returns](BALANCE.md) applies it to a rolling minimax adversary with arbitrary free query sizes. [Which revisits are forced?](REVISITS.md) handles the first link between two ordinary triples, visits to shared centers and several other return types. It leaves a quantitative alternative between fallback moves and surviving triple-plus-pair components. All three arguments are unreviewed.

[Center-first tests](CENTERS.md) strengthen that tradeoff, adding two triangle reductions and a conditional way to cover the four-item deficit. [Large networks](NETWORKS.md) gives a separate terminal estimate for arbitrary-size networks with disjoint pair links and controlled overlaps. The reserve and count requirements are explicit. Neither draft closes the general adaptive case.

[Recursive tree payments](TREES.md) addresses all seven small tree shapes at the original Gibbs mean, conditional on the one-sixth reserve. [Wing-first tests](WINGS.md) changes the rolling strategy and handles unpadded fresh contacts, leaving sparse padded queries and fallback moves. [Finite plateau](PLATEAU.md) excludes the offset-six plateau through row 12 in the first-failure setting. These are unreviewed arguments with distinct hypotheses. [Rolling link networks](BRIDGE.md) now combines the wing argument and a terminal network bound for disjoint triple vertices with evolving links. It accounts for exposed endpoints and the count shift. Padded tests and other fallback moves remain open.

[Old padding](MASKS.md) narrows the terminal losses to three sparse patterns using a public-history comparison. [Independent padding](CONTINUATIONS.md) handles these patterns when the extra items are still independent under the stated comparison law. Both are unreviewed. Dependent padding and earlier rolling fallback moves remain unresolved.

[Sources of dependent padding](SOURCES.md) proposes a way to pay for arbitrary dependence on exterior items, and a disjointness condition for the remaining near-balanced misses. The condition applies to an auxiliary rolling experiment and does not imply independence. This argument is unreviewed.

[RECYCLING](RECYCLING.md) defers the count split after two fresh singleton M contacts. Under the proposed comparison, a pending group can pay for a sparse test even in a disjoint batch. A separate ordinary–M rule protects both blocks on unpadded singleton contacts. Choosing misses in reverse order raises the conditional packing bound to .0034H. Intervening examinations, other unprotected sources and rolling fallback remain open. See [test_recycling.py](test_recycling.py).

[SETTLEMENT](SETTLEMENT.md) replaces the pending groups in that comparison with immediate joint assignments. It proposes a shared rolling counter, charges at most .800 per remaining fallback, and raises the conditional disjoint-miss guarantee to .00486H when R is at most .0001H. Repeated fallbacks and the unprotected sources created by some assignments remain open. See [test_settlement.py](test_settlement.py).

[QUEUE](QUEUE.md) proposes an aggregate .583 charge per wing fallback, down from .800, and defers the assignment of extra prepaid M patterns until eligible sparse attempts. For R at most .0001H the proposed packing guarantee becomes .00536H. The argument leaves repeated endpoint creation and later reuse of discharged patterns open. See [test_queue.py](test_queue.py).

[SHIELD](SHIELD.md) uses a ten-block wing–pendant distribution and protects the eighth discharge of each large M-only batch. A degree-specific reserve lowers the aggregate wing charge to .558 and increases the dangling-deletion allowance to .156. The conditional packing bound is .00542H. The earlier seven discharges may still supply padding. See [test_shield.py](test_shield.py).

[LINEAGE](LINEAGE.md) proposes a structural restriction on chains of sparse misses. An ordinary sparse miss leaves clean residual positions. Before a later miss can charge one of them, an intervening positive observation must have touched it. The rule limits each such observation to four charges. Sources from outside these births and frequent small positive tests remain open. See [test_lineage.py](test_lineage.py).

[RESTART](RESTART.md) proposes that a test involving only clean residual groups cannot supply a new unpaid source. Each mixed positive observation supplies at most two selected charges under the revised policy. The combined supply of outside sources and mixed tests is still unbounded. See [test_restart.py](test_restart.py).

[FOREST](FOREST.md) proposes a generation bound on the ancestry of sparse misses. For each fixed depth the expected tail contracts by a factor of .960 up to sublinear error. In the low-fallback regime this forces more than .00179H expected root misses using the separate aggregate valuation. The supply of new roots and high rolling fallback are unresolved. See [test_forest.py](test_forest.py).

[RENEWAL](RENEWAL.md) counts both positive and negative attempts. It limits propagation through one child per hit block and repeated use of free descendants for wing attempts. Under low fallback the draft requires more than .00030H expected exceptions. Other reuse, posterior changes and high fallback remain open. See [test_renewal.py](test_renewal.py).

[TRANSFER](TRANSFER.md) proposes a first-reuse estimate allowing evidence from other tests to change a mask's probability. It also relates Jung's finite two-triple reduction to REPLAY and counts the next two decision families. Repeated examinations and high rolling fallback remain open. See [test_transfer.py](test_transfer.py).

[CHOICE](CHOICE.md) gives a two-cover contraction, a conditional offset-five bound through eight defectives and exclusions for the fourth query at 26 items. Its separate comparison estimate allows arbitrarily many examinations before a source supplies one child. Multiple children and high fallback remain open. See [test_choice.py](test_choice.py).

## Earlier drafts

The [square-root weight draft](WEIGHTS.md) proposes 2.922 for sufficiently large d. It gives a weighted decision-tree lemma and matching estimate. The [first-contact argument](TOUCH.md) proposes 2.917 for sufficiently large d. It uses a reference probability law on the decision tree to handle isolated triples. The [path-weight draft](PATHS.md) proposes a bound of 2.901 for sufficiently large d. It changes one move and uses the coupling and stopping argument from the preceding draft. The [pair and triple draft](CHAINS.md) targets 2.836 for sufficiently large d. It gives an adversary and coupling lemma. The [earlier argument](SHARP.md) targets all fixed ratios below approximately 2.801217 for sufficiently large d. Read it with the adversary and stopping proof in the [initial 11/4 draft](DRAFT.md). Neither a priority claim nor a certified result is intended.

For n items with exactly d defectives, M(d,n) is the minimum worst-case number of adaptive, noiseless OR tests needed to identify the defective set. The conjecture asks whether M(d,n) = n−1 for d < n ≤ 3d.

## Reproduce the checks

From this directory, using Python 3.10 or newer with no external packages, run

```sh
python -m unittest -v
python counts.py
python test_transitions.py
python test_sharp.py
python test_chains.py
python test_paths.py
python test_touch.py
python test_weights.py
python test_redteam.py
python test_neighbors.py
```

The tests check exact generating polynomials, rational bounds on logarithms, a small minimax oracle for isolated pairs, and the proposed local accounting. The block generator covers 57 labelled slot patterns (31,064 assignments including repeated isomorphism types). The path audit covers 2,044,488 moves on 15,703 six-vertex configurations (2,160 extensions). The pair and triple audit covers 15,703 six-vertex configurations and 2,046,648 local moves. The earlier triple-only audit covers 816 labelled hypergraphs on six vertices and 115,676 move choices. It checks charges and degrees independently of fixed-count feasibility. These are finite checks. They do not certify the general proof.

## Review priorities

Start with sections 3–4 of NEIGHBORS.md and section 1 of WEIGHTS.md. Check the neighbor recursion, seven-mark subquery and isolated pair contraction. The latest draft does not require the directed matching repair or the KL argument.

1. Check the weight changes when removing clauses breaks long paths or opens cycles.
2. Audit the conditional coupling in CHAINS and the degree-one neighbors in NEIGHBORS.
3. Check the passage from a tilted distribution to an exact count of defectives.
4. Determine how exterior item reuse affects the entropy bound in AUDIT.md.

The original negative-answer rule for two members of the same triple failed the charge test. The draft uses a positive answer in this case. The failed inequality is preserved as a regression example.
