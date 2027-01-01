# Counting unresolved pooled hits

Unreviewed AI-assisted research draft. We strengthen
[Network prices](NETWORK_PRICES.md) by counting what happens
to all pooled hits, even those that leave live clauses at
identification. The asymptotic conjecture remains open.

## 1. Result

Use the same early cut, continuation, product law Q and
exact-layer law as [Early prices](EARLY_PRICES.md). Use r,l,
N,m_w,M and first contacts as in Network prices. The following
table replaces its table. A counts misses forcing no label,
excluding the shortening configurations in section 5. B counts
misses forcing one label with the indicated additional clause
count l. Both exclude first contacts with cut triples.

| width | A weight | B weight | l allowed in B |
|---|---|---|---|
| 2 | .55 | .19 | 1,2 |
| 3 | .98 | .48 | 1,2,3 |
| 4 | 1.05 | .46 | 1,2,3,4 |
| 5 | .56 | 0 | none |

With probability 1-O(1/G), the weighted sum in the table
is at least

    S + max(M+.33t, .002 G) + .01 N
      + sum_{w>=6} (.6 + w-6) m_w - O(sqrt(G ln G)).          (1)

In particular width five can contribute here only when no
label is directly forced. The estimate does not rule out
fresh tests or all tests shortening earlier clauses.

## 2. The terminal graph

As in Network prices keep each hit index separately. Process
all singleton implications immediately. Omit empty tests and
tests hitting fixed defectives. Let P count the initial t rows
plus all continuation hits of reduced width at least two.
Let k be the number of actual defectives still unfixed at the
leaf, and u the number of uncovered goods. Fixed here means
fixed by a singleton hit or by a clause becoming a singleton
on a miss. In particular k can be positive at identification
on the exact layer.

We claim k=O(sqrt(G ln G)) with probability 1-O(1/G).
First u=O(ln G) with that probability by the leaf additions
argument of [Posterior pairs](POSTERIOR_PAIRS.md). For every
live clause containing only defectives choose two of them
and join them by an edge. Such clauses have size at least two.
On the k unfixed defectives this graph has at most t+H=O(G)
edges, H the continuation height. For k>0 it has an independent
set of size i>=k^2/(k+2(t+H)). Take vertices preceding all
their neighbors in a random order and use Cauchy-Schwarz
on the sum of reciprocal closed neighborhood sizes.

Turn the u goods defective and vary all i chosen bits freely.
Every live clause holds by a new defective or by one endpoint
of its edge. Retired hits have fixed witnesses, and no miss
is touched. Thus the Q mass of the leaf is at least

    z^u p^(-i)

times that of its exact word, where p=z/(1+z) and z is the
cut odds. These families are disjoint across leaves. The
exact layer has Q mass at least 1/(K+G+1), so by Markov
the displayed factor is at most G(K+G+1) except with
probability 1/G under the exact layer. Both p,z are bounded
away from zero and one. The bound on u gives i=O(ln G),
proving the claim. Conditioning on the cut triples is valid
because they too are retained or have fixed witnesses.

Write m for the number of misses, H<=K+G-t-S-Y0 as in
Network prices. The number of singleton hits is K-k-sum r.
Hence H+t>=m+P+K-k-sum r. With E=sum_misses(w-1),

    S+Y0 <= E+u-P+sum r+k.                                   (2)

This counts every pooled hit even after repeated shortenings.
In fact P-sum(r+l) counts the indices retired by singleton
hits or left live, with multiplicity. Neither kind was
charged in the original l bound.

## 3. A probability estimate for many simultaneous implications

In the notation of Network prices, put q=1-p and R=1/q.
Let d0=max(r-l,0) at a proposed miss. Its probability c
conditional on history under Q satisfies

    c <= R^(-w) / max(1+q sum_y p^a_y, (1+q)^d0).            (3)

The first term is (3) there. For the second, choose one
forcing clause per forced label. For each of the remaining
l retired clauses reserve one forced label it contains.
At least d0 forced labels remain unreserved. In (4) there,
vary any subset J of those d0 labels. All extra clauses
remain satisfied by the reserved labels, and each released
forcing clause can be met by one queried label. The joint
probability of the required outside hits is at least p^|J|,
even with shared queried labels. Summing q^|J| proves (3).
Hypothetical counts need only be computed for possible
misses. On impossible misses use multiplier at most one
on the certain hit.

## 4. Combining three inequalities

Use weights a=.38 for the depth price, b=.30 for (2),
and e=.32 for Network prices (2). Put h=a+b=.68.
The key is to include b times the continuation pooled hits
in the depth price. Indeed adding b(P-t) to a times the
actual continuation length charges h per pooled test minus
b per pooled miss, and a per singleton test.

Here are details of the probability step. Put
s=sqrt(ln(G)/G), F_s(x)=ln(1+(exp(s)-1)x)/s. On ordinary
tests use the multiplier of Miss prices with parameter
s times the test charge (h or a) and inverse miss bound
x from (3). That is, divide by exp(s times charge) on
both answers and multiply on a miss by
1+(exp(s times charge)-1)x. Conditional expectation is
at most one. Write price for charge times F_(s times charge)(x).

On first contacts of widths two through five with r<=l
use instead x=((1+.38*.501)w-e)/h and divide by
1+1.15(exp(sh)-1) in place of exp(sh). This works since
.791 x/1.495^w < 1.15 by the first-contact estimate of
Early prices. There are at most t such contacts.

