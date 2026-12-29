# Distinct partners for all waiting triples

Unreviewed AI-assisted research draft. Use the conventions
and inventory of [Three labels](THREE_LABELS.md). This
strengthens the structural conclusions and reduces the
terminal error for this policy. The asymptotic conjecture
remains open.

## 1. Statement

Keep the inequality of Three labels with O(n^(2/3)) error
in place of O(n^(4/5)). In this policy every waiting triple
xbc comes from an actual positive **two-item** query x,y.
Here y is assigned and called the partner. No two waiting
triples have the same partner. The old assigned clauses
involving y are arbitrary. A partner may even be logically
forced by those clauses. A label called unlinked below is
assigned and currently partner to no waiting triple.

The only remaining C or R entries occur on the following
tests after removal of explicitly fixed goods. Letters b
and c are interchangeable.

* A single member of a waiting triple.
* A pair meeting one or two waiting triples in one member
  each. In the case of just one waiting triple the other
  item can be fresh or unlinked, or it can be that triple's
  own partner y with tested member b.
* One member of a waiting triple with two unlinked labels.
* One of b,c in each of two different waiting triples,
  with one unlinked label.

Thus a charged test of size three needs unlinked padding,
and any such test meeting two groups avoids both original
probed positions. All charges are for permanent retirement,
at most one per positive opening. This is about a specific
height comparison and does not restrict which queries an
optimal algorithm can actually make.

## 2. Policy changes

Apply the paid table, whole triple and bare joint rules of
Three labels first. Keep its J, D and assigned observations.
In the remaining tests use the following additions before
charging anything. A link is counted at the time of the test.

1. A fresh single with two assigned labels, or a fresh
   single with just one assigned label linked to a waiting
   triple, is paid directly. Assign the fresh group on
   a hit. On a miss use the bare pair projection after
   removing the tested good.
2. A single waiting member with two assigned labels is
   paid if either label is linked. With one assigned label
   it is paid if that label is another group's partner.
   With its own partner and member x the test is forced
   and can just be answered.
3. Two singles from different groups with one assigned label
   are paid whenever that label is linked. If unlinked,
   they are still paid whenever one group is fresh or one
   selection is its group's original x.

Each of these rules uses the actual query answer. It assigns
all contacted groups in full unless projecting on the fresh
miss. Here a contacted group is one with a tested member,
excluding a test on its partner alone. Reconsider the values
of the one or two tested assigned labels. On a miss fixing a
partner good, the group it controls if still pending is now
in F. One case below assigns this group at the same time.
Otherwise immediately retire any such F without cost by the
independent .235 law. Do not count this voluntary retirement
in R. A new hit involving assigned labels only leaves a positive
clause among assigned labels.

Use the old charged rule elsewhere. If such retirement leaves
one fresh position, count the newly assigned tested position
as padding and apply the new opening rules as well. This
creates a waiting triple only in the case of exactly one
unlinked assigned partner. It gives the asserted invariant
by induction. There are no new links on the other moves.
In particular no high incidence disclosures are needed.
A redraw touches at most three assigned labels and affects
at most three links. Use the bounded-increment block reports
of [Public mean](PUBLIC_MEAN.md) with the same lifting argument
as Three labels. This gives the stated error. The comparison
may still change trees at public pair projections.

## 3. Checking the additions

Use odds z as in Three labels. Divide out one factor z per
group. Write

    U=3+3z+z^2,  V=(1+z)^2,  L=2+z,  M=1+z,
    A=2^(W+.075) z^(mu-1),  B=2^1.557 z^.47,  T=A/2^.075.

Use (G,Q,H)=(U,A,L) or (V,B,M) for a tested group in
state A or F, with G the output mass, Q the input and
H the largest missed mass. Use the A row also for a fresh
group with smaller debt. For a forced selection H is zero.
Primes indicate a second group.

