# A rotation bound and a limitation of mixed-hit prices

Unreviewed AI-assisted research draft. Two checks on the scope
of [Two partners](TWO_PARTNERS.md).

## A shorter estimate using rotations

For U as there, whenever 1<=b and r>=gamma b with r<=b,

    U(b,r) >= binom(b,r)/b.

This weaker estimate needs no limiting argument. Use the
minimum-prefix rotation idea of the [cycle lemma, section 14.3](https://page.math.tu-berlin.de/~felsner/Lehre/DSI11/Mitschrift-EH.pdf#page=115).
For all length b binary strings of weight r sum 2^m, where
m is the minimum prefix sum of bit minus gamma, including the
empty prefix. Call this sum V(b,r). Deleting the last bit
only raises the minimum, giving V(b,r)<=V(b-1,r)+V(b-1,r-1).
Taking the first bit out gives the other upper bound

    V(b,r) <= 2^(-gamma)(V(b-1,r)+2V(b-1,r-1)),

since the minimum is at most the first increment plus the
suffix minimum. Hence V<=U by induction even without using
the extra 11 term. For nonnegative total every word has a
cyclic shift with all prefix sums nonnegative, by starting
after a minimum. Uniform rotation preserves uniformity even
for periodic words. At least a fraction 1/b contribute one.

## A product that beats separate identification

With two defectives take a marked positive triple X and an
exterior positive five-set Y. Exactly one defective lies in
each. Separately these cost two and three tests by counting
and binary search. Jointly four suffice for the 15 inputs.
Number positions from zero. Test x0 OR y0.

* On a miss identify the X choice among two and the Y choice
  among four in three tests.
* On a hit test y1,y2,y3 together. A second hit fixes x0
  and leaves three choices for Y. A miss leaves index pairs
  (0,4),(0,0),(1,0),(2,0). Test x0 then y4 on a hit or
  x1 on a miss.

Only the opening mixes sets. This is outside the individual
variable query model of [Jain, Klauck and Santha](https://arxiv.org/abs/1004.0105).
Their decision-tree direct-sum result cannot simply be applied
to tests crossing factors.

With b copies, 2b total defectives and all 2b positivity
conditions imposed, repeat the four-test strategy. The ordinary
projected count is 5^b since every exterior five-set consumes
one of the b remaining defectives. There are at most b eligible
matches per path. Thus a universal claim

    L + c J >= 2b + log2(ordinary projected count) - o(b)

requires c>=log2(5/4). This remains so for a charge on all
mixed queries, since there is only one per copy. The example
has r=0 in Two partners. It is not an obstruction to exploiting
positive slot density, and does not establish a saving for
ordinary fixed-count HHW instances.

Run python -B -m unittest test_two_partners.
