# Delaying pair contraction forces mixed tests in the original tree

Unreviewed local research draft. The argument uses the isolated-pair lemma in DRAFT §1, the estimate in PACKETS §§1–5 with independent exterior data, and the threshold results in [Section 5 of the project paper](https://doi.org/10.5281/zenodo.25612611). The opening and control argument adapts BALANCE in the project and the local LITERAL and JUMP notes. No priority claim.

## Statement

Let N(d) be the last population size for which individual testing is optimal, m=N(d), n=m+2, H=floor((n−2d)/16)≥10. Suppose N(d+1)=m+2. In **every** depth-at-most-n−1 strategy with d+1 defectives on n+1 items there is a literal path prefix with

    .95 R ≥ .00039 H − O(1+sqrt(n)+log(n+2)).

Here R counts specific mixed queries. After deleting fixed goods, each such query involves at least two live labels, touches a retained positive triple or four-set, touches each such group in at most one label, touches no pending pair, and has at most three free labels. Fixed defectives never occur in these queries. The marks and the choice of path are defined below. Each R destroys one distinct retained group. The group may be a restriction of a larger query. The bound concerns neither all paths nor a static partition of labels.

The same conclusion holds in every depth-at-most-n−3 tree at (d,n). In particular, at a sufficiently large first strict failure (d+1,3d+2) following the established boundary failures, m=3d−1 by the step law, so n=3d+1. The coefficient of d in the lower bound on R is then .00039/(16·.95) before lower-order terms. This eliminates a large number of free pair queries as a sufficient escape from the earlier path argument. It does not exclude large R. The asymptotic error gives no useful finite conclusion at d=13.

## 1. How to charge a pair without leaving the given tree

Keep disjoint positive pairs, triples and four-sets, fixed labels and otherwise free labels. Only their global defective count is specified. Count each pending pair as **one reserved defective and one virtual free label**. Use k for remaining defectives minus the reservations, F for ordinary free labels plus the virtual ones. Virtual labels cannot be selected in a new free query. Count T as the number of charged actual tests plus the number of pending pairs, with a starting offset below.

Whenever a pair is required positive, its creation test earns two units including the pending credit. The first subsequent query touching just one member of any pending pair can be answered yes by fixing that member defective and releasing its partner. Choose just one pair even if many are touched. One actual test has occurred, one pending credit has been redeemed, and T,k,F are unchanged. Untouched pending pairs remain symmetric. Skip forced queries containing an entire mark or a fixed defective, and empty queries after deleting fixed goods. Do not charge these skips. This accounting is conservative.

At any comparison point, the remaining height is at least the number of still pending pairs plus the height of the problem on k defectives with F free labels and the remaining marks. Indeed contract all pending pairs by the isolated-pair lemma. Outside constraints are upward closed before the total and the allocations below leave goods. Conversely a feasible assignment of this contracted state lifts by inserting one defective per pending pair. These comparisons never dictate the next query. Between them every move follows the answer in the supplied tree. Releasing a partner loses no history constraint because the fixed label witnesses the positive pair. A skipped forced test remains forced on every subsequent restriction.

In the original tree, after forced skips the first query cannot be a singleton. A miss would leave (d+1,n) costing n−1. Require a pair inside its hit. Now k=d, F=n including one virtual label, and subtract two from T permanently, so T starts at zero. The budget for T plus contracted residual height is n−3. For the reduced tree start directly at T=0,k=d,F=n with no pending pair or offset.

## 2. Moves

Put h,b equal to the numbers of active triples and four-sets, μ=1.270715, and define

    D=k−F/3−μh−4b/3,       D₀=d−n/3 ≥ −2/3,
    W=T+2k+F/3+.00039h+.4435b−n.

The initial W is 2D₀. First handle forced tests and pending pairs as above. Apply the following free-subset priorities even with other queried labels present.

* In the opening require three ordinary free labels positive whenever available. Count G until G=H.
* During correction require a pair of ordinary free labels positive whenever available. Count Y.
* In the final phase require four ordinary free labels positive whenever available. Count B.

Otherwise if at least two queried labels are in a common triple or four-set, replace that mark by their pending positive pair, releasing all other members. Count Q. If the remaining query is a singleton in a mark, take a miss. A triple leaves a pending pair (X), a four-set leaves a positive triple (Z). In all other queries touching a mark, fix one queried marked member defective and release the rest of its group (R). All other queried labels are unrestricted on that hit. Queries on free labels alone below the phase priority use the rules in §§3–4.

For reference, the exact changes follow from the definitions. The W column gives lower bounds where rounded.

| Operation | ΔF | Δk | ΔD | ΔW |
|---|---:|---:|---:|---:|
| Free miss of size i | −i | 0 | i/3 | 1−i/3 |
| Free singleton hit | −1 | −1 | −2/3 | −4/3 |
| Free pair hit | −1 | −1 | −2/3 | −1/3 |
| Free triple hit | −3 | 0 | 1−μ | .00039 |
| Free four-set hit | −4 | 0 | 0 | ≥.11 |
| X | 1 | −1 | μ−4/3 | ≥.33 |
| Z | 0 | 0 | 4/3−μ | ≥.55 |
| Q from size s | s−1 | −1 | m_s−1−(s−1)/3 | ≥.55 |
| R from size s | s−1 | −1 | m_s−1−(s−1)/3 | ≥−.444 |

Here m₃=μ and m₄=4/3. Q earns two units, R one. X fixes a good and reserves a defective. T increases by two on X even if the surviving pair is never queried again. Z is possible only in the final phase.

## 3. Opening and correction

On free queries below the priority take misses. Write a for the number of opening singleton and pair misses, g≤2a for their goods, and S for correction singleton misses. Enter correction only if D>0 at G=H. Exit at the first D≤0.

Throughout these phases after the first creation,

    a+S+X+Q < G+Y.

Indeed write r=G+Y. At first equality the surviving triple count is G−R−X−Q. Restrict these marks to positive pairs and contract. The prefix plus pending credits plus these additional contractions equals

    G+2Y+a+S+2X+2Q+R+(G−R−X−Q)=3r.

Exactly r defectives and at most g+S+X≤2r goods have been removed. With r<d, N(d−r+1)≥m−3r+3=n−3r+1 by the upper step bound. The step criterion gives M(d−r,n−3r)≥n−3r−2. Padding now contradicts budget n−3. For r=0 an initial free miss of size one or two is impossible by M(d,m)=m−1. Pending redemptions change none of these counters.

For the range check, H≤(d+2)/16 and in correction

    D ≤ D₀+(2a+S−2Y)/3 ≤ D₀+H−Y/3.

The last inequality uses a≤H and S≤H+Y. Thus immediately before any correction move Y<3D₀+3H. Even including one proposed move, r≤3d−n+4H+1<d since n−2d≥16H. In the opening r≤H. The comparison at equality is feasible because n−3r>d−r and every uncontracted mark admits a positive pair restriction. While the strict inequality holds the same construction works, with enough free choices for multiple inputs. Specifically the contracted unrestricted population is at least n−3r on d−r defectives. Each such assignment lifts to the proposed state. This also justifies testing the first equality before assuming the proposed outcome feasible. Finiteness of the tree and the bound on Y force both phases to finish.

For later use, in both phases F−6D starts at 3(n−2d) and loses at most 3 per G, 6 per opening miss and 3 per S. It gains 3 per Y. The mark removals only increase it. Since a+S≤H+Y, the total loss is at most 9H. If correction occurs its exit D lies in [−2/3,0], hence F−6|D|≥39H−8 there. If no correction occurs, F≥n−6H and |D|≤2/3+.271H+2H/3 since at most H marks were removed. Using n≥3(n−2d)−4≥48H−4 gives F−6|D|>60 in either case.

At entry to the final phase,

    W ≥ .00039 H + .33 X + .55 Q − .444 R − O(1).

Without correction use W directly. With correction use W−D/2 from the very start. Its initial value is 1.5D₀≥−1, pair hits preserve it, small misses do not decrease it, and the other changes in D are nonpositive. Use the bounded exit discrepancy.

## 4. Final phase

Stop at F≤6|D|+60. Until D first reaches zero or above, take all free misses of size at most three. From that crossing onward use separate counters on the respective all-free queries.

* Singletons repeat miss, miss, hit.
* Pairs repeat miss, positive pending pair.
* Triples start a counter at zero. At nonnegative counter take a hit and add 1−μ to the counter. Otherwise miss and add one.

These counters do not advance on other operations. Each has nonnegative cumulative W change. Their combined D change from the crossing is between −1 and 3. The upper bound uses 2/3, 2/3 and 1 respectively. Consequently the entry estimate continues to hold with cumulative X,Q,R and with .55 Z+.11 B added.

Each move has |ΔD|≤1 and decreases F by at most four. Up to and including the stop F≥6|D|+50. Assign floor(μh) defectives among triples and floor(4b/3) among four-sets. The contracted free total is then r'=F/3+D+ε with 0≤ε<2, strictly between zero and F. There are multiple assignments, which lift through all pending pairs. Therefore the prefix reaches the stop.

## 5. Terminal depth

By the packet estimate with independent exterior data as in LITERAL.md, contracted residual height plus T is at least n+W−L−E, where E=O(1+sqrt(n)+log(n+2)). Contract pending pairs before imposing any auxiliary subtotals. Use the full global exact-count family in the packet argument. The only loss L needed is the free-layer cost 2r'+F/3−log₂ binom(F,r'). At positive or zero D, F=6D+O(1) so L≤2D+E by the near-half layer. At negative D the binary entropy bound in LITERAL.md gives L≤.492|D|+E. Combine errors into E below.

