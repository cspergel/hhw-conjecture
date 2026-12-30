# Exact-count margins for mixed OR queries

Unreviewed AI-assisted research draft. This gives a path
bound and an average bound for overlaps. The initial entropy
may be well below n. No asymptotic conclusion is claimed.

## 1. A fixed-total replacement for an independent prior

At a feasible history remove negative items. Keep n exterior
items with exactly d defectives and g=n-d goods. Optionally
keep disjoint pairs outside this population with exactly one
defective each. Allow arbitrary earlier positive clauses
mixing these labels. Use the uniform law on the full surviving
family. Pair orientations may already be correlated. Known
labels are simplified away. After another answer keep the
same form, removing negative exterior items and resolving
pairs if necessary.

For the next pool suppose it touches k fresh pairs in one
endpoint each. Fresh means their orientations are free
factors in the family, for instance no earlier unsimplified
clause uses them. A full pair guarantees a hit. Let l be the
number of queried exterior items. Any other touched pair
endpoints can be ignored for this upper bound on a miss.

For a feasible word call a defective exterior item critical
if it is the unique defective in some earlier positive
clause. Count distinct items. Let r <= d bound this count
uniformly. The number of clauses capped at d always works.
Then

    Pr(miss) <= u = 2^(-k) binom(g,l) / binom(n-r,l).         (1)

Read the ratio as zero if l>g. With no pairs and r singleton
requirements outside the query this is sharp whenever the
query fits among the other n-r labels.

For the proof first ignore all queried pair endpoints.
Expose the l proposed goods one by one, conditioning only
on earlier proposed goods. At step i starting from zero let
A and B count survivors with the next item x good and
defective respectively. If A=0 the miss is impossible.
Every word counted by A has at least d-r ways to move an
exterior defective to x preserving all earlier positives.
Keep all orientations fixed in this exchange. A target has
at most g-i possible inverse moves, since the i earlier
goods must stay good. Thus A(d-r) <= B(g-i), giving

    A/(A+B) <= (g-i)/(n-i-r).

Multiply. The k fresh orientations supply their factor even
conditional on all these goods. In particular nothing here
assumes the entire exterior remains a product after testing.

The r in the step bound may be reduced to the maximum,
over the A words, of the number of distinct sole exterior
witnesses to clauses **not containing x**. A clause
containing x is automatically preserved by the move.
Use these individual factors instead of the common ratio.

The minimum hitting set size cannot replace r. With two
defectives on a,b,c,d and positives ab and ac the choices
are ab, ac, ad and bc. The item d misses with probability
3/4, above the proposed 2/3 from the one-item cover {a}.
The word bc has two distinct sole witnesses.

## 2. Two bounds on the remaining tree

Let F be the number of candidate assignments initially.
At each node follow a child with the larger surviving
family, breaking ties arbitrarily. With u_v computed before
the answer, on this one path the remaining depth T satisfies

    T >= log2 F + sum_v log2(max(1,2(1-u_v))).

Indeed the child retains a fraction at least max(1/2,1-u_v).
The product of retained fractions at identification is 1/F.
This argument also applies up to a cut with the logarithm
of the final family size subtracted on the right. In
particular a first contact mixing two fresh orientations
adds at least log2(3/2). A single fresh orientation mixed
with at least one exterior item adds at least
log2(1+(d-r)/(n-r)). Use zero in the degenerate case n=r.

Alternatively on the uniform law the expected depth is
at least

    log2 F + E sum_v [1 - h(min(1/2,u_v))],

by the chain rule for binary entropy h. Two fresh
orientations earn at least 1-h(1/4). At d-r >= (n-r)/3
with n>r, one fresh orientation and one exterior item earn
at least 1-h(1/3). For example 12 such steps give more
than the charge log2(49/25) in [Pad return](PAD_RETURN.md)
in expectation if their hypotheses hold throughout.

These are alternatives. The latter numerical comparison
does not license replacing the nonuniform law in Pad return.
For a law P supported on the initial family, the following
version makes the cost of changing laws explicit. Write
Q for the uniform law. At each node let p_v and q_v be
the miss probabilities under P and Q. For any publicly
selected nodes A and any eta>0,

    E_P sum_{v in A} [1-h(p_v)]
      >= E_P sum_{v in A} b_eta(u_v) - eta D(P || Q),

    b_eta(u) = 1 - (1+eta) log2(t^a+(1-t)^a),
    t=min(u,1/2), a=eta/(1+eta).

Here D is in bits. Indeed the minimum of 1-h(p)+eta D(p||q)
is obtained by normalizing q^a and (1-q)^a, by expanding
the divergence to that normalized law. This minimum is
smallest at q closest to 1/2. Use q_v <= u_v and sum.
Expected conditional divergences over selected nodes are
at most the full divergence by the chain rule. The same
proof works to a public cut by data processing. In particular
the cost is paid once for the entire run of observations.
For eta=1, 24 steps with u <= 1/3 suffice for one pad
charge if the total divergence is at most .03 bits. Indeed
24 log2(2/(1+2 sqrt(2)/3)) exceeds log2(49/25)+.03.
Do not include redraws or new private restrictions along
the run without accounting for their change of law.

## 3. Scope and checks

The comparison was motivated by the conditional-support
approach described in the indexed review for G. Mergen's
Unrestricted Optimality of Pairwise Group Testing, an
independent-prior expected-cost preprint. The direct page
was unavailable on checking. No theorem from it is assumed.
The exchanges here operate inside the fixed total.
The pair restrictions can arise from [Witnesses](WITNESSES.md)
if one retains only feasible choices. Fixing the entire
exterior there leaves no exterior margin. To exploit (1)
one needs to retain exterior freedom, or mix fresh pairs
with each other. Narrowing the family also costs initial
entropy. Neither mixed contacts nor small divergence from
uniform have been proved unavoidable.

Run python -B -m unittest test_swap_margin. It checks all
families specified by up to three distinct positive clauses
on up to four exterior items with all totals and nonempty
pools, the example, sharpness by binomial identities up to
nine items and mixed clauses with fresh and old pairs. The
entropy and change-of-law arguments are analytic.
