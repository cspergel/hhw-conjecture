# A link that must save zero tests at two populations

Unreviewed AI-assisted research draft. Keep the hypotheses and
notation of [Early four](EARLY_FOUR.md), including the early rise.
This consequence applies to all five types in [Next forest](NEXT_FOREST.md).
It does not exclude the remaining configuration.

Take disjoint positive rows of sizes 2,3,3 at base (j,G), with
j+3 defectives. Call the pair ab and the first triple zeu.
Add the positive pair az, joining these rows. Let H(G) be the
height with this extra condition.

    H(g-3) = H(g-2) = h.

Both are exactly the heights without the extra condition.
Weakening az to a positive pool containing az leaves these
equalities intact.

## Proof

The original rows are X=xab, Y=ycd, Z=zeu, with positive
answers on xy and U=azw followed by the test S. Choose three
wholly fresh labels D in S. Even when S has an old member,
positivity of D suffices to force the S hit.

Consider the four unlinked positive triples X,Y,Z,D at (j,g).
The defective total is j+4=k+3, exactly the original one.
They cannot be solved within f+4=h+2 tests by the absence of
tight excess four. Two proposed openings will isolate the
only branches where this budget can fail.

First open xy. Its miss costs at most h+1 more since X,Y
shorten to pairs and Z,D are tight at (j,g-2) by case A of
[Ordered codes](DYADIC_EDGE.md). Their height is f+1=h-1.
On the hit test azw. A second hit uses the original continuation
after S hits, within h more tests. A second miss leaves xb,
Y, eu and D with the positive link xy, at goods g-3. Contract
eu to get H(g-3) up to relabeling. The cost of this branch
is exactly 1+H(g-3) by contraction and reinsertion. Hence
H(g-3)>h-1.

Now reverse the roles, testing az first and xy on its hit.
The first miss shortens X,Z to pairs and leaves Y,D, again
within h+1. Both hits suffice for the original continuation
since az forces U. The second miss leaves ab, cd, Z and D
with link az. Contract cd to obtain H(g-2). Thus H(g-2)>h-1
as well. This second lower bound also follows by monotonicity.

Ignoring the link gives at most h by reinserting a pair above
the two-triple strategy at g-2 and padding for g-3. This proves
all equalities. At either population fixing the common label
a defective leaves the two triples. Their height is h-1 since
F(j,g-3)=F(j,g-2)=f-1. Consequently testing a alone is optimal:
on its miss both b and z are forced, leaving just the other
triple at (j,G-1). This costs at most h-2 by shortening
one of the two triples at (j,g-2) to a pair, contracting
it and padding.

Run python -B -m unittest test_next_forest for the finite
incidence checks on both orders.
