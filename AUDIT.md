# Prior work and a restriction on the three-probe example

Research note, December 2026. No new threshold is claimed.

## What takes precedence

[Wu and Peng, December 12, manuscript](https://github.com/zxcipo753/hu-hwang-wang-group-testing-bound-157-57/blob/8a584249f9492c7b6376982314318b81758edd27/main.tex) state optimality for every fixed ratio below $c_0=2.984575189282555\ldots$ for sufficiently large $d$. This exceeds both WEIGHTS (2.922) and NEIGHBORS (2.939). With this notebook's $a=-\log_2(1-p)$ and $b=-\log_2 p$, their $1+(b-1)/(1-a)$ equals $(b-a)/(1-a)$. Their proof changes the law of the free item left by a contraction and uses untouched components to adjust the count. The common final formula does not identify the proofs.

Their Theorem 2 includes $n\le2.95d$ for $d\ge6500$. Their Theorem 3 bounds height below by $n-O(n^{2/3}w^{1/3})$ for width $w$. Even for sublinear width this allows a saving of two tests. At $3d$ their unrestricted lower bound of $2.989366d-O(\sqrt{d\log(2d)})$ also leaves a gap.

[The December 10 working paper, Theorem 2](https://github.com/Yolanda101/minimax-group-testing/blob/0529b290dde85ed7385f4d6ac3f02b4bf45c9589/paper/entropy-bound.md) gives a weighted Kraft inequality with leaf-dependent depths. WEIGHTS §1 uses a sum of square roots with a common height and a marked-triple bonus. Weighted leaf sums already appear in the earlier work.

## Reproduction

At the [pinned Wu–Peng revision](https://github.com/zxcipo753/hu-hwang-wang-group-testing-bound-157-57/tree/8a584249f9492c7b6376982314318b81758edd27), both verify_hhw_29846.py and verify_hhw_finite_thresholds.py passed under Python with -W error -I -B and again with -O added, OMP_NUM_THREADS=1. Both stdout SHA-256 digests matched the posted values after CRLF to LF normalization. This reproduces the authors' finite checks. Their general reductions and asymptotic estimates have not been independently certified here.

[test_audit.py](test_audit.py) independently bisects $8p^3-24p^2+25p-4=0$ and checks the threshold to within $10^{-15}$. The derivative is $24(p-1)^2+1>0$. At $p_g=(3-\sqrt5)/4$, $8p_g(1-p_g)^2=1$, so $b+2a=3$. Reaching this identity alone supplies no adversary.

## A restriction on the example in “Sharp three-probe ceilings”

The ceilings 2.967275… and 2.984575… assume a unit charge on one marked triple and **arbitrary** independent exterior laws. Wu and Peng expressly distinguish this quantifier from realizability. Their displayed mask distribution on $(E,A,C)$ has support $100,000,001,011$. Thus $E$ and $A$ each occur but never together. Their disclosure uses an exterior index encoded with precisely one bit set.

**Lemma 1.** Let $Q$ be a product of independent bits of parameters at least $\rho>0$, conditioned on an increasing event of positive probability. Delete known zeros. For ORs $E,A$ with $E$ nonempty,

$$Q(E=1,A=1)\ge\rho Q(A=1).$$

Indeed choose one coordinate of $E$. Given all other coordinates, it is either forced to one or retains its original parameter. Conditioning additionally on $A=1$ preserves the increasing event. This proof permits overlapping pools. The property survives a fixed transcript of OR tests because misses fix zeros and hits impose increasing events. Adjoining an independent spare preserves it with the smaller parameter floor. A general reweighting has no such guarantee.

For the displayed law $R$, total variation from any such mask law is at least $\rho R(A=1)$ when $E$ is nonempty. Apply the definition to the function $\mathbf1_A(\mathbf1_E-\rho)$ whose range has length one. For empty $E$ use $R(E=1)$ instead. In the variable-spare example at $p_g$ with $\rho=p_g$, the two bounds are approximately 0.0693 and 0.2006.

This also excludes alternative masks achieving **both** fair second probes and complete release of the triple under the same three probes and exterior-only disclosure. A first miss at the prescribed $x=(2-p)/(4-p)$ requires nonempty $E$ at $p_g$ since the unmasked miss $n_1=(q+q^2)/(1+q+q^2)$ exceeds $x$, where $q=1-p$. If $A$ is empty, the second miss given the first hit is a mixture of $n_1$ and $q$, both above one half. Otherwise on $E=A=1$ both hits are automatic and the third probe is skipped. Even full exterior disclosure leaves the original positive triple intact under the independent reference law. That branch has positive mass by Lemma 1.

## What survives conditioning on the exact count

**Exact support test, including reuse.** After any fixed OR transcript delete known zeros, retaining known ones as singleton constraints. Write $\tau$ for the minimum size of a set satisfying the remaining positive clauses. Suppose the law has full support on the feasible size-$d$ sets. If $\tau\le d-2$, any two nonempty surviving masks can hit together. Add a representative of each to a minimum set, then pad to $d$. Thus exact mutual exclusion forces $\tau\ge d-1$. At the counting stop $\tau\le\mu\le d-B$. More generally, after $h$ further hits and $m$ distinct newly excluded positions, each of degree at most two in the starting clauses, $\tau_{\rm new}\le\tau+2m+h$ for a feasible transcript. Delete the excluded positions from a minimum set, repair at most $2m$ damaged starting clauses and satisfy the $h$ hits with a surviving member each. Exclusion therefore requires $2m+h\ge B-1$. This measures support only. One large miss could consume the budget, and even feasible intersections may be rare.

**Lemma 2 (fresh coordinates).** Let $P\ll Q$ on the same finite space, with $Q$ as above. At step $i$, choose an item $u_i$ in $E_i$ absent from all earlier observed pools and from $A_i$. Choices can depend deterministically on prior observations. Observe $A_i$ first and then whether $E_i$ hits when $A_i$ hits. If under $P$ simultaneous hits never occur at these steps, then

$$D_2(P\Vert Q)\ \ge\ -\log_2(1-\rho)\sum_i P(A_i=1).$$

Here $D_2$ denotes ordinary relative entropy in bits. Given any positive-probability history and $A_i=1$, conditioning on all coordinates other than $u_i$ leaves its lower bound intact. Thus the next hit has conditional $Q$ probability at least $\rho$ and conditional $P$ probability zero. The relative entropy of that answer costs at least $-\log_2(1-\rho)$. Sum by the chain rule and apply data processing to the observed transcript. One may pad a bounded stopping time with dummy steps. These observations are for analysis only. They need not be available to the tester.

At the CHAINS counting stop take $P$ uniform on the feasible exact layer and $Q$ the clause-conditioned product. Then $D_2(P\Vert Q)=-\log_2 Q(K=d)=O(N^{2/3}\log N)$ by the padding estimate. Consequently only sublinearly many fresh steps can realize exact exclusion with hit probabilities uniformly bounded below, for fixed $\rho$. For approximate exclusion the same proof charges the binary divergence between the two conditional hit probabilities on each history with $A_i=1$.

**Failure with reuse.** Under independent bits condition $P$ on one designated item being zero. Reuse that item as every $E_i$, with distinct independent $A_i$. Exclusion holds at every step for a single constant divergence cost. This example tests the general entropy inference, without imposing an exact count. The next question is whether repeated masking in an actual testing tree forces compensating inefficient tests. Neither lemma proves that, gives the missing triple reward, or invalidates either ceiling.

## Scope of this notebook's evidence

| Draft | Finite checks | Hand argument still requiring review |
|---|---|---|
| DRAFT, SHARP | Small pair oracle, moves and block arithmetic | General reductions and stopping |
| CHAINS | Small couplings, charges, degree-three negative control | Uniform lifting in Lemma 5.1 and general coupling |
| PATHS, TOUCH | Short path moves and probability inequalities | Unbounded path changes and entropy accounting |
| WEIGHTS | Scalar inequalities and direct assignment sums for eight restored links | Induction and simultaneous matching payments |
| NEIGHBORS | Local factors, small decision trees and obstruction | Neighbor recursion and global accounting |

Overlapping six-vertex enumerations reuse states. Their totals should not be added as independent coverage. No row certifies an asymptotic theorem.
