# Follow-ups after a three-item hit

Unreviewed AI-assisted research draft. Use [Two partners](TWO_PARTNERS.md)
and [Companion miss](COMPANION_MISS.md). This gives further
cases where the remaining three-item charge is zero. It does
not settle the asymptotic question.

Let x,b,c be waiting after x OR y hit. Consider b,t,u with
unlinked assigned padding t,u. Use the actual tree, simplifying
fixed bits as before. There is no cost in this comparison
if the **positive** child tests c alone, or if its query
contains any of the following sets.

    {x,b}   {x,y}   {b,c}   {b,y}   {b,t}   {y,t}   {x,c,t,u}

One may exchange t and u. In particular this covers b with
any other of these five positions. This result is independent
of which test follows the negative answer. The earlier rule
for a return to x on the negative side also remains available.

## Argument

Retire the group and reconsider y,t,u. The first miss just
assigns the compatible words. On a hit either assign directly
or consume the second test. For c alone require c good. In
each set case require a hit within the displayed subset,
ignoring any extra items. This restriction suffices for the
actual answer. Use no other charges or gains on the processed
tests. In particular a second test answered by this rule
is not also available for processing another group.

Fix the other assigned values. Before imposing the total,
the permitted exterior patterns E on y,t,u form one of
the 19 nonempty increasing families. No other waiting
group depends on these three positions. Use the notation
of Two partners. For a word w on x,b,c,y,t,u write |w|
for its number of defectives. Compute

    I = sum over a in E of z^|a| times (A if y=1 else B).

Use all words w with exterior in E meeting both x,b,c
and x,y. Their divided masses are z^(|w|-1). Let K be
the sum on words missing b,t,u. For J use the sum on
words hitting b,t,u if assigning directly. When consuming
the second test instead, restrict this last sum to the
required second answer and double it. No factor is included
for an answer that is merely predicted without using depth.

For each odds value choose either direct assignment or
the two-test operation, with a common reference prediction
r for the first hit such that

    2r J + 2(1-r) K >= I

for every E simultaneously. The calculation below certifies
this. The choice of operation is common as well. A required
second answer has reference probability one. The log-sum
and public convexification of Two partners now apply, with
zero mean change and no loss. All steps change boundedly
many items. Use the earlier stopping and feasibility buffer.

## Verification

Run python -B -m unittest test_three_next test_companion_miss.
The new test enumerates E and the six-bit words. Bits from
low to high are x,b,c,y,t,u, so the two required masks are
7 and 9 and the first query mask is 50. After evaluating
the positive sums at each endpoint it clears denominators
and intersects the prediction intervals over all families
and both endpoints. On [-24,4] in log2 odds the spacing
is 1/64, output exponent width at most five, giving chord
factor below 1.00037. The checked factor 1.001 absorbs
this and the power errors as in Two partners. On either
tail use direct assignment and prediction one half, keeping
assigned values, since full output masses already suffice.
This checks the local arithmetic. The general problem of
charging arbitrary intervening queries remains open.
