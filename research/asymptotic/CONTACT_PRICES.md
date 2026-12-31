# Different prices for crossing and repeated contacts

Unreviewed AI-assisted research draft. This is a separate
path bound. The selected path need not realize the matching
in [Contact match](CONTACT_MATCH.md).

Use the b marked triples and exterior constraints there. Let
N count the smaller problem's words, with one free slot per
triple. Take 0<=l<=log2(3/2) and put

    a = 1 - log2(2^(1+l)-1).

On a path assign any subset of queries, each to one marked
triple it meets exactly once with at least one outside label.
Allow either answer and repeated assignments to a triple.
If B triples receive assignments, U assigned queries touch
only one marked triple, and V assigned queries touch several,
some path and assignment satisfy

    L + a B + l U + (1-a) V >= 2b + log2 N - 1.             (1)

In particular without crossings, taking l=log2(3/2) makes
a=0. In the second outcome of [Short clocks](SHORT_CLOCKS.md)
when there are no crossing queries anywhere in the continuation,
the required number of distinct mixed queries is then at least

    (S - .399m + .301t - O(log d))/log2(3/2).

This concerns the continuation tree at the cut. Lifting can
restore extra labels, but the assigned queries remain distinct
and mixed with respect to their assigned triples. This
alternative bound does not require them all to hit.

## Proof

Use maximum path cost with assignments optimized separately
on each path. Since 0<=l<=1-a, restoring other marked triples
can only increase the credit of an assignment to a retained
triple. Restoring removed exterior labels also preserves the
assignment. Deleting a query cannot increase maximum credit.
Pair projection therefore costs a full test as in First
contact, with the following slack check. Trim terminal suffixes.
Any path avoiding the pair has an internal sibling at its
last test, since two sibling leaves would contradict the
exchange argument. Its sibling prefix has identical credit
through that test, independent of the answer, so some other
path costs at least one full unit more. A path touching the
pair loses at least one test under projection.
Use the same induction, with log2 N in place of height.
Exterior tests take the larger branch by count, losing
at most one bit. Pure contacts and contacts taking two in a
triple work as in Contact match, with the same unit lost at
G=b=1. At b=0 use leaf counting.

For a query touching several marked triples once each, take
a hit fixing one touched triple member defective and another
member good in that triple. Release its slot. Assign the
query to the retired triple. This adds a+(1-a)=1 beyond the
inductive assignment on the other triples.

It remains to consider x together with a nonempty exterior
pool P, where x belongs to one marked triple. In the smaller
problem let p be the fraction missing P. Set

    q = 2^(-a-l) = 1 - 2^(-1-l).

If p>=q, take a miss fixing x and P good, project the residual
pair and retire the triple. The smaller family has pN words
and the query adds a+l credit. Together with two tests this
suffices since log2 p>=-a-l. If fixing goods leaves no good,
the smaller miss family is all defective, b=1 and pN=1,
so the test and credit alone suffice with the allowed unit loss.

If p<q, require P positive, take the hit and retain the
triple. The new smaller family has (1-p)N words. Assign
the query to this triple even if assigned again later. The
additional credit is at least l and 1+l+log2(1-p)>=0.
This completes the induction.

The endpoints price distinct triples and total queries
differently. They do not rule out either many repetitions or
many crossings. The general inequality is a hand argument.