If D reached zero or above during the final phase (including its entry), its first such value is at most one. Thereafter

    −1−.063X−(2/3)(Q+R) ≤ D ≤ 4+.063Z.

Hence both loss bounds are covered by the mark surpluses and an additional .328R+E. This gives W−L≥.00039H−.772R−E. The same lower bound holds if no crossing occurred but correction was performed, because D began this phase at least −2/3 and only X,Q,R can lower it before crossing.

It remains to consider no correction and no crossing. Put C=2/3+.271H+.063X+(2/3)(Q+R). Then |D|≤C and at most 3C free labels have been removed by final-phase misses, since every such label raises D by 1/3. All other final operations except B release labels or preserve F. Thus

    n−6H ≤ F+3C+4B ≤ 9C+60+4B,
    B ≥ 1.89H−.142X−1.5(Q+R)−17.

Here n≥16H. Substituting this into W and using L≤.492C+E gives

    W−L ≥ .00039H + (.11·1.89−.492·.271)H
          + (.33−.11·.142−.492·.063)X
          + (.55−.11·1.5−.492·2/3)Q
          − (.444+.11·1.5+.492·2/3)R − E.

All three additional positive coefficients exceed zero. The last cost is .937 per R. In every case the budget n−3 implies the stated inequality.

## 6. A consequence stated purely in terms of the test transcript