Multiplying, using the leaf factor R^u and applying Markov
as in Early prices gives, except with probability 1/G,

    a H + b(P-t) + .15 h t >=
        sum_misses price - b sum_{pooled misses} 1
        + u ln(R)/s - O(sqrt(G ln G)).

For the sign of the pooled-miss term, the counted depth on
the left is smaller than the sum of full charges by b for
each pooled miss. Substitute H's upper bound and add b
times (2) and e times Network prices (2). The P terms cancel.
The uncovered-goods coefficient on the right is eventually
negative. Using t-K+(R-1)G>=.35t-O(1), the left side is at
least

    S+Y0+(.35a+b-.15h)t = S+Y0+.331t

up to the stated error. This gives the first terms in (1)
by Y0>=max(M,Delta/2)-O(1) and Delta+.65t=.004G+O(1).

Each pooled miss has remaining deficit

    (1+a(R-1))w - e + b r - e l - price.                     (4)

At width one it is a R + b r - e l - price.
The exceptional first contacts cost at most O(s) each.
The following details justify uniformity for unbounded r,l,w.

* For r<=l the count term is at most -.02l. For widths
  two through five and l>=60 this alone gives surplus
  above .02 with x=R^w. For smaller l and r>0 minimize
  sum p^a_y by distributing l as evenly as possible among
  r labels, since the exponents sum to at most l and the
  exponential is convex decreasing. Use p>=.33, q>=.665
  and 1.495<=R<=1.501. The finite checks give the table
  and surplus above .02 when r>=2. For r=0 use x=R^w.
* For r>l the count term is at most b d0. Use
  x=R^w(1+q)^d0. The price is convex in real d0.
  Its first unit gain tends to at least a times 1.495
  times .665, strictly greater than b, uniformly by taking
  the smallest width and charge (the gain increases with
  the starting argument). At widths two through five
  the first unit already gives surplus above .1 in (4).
  Width one breaks even up to O(s).
* For w>=6 it suffices by the same increment argument
  to take d0=0 and ignore the count term. At six the
  limiting surplus exceeds .7 and its derivative exceeds
  one using ln(R)>=2(R-1)/(R+1). Convexity gives the tail.
  Bounded arguments have total approximation error O(sG).

## 5. Shortening several triples

For a non-first-contact miss counted provisionally in A,
suppose the test includes x. Select live clauses x union B_i
and put B equal to the union of the B_i. Temporarily delete
all x clauses. For each label j in B set

    L_j = product over remaining clauses C containing j
          of (1-q^|C minus B|),
    v_j = p/(p+q L_j).

Conditional on all other B bits in this reduced system,
the probability j is defective is at most v_j. Setting j
good adds requirements that can be satisfied by hitting
the outside parts C minus B. Each has conditional probability
at least its independent probability by monotonicity of
the other restrictions. If an outside part is empty the
bound is simply one. The same bounds hold under partial
conditioning by averaging. Sequential sampling with common
uniform variables thus dominates the B bits by independent
bits of probabilities v_j.

Let L be the probability these independent bits hit all B_i.
In the reduced system the probability all original x clauses
can be satisfied with x good is at most L. Splitting on x,
then using the increasing constraints on the remaining pool
when x is good, gives c<=R^(-w)/(q+p/L). Therefore L<=.42
suffices to delete this miss from A by (4).

Examples include xab and xac when a,b,c have no x-free
clauses, since L=p+qp^2. For xab and xcd with distinct
outside labels each can have one more x-free clause with
at least four positions outside B. The bound is then
L<.42 even if those outside positions overlap. This is
a local conditioning argument related to the recursive
marginals in [Liu and Lu](https://arxiv.org/abs/1311.3728).
No approximation algorithm or decay hypothesis is used.

## 6. A limit of typical inputs

On blocks of 42 positions use 20 pairs and two guards.
Test all first members together with the guards. On a miss
test the second members singly. On a hit test the 20 pairs
before resolving the positive pairs. Resolve by testing
the first member and, if defective, the second. Test the
guards singly. Every narrow pooled miss shortens the
opening clause, which retains at least the two guards.
For a pair in order 00,01,10,11 the ordinary resolution
cost including its pair test is 1,2,3,3. On every input
block cost is at most three plus the sum of those costs.
At independent density 1/3 its mean is at most 367/9<42.
Independent blocks concentrate exponentially at every fixed
positive deviation by the bounded-variable exponential
moment bound. Conditioning on exactly one third defective
costs a polynomial factor. Thus linear typical savings are
compatible with all narrow misses being shortenings.

But on a diagonal record of 3d-1-M(d,3d), an optimal tree
cannot start with this literal batch for d>10. Take the
opening hit with the first pair's first member fixed
defective. Its pair hits. Make nine other pairs positive
and ten negative. Project the nine positive pairs. Including
the opening this spends 30 tests, removes ten defectives
and twenty goods and leaves an unrestricted diagonal
problem at d-10. This contradicts a strict record. This
uses the actual batch tests before resolution, including
the first pair test which is not forced by the opening
alone. It says nothing about arbitrary interleavings.

Run python -B -m unittest test_pooled_ledger. The tests
check numerical bounds, small release patterns, terminal
graphs and block arithmetic. They do not formally verify
the general arguments.
