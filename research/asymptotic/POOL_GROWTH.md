# Pool growth and the limitation of one extra test

Unreviewed AI-assisted research draft. This note distinguishes
exact tightness from allowing one extra test. It gives an exact
growth rule, a bounded-size conclusion through excess six and
a limitation of earlier arbitrary-target statements. It does not
settle the asymptotic cutoff.

Use the notation in [Weighted minimum](WEIGHTED_MIN.md). A list
of q disjoint positive pools has k+q defectives and g goods.
Write F(k,g)=M(k,k+g), and T_r(k,g) for the height with one
positive r-pool. Tight means height F(k,g)+q. We use restoration,
two more items and downward transfer from the [paper](../../paper/HHW.typ),
and the constructions in [List transfer](LIST_TRANSFER.md).

## 1. Why a size restriction matters

If F(k+1,g)=F(k,g)+2, **every single positive pool that fits**
at (k,g) has height at most F(k,g)+2. Ignore its constraint and
run the ordinary strategy for k+1 defectives. The pool can even
be informative, for example when 3<=r<=g. Such a vertical
equality occurs at k=d-1 in [Affine](AFFINE.md) under cutoff
failure. Thus the unrestricted existence of excess N within
one test for each fixed N follows immediately. The additional
assumption in [Descent, section 5](DESCENT.md) is unnecessary
for that conclusion. The absence hypothesis of [Rate bounds,
section 1](RATE_BOUNDS.md) cannot hold together with cutoff
failure. Its conditional inequality cannot by itself establish
any new rates in that situation.

The same caveat affects some lists with multiple pools. At the
same minimizers an opening of size at least three gives a tight
triple at (d-1,g), and F(d-2,g)=F(d-1,g)-2. At (d-2,g)
one can therefore solve (3,r) for every fitting r within one
test by ignoring the second constraint.

## 2. Bounded sizes

For a tight list with at least three free labels, one can increase excess by two within one test.
Introduce a new disjoint positive four-pool on one additional
label and three previously free labels. Find one defective
there by halving in two tests. Remove it and release the other
three labels, ignoring side information. The old strategy now
applies. The
population increases by one and g stays fixed.

Alternatively double any r-pool using r free labels without
changing either count. Test one half. On either answer a
specified half is positive, so relabel it as the original
r-pool, releasing the remaining r labels and ignoring extra
information. This costs one test. Shortening an enlarged pool
to any intermediate size only restricts the family.

Apply these constructions to an exact excess-three list from
[Link splice](LINK_SPLICE.md) or [Weighted minimum](WEIGHTED_MIN.md).
There are arbitrarily many free labels. Thus cutoff failure
forces both of the following at the same arbitrarily large
bases, each within one test of the lower bound.

| Original | Excess five by insertion | Excess six by doubling and shortening |
|---|---|---|
| (5) | (5,4) | (8) |
| (4,3) | (4,3,4) | (7,3) |
| (3,3,3) | (3,3,3,4) | (6,3,3) |

There is also a uniform size-six cap for excess six at possibly
different bases. At the first two triple hits of Affine a
four-pool or two triples are tight at (d-2,g). If
F(d-3,g)=t-6 for t=F(d,g), append a six-pool at (d-3,g)
and ignore it as in section 1. This gives (4,6) or (3,3,6)
within one test.

Otherwise we can still find a tight four-pool followed by a
two-test vertical drop, as follows. Work at arbitrarily large
affine minimizers and start at offsets x=3,y=0. Downward
transfer gives F(d-3,g)<=t-6. If strict, then W<=0 in the
notation of [Descent, section 2](DESCENT.md). For a current
ordinary cost h=F(k,G) follow either of the rows

    F(k,G-3)<=h-1,      F(k-2,G)<=h-5.

Both rows strictly decrease the nonnegative affine difference
by at least .1 and never increase W. As in Descent, W<=0
forces 2x-y>=3, so the moves remain in the comparison domain.
Only boundedly many moves are possible. Where neither row
holds, the opening has size at least four, and downward transfer
twice gives F(k-1,G)=h-2 and F(k-2,G)=h-4. A four-hit gives
the tight four-pool at (k-1,G), as required. This proves the
size-six assertion, still allowing the six-pool to be ignored.
At a base with a tight excess-three list, another way to get
arbitrary excess N>=3 is to insert an (N-1)-pool and halve
inside it. The overhead is at most ceil(log2(N-1))-1 when it
fits. None of these constructions forces tightness of a larger
list.

## 3. An exact two-good extension

Suppose k>=1, r>=3, h=F(k,g)<=k+g-2, T_r(k,g)=h+1 and

    F(k,g+1)=h,      F(k,g+2)=h+1.

Then T_(r+1)(k,g+2)=h+2. A rise on just one added good
instead gives immediate enlargement by [List transfer,
section 1](LIST_TRANSFER.md).

**Proof.** Induct on k. At (k,g+2) enlarge the old pool
by x and add a free label y. Test x,y together. A miss
uses the old strategy. On a hit test y. If y is good,
remove it and the defective x, leaving F(k,g+1)=h.
If y is defective, remove it. It suffices to prove

    T_(r+1)(k-1,g+2) <= h.                                (1)

When k=1 the saving implies g>=3. At g=3 even a positive
triple has nine possible defective pairs, too many for
h+1=3 tests. For g>=4 a positive r-pool has
r(g+1.5-r/2) possible pairs. Since r<=g+2 the factor is
at least 2.5. Thus 2^(h+1)>2r by tightness, so r+1<=2^h.
Binary search for the sole defective in the enlarged pool
proves (1).

For k>=2 let v=F(k-1,g+2)<=h-1 by downward transfer.
If v<=h-2, test two members of the enlarged pool in (1).
On a hit locate a defective with one further test and solve
the ordinary problem of cost v. On a miss the remaining
(r-1)-pool at (k-1,g) costs at most h-1 by transferring
the old tight r-pool and shortening. Both branches fit.

Otherwise v=h-1. Put u=F(k-1,g)<=h-2. This smaller
instance saves, so two more items give v<=u+1, forcing
u=h-2. Monotonicity and transfer at (k,g+1) give
F(k-1,g+1)=h-2 as well. The original r-pool transfers
tightly to (k-1,g). Induction there proves (1).
The lower bound follows by pair contraction.

## 4. A test for larger exact lists

In a fixed row k let a rise at G mean F(k,G)=F(k,G-1)+1.
Start inside a saving interval with room for a positive pair.
A first rise gives a tight triple by inserting the pair at
the preceding cell and applying horizontal augmentation.
Each further rise one or two goods later increases the tight
pool size by one, using section 3 for the two-step case.
In fact two consecutive rises are excluded here by two more
items. Thus four rises spaced two apart force a tight six-pool,
of exact excess four. More generally N rises spaced two apart
force a tight pool of excess N.

Consequently if exact excess four is absent throughout such a
row interval, gaps between rises are at least two and each
three consecutive gaps sum to at least seven. An interval of
length L then contains at most 3L/7+O(1) rises. This necessary
condition does not show that a row violating it must exist.

For example F(2,g) at g=7,8,9 is respectively 6,6,7.
At g=7 both a triple and a four-pool are tight. Section 3
therefore gives a tight four-pool and a tight five-pool at g=9.
The tests verify both examples by a separate depth search.

Run python -B -m unittest test_weighted test_restart. The finite
checks test arithmetic, small instances and explicit pool
operations, not the unbounded implications.