Some input follows a path with R disjoint **pairs of test indices** (Aᵢ,Bᵢ) and R distinct defective labels xᵢ. Order these pairs by increasing Bᵢ. In the original physical queries, before deleting any fixed goods, the following hold.

* Aᵢ precedes Bᵢ, both answers are positive and both pools contain xᵢ.
* The Aᵢ pool has at least three labels, of which at least two are absent from Bᵢ. The Bᵢ pool contains at least two labels.
* If j>i then Bⱼ does not contain xᵢ. Thus the binary incidence matrix on the B rows and x columns is upper triangular with diagonal ones.

Indeed choose an input in the nonempty restricted family at the stop. For Bᵢ use the mixed return and for xᵢ the member fixed defective there. For Aᵢ use the query that created its mark, tracing a triple produced by Z back to the original four-set. At least three members remain immediately before the return and it touches exactly one of those. A creation and an R are mutually exclusive, no group has two returns and no later R can contain a previously fixed defective. These facts give the stated witnesses, even if the tester uses arbitrary padding. Disjointness concerns indices only. The two physical pools could be nested.

## Remaining obstruction

Only R enters on the right of the final bound. This does not say that R can be made rare. In particular a tester may deliberately mix one member of an earlier positive triple with new labels. The proof also depends on the deferred-label lower bound in PACKETS. Its asymptotic error must not be used as a numerical exclusion at small d.