Condition on the rest of the assigned list as in Three
labels. If all-good padding is possible, all patterns are
possible. Each row below specifies a hit prediction u and
a triple of masses (I,J,K) for input, positive output and
negative output, including projection bonuses but excluding
the test itself. Check

    2u J + 2(1-u) K >= I.

The real answer discloses no more than accounted for by
the log prediction. The multiplier and public convexification
argument is unchanged. In particular there is no assumption
that any assigned value is an independent bit.

### Fresh member

Two assigned labels, prediction .72.

    I=M^2 T,    J=V+(M^2-1)U,    K=2M.

Just one assigned label linked to a waiting group, .90.

    I=(B+z A)T,    J=B V+z A U,    K=2 B M.

Here B and A are untouched masses for the group whose
partner was included. Thus the fresh opening does not
create a second link. On a miss its remaining positive
pair is isolated, and 2M includes the projected depth.

### One waiting member

The sole assigned label is linked to another group, .76.

    I=(B+z A)Q,    J=B(G-H)+z A G,    K=H V.

On a miss assign the other group too. Its x is forced and
both companions are free, giving V rather than B. If the
tested selection is forced, use H=0 instead. This distinction
is needed since K uses a different multiplier from J.

Two assigned labels including another group's partner but
not the tested group's own partner, .77.

    I=M(B+z A)Q,    J=B(G-H)+(z B+z A+z^2 A)G,    K=B H.

Here leave the other group waiting through the mass
comparison, applying the optional F retirement afterward.

Own partner and one other assigned label, .65.

    I=M(B+z A),    J=z M + z V + z M U,    K=M.

On all good the tested b misses with mass M in state F.
In the three positive padding patterns there is one V
and there are two U terms with their indicated weights.
Testing x instead makes the query forced.

### Two groups with one assigned label

If one group owns the label, .81. Use G,Q,H for the other.

    I=(B+z A)Q,    J=VG-MH+z U G,    K=M H.

If a third group owns the label, .91.

    I=(B+z A)QQ',    J=B(GG'-HH')+z A GG',    K=B HH'.

If unlinked and one selection is fresh or is the original
x, use prediction one and require a hit.

    I=M QQ',    J=M GG'-HH',    K=0.

Indeed in the last row if both groups are F at least one
tested position is forced. Otherwise at least one group
uses U. In the other rows outside the .76 case, replacing
a true smaller missed mass by the upper bound only weakens
the comparison because u>=1/2 and the same untouched group
multipliers apply to the two branches on all-good padding.

### Additional constraints, tails and certification

If no all-good padding is allowed it suffices to compare
the contributions at individual hitting patterns. For one
tested group 1.30 G >= Q, and for two 1.60 GG' >= QQ'.
The same inequalities allow additional untouched links
not explicitly included above. Factor out their all-good
contribution. Changing the partner from zero to one only
increases the untouched mass in the checked interval, so
the nonnegative surplus at each hitting pattern cannot
decrease. The same argument covers links on both partners
of a fresh test. These factorizations use disjoint links,
not disjoint assigned clauses.

Run python -B -m unittest test_distinct_partners test_three_labels.
The checker uses the same grid and endpoint factors as Three
labels. Numerators after expansion are sums with nonnegative
coefficients and real exponents between zero and six. For
example VG-MH is a hit mass, and both terms are evaluated
at the same lower odds. The curvature argument works for
real exponents too. Input exponents use the upper interval
bounds and output powers use lower ones. The separate
one-pattern inequalities cover forced hits.

For z outside the grid keep all old padding, without using
the extra assignment in the .76 miss case. For u<1 the full
mass times 2(1-u) suffices, since this factor is at least
.18 and each full mass ratio is at least eight. Projecting
the fresh pair only increases the missed mass from L to
2M. For u=1 and no forced selection there is at least one
A group. Its missed fraction L/U is at most 2/3, so even
without padding the guaranteed hit suffices. The tests
verify finite estimates, not the decision-tree comparison.
