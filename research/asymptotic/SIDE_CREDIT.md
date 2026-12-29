# Reserving half a test against arbitrary assigned partners

Unreviewed AI-assisted research draft. This changes the mean and
the law. Use it as an alternative to [Attached](ATTACHED.md) and
[Side reset](SIDE_RESET.md). No numerical density improvement is
claimed. The purpose is to cover paired side tests even when
their original partners are neither fresh nor disjoint.

## 1. Terminal statement

Consider a family on assigned positions Y with any public constraints
on them, and I disjoint untouched positive triples. Impose one
common exact defective count k. Suppose a hidden distribution on
the assigned words satisfies all their constraints and has weight
within O(1) of k-1.17 I on its support. Write H(Y) for its entropy.
Use p=(3-sqrt(5))/4, q=1-p and

    W = -1.17 log2 p - 1.83 log2 q - 1.

For the comparison policy below, minimum height is at least

    H(Y) + I W
      + E[.001 N + .11 J + .41 K + D - R/2 + .169 L]
      - O(sqrt(I+1) + log(n+2)),

where n is the total number of positions. The constants can depend
on the initial O(1) weight tolerance. For bounded small I use
zero counts and absorb the triple terms in the error, assuming
the initial lists have completions.

N is the number of single-member openings, J and K the private
moves on fresh triples. A hit on a single-member opening marks
the two untouched sides of that triple. R counts marks retired,
one per pair of sides, including when several are retired at once.
D counts tests consisting only of one side from each of one or more
marks, taken at their retirement, with at most five marks in the
test. L counts marks retired in all other tests. All counts refer to this height
comparison. A later test using only two such sides pays both marks.
A single such side alone gives an extra half. There is no restriction
on the old pool accompanying a single-member opening. In particular
it may repeat, overlap or include previously used centers.

The outstanding losses have an explicit form. A pure test of h
marked sides from distinct marks can cost (h-2)/2 for 3<=h<=5.
For h>=6 and mixed retirements the allowance is .331 per mark.
Since L<=N, the last figure drops to .330 if we spend .001 of
the opening gain for each of these marks. No bound on their
total frequency is proved. This accounts for different actions
from Attached and the two inequalities cannot be added.

## 2. Hidden encoding

At each logical family use a deterministic first optimal test.
Apply the same isolated positive pair height reduction as in
[Pending](PENDING.md). All private choices and actual answers
below restrict the public family. A hidden sample is never used
as an extra public constraint. Drop known goods and skip forced
tests, retaining the logical family and all encoded labels even
when an individual value follows by inference. Never distinguish
unobserved sides by a private choice of which labels to drop.
Before the cutoff use the following priority.

* For two or more members of one fresh triple, take a private hit
  on two such members and assign the triple. This is K.
* For members of at least two fresh triples, take a private hit
  on one from each of two, assigning both triples. This is J.

These private positive restrictions imply the proposed answer.
Ignore any extras, including marks, and do not retire ignored
marks. Use the trial distributions in section 3.

Otherwise, before observing the test, retire every mark it touches.
The encoding of its two sides is (0,v) in an as yet unspecified
order. For tests counted by D, place the zero on each queried
side. Such a test has a certain negative answer under this law,
earning one with no answer entropy cost. For all other retirements
choose the order by an independent private fair coin for each v=1.
For v=0 there is only one word. The labels recover v by OR, and
also recover the coin whenever used. Thus the encoding preserves
weight and adds exactly one bit of conditional entropy per coin
before observing the test. This includes tests touching both sides
of a mark and tests opening another triple. The sides have never
been distinguished by any retained restriction. The public family
learns only the answer, never a private orientation.

An assigned-only observation otherwise pays its answer entropy.
For a remaining single fresh member x, the other positions in the
test form an assigned pool. Let E be its actual hidden OR (zero
if empty). Write b,c for the other members of this new triple.
Set a=.17 and s=.44.

* If E=0, take a miss with probability s. Fix x good and project
  the isolated pair b,c, reserving one defective and one depth
  unit. Store the spare as a Bernoulli(a) assigned bit. On the
  complementary hit store x=1 and an independent Bernoulli(a)
  side bit v, marking b,c.
* If E=1 always hit. Store (x,v)=(0,1),(1,0),(1,1) with respective
  probabilities (1-a)/2,(1-a)/2,a. Mark b,c.

On a hit retain just the positive triple and the actual positive
padded test. Do not publicly specify x or E. A hit always has
x+v at least one. The bit v has not been assigned to a particular
side. Subsequent observations of x are allowed without retiring
the mark. On every opening the original weight, including any
reserved defective, has mean 1+a given all earlier hidden data.

## 3. Pointwise score

Use a public miss prediction r=.355. Let h be binary entropy.
Count a half test in advance on each hit. The lower bounds for
the expected score at each fixed earlier list, after subtracting
the fresh debt, are

    E=0    1.5 + .5 s + h(s) + h(a)
                 + s log2 r + (1-s) log2(1-r) - W,
    E=1    1.5 + h(a) + 1-a + log2(1-r) - W.

Both exceed .001. The entropy of the answer and the newly stored
data given the old list is added, then the entropy of the public
answer is subtracted. The log prediction is a valid lower bound
in expectation for the latter negative term by cross entropy.
It does not require that the actual conditional miss probability
be r. This proves the score without an independence assumption
on the assigned pool.

For K and J the weight counts are (0,2,3,1) and
(0,0,5,14,14,6,1). Use the correction in Side reset at trial
odds .125 and .134 for means 1.17 and 2.34. With the old prices
and the private test the checked gains exceed .41 and .11.

## 4. Stopping and unused marks

Before the cutoff the only unassigned positions are untouched
triples. With i remaining their feasible interval is [i,3i].
Track the residual total after subtracting the actual hidden
weight and all reserved defectives. Stop the fresh moves at
distance at most 100 from either endpoint. Before stopping every
possible move lifts, since at most six fresh positions are
involved and the old list is retained. There are ample goods
for the pair projection. The residual minus 1.17 i is a stopped
martingale up to the initial bounded discrepancy. Only fresh
moves change it, with bounded increments and at most I such
moves. Hence the expected remaining i at cutoff is O(sqrt(I+1)).
One cannot identify the family while still strictly inside the
cutoff, since the untouched triples allow alternative completions.

At cutoff announce the remaining total on the fresh triples
and replace them by a canonical feasible word of that weight.
This restriction keeps every hidden list consistent with the
announcement. The discarded debt is bounded by a constant times
i. Continue on the remaining family through identification,
retiring used marks as before. The cutoff index and count cost
O(log(n+2)) in public entropy altogether. Each retained query
reduces minimum height by at least one, so at most n are used.

There is a subtlety with the half tests counted in advance.
A real terminal mark must have v=0. If v=1, exchanging the
two untouched sides yields another word of the same total with
all the same public restrictions, contradicting identification.
But the private stop decision can depend on v, so a separate
argument is needed to bound how many zero marks can remain.

Run an auxiliary experiment with the same initial law and kernels
and a uniformly guessed cutoff index and count, among at most
(n+1)(3I+1) possibilities. Before the guess comes due, ignore
it. At that time make the corresponding public announcement
without filtering the hidden data. The public test policy still
uses the logical families. For histories outside the real support
stop if a public continuation is undefined, with this decision
based only on the public data. Do not test hidden feasibility
against the total. Each real trajectory occurs with at least
its probability divided by the number of guesses, by matching
the two guessed integers.

In the auxiliary experiment an untouched v can instead be sampled
only at retirement, or at the end. First sample the answer and x
by their marginal law. Given them and the previous assigned
pool, the conditional probability of v=1 on a hit is at least
.17. Store that probability for later use. No unretired v is used
to compute any subsequent pool OR or to make a public choice.
In particular a touched mark is oriented and retired before
using its value. Ignored extras in private hits supply no data.
Thus at the end, conditional on the history generated without
the still deferred draws, their samples are independent with
probability of zero at most .83 each. This deferred construction
is only for the auxiliary experiment.

If U unretired marks survive on the real side, it follows that

    Pr(U>=j) <= min(1,(n+1)(3I+1) .83^j).

Summing gives E[U]=O(log(n+2)). At identification the stored list
is determined by the public history, including the zero values of
these marks. Telescoping entropy plus pending debt subtracts R/2 for the
retired marks and absorbs U/2 in the error. Indeed each birth
contributes the half unit used in section 3, and births equal
R+U. It remains to lower bound the number of private coins.

## 5. Recovering entropy under adaptive selection

Let C be the number of v=1 among the L marks eligible for coins.
In the auxiliary experiment, select the retirement mode before
exposing any deferred v in the query. Expose all retiring bits
serially, using their stored conditional probabilities. Each
selected bit has conditional mean at least .17 even given the
previous exposures. With lambda=.008, Hoeffding's lemma gives

    E_aux exp(lambda (.169 L - C)) <= 1,

since the conditional factor at each selected draw is at most
exp(-.001 lambda + lambda^2/8)=1. Other exposures contribute
factor one. Pad with null steps up to I draws. This argument uses
only bounded iteration, including on paths stopped early. The
guess comparison and Jensen's inequality now give

    .169 E_real L - E_real C <= ln((n+1)(3I+1))/lambda.

Consequently the .169 L credit costs only logarithmic error.
This proves the stated bound. The auxiliary deferred construction
controls the count of coins. The entropy gain itself is evaluated
in the real process, where each coin is tossed independently at
retirement after any earlier cutoff information.

## 6. Relation to the earlier obstruction

A batch of openings with disjoint or shared assigned partners,
followed by matching the hits and querying one previously
untouched side from each matched pair, pays all those reserves
except possibly one half for an unmatched hit. Both chosen sides
are good on the selected path. Once the marks are retired,
subsequent assigned observations can mix all those labels with
arbitrary assigned data. There is no need to recover a deficit
in six tests or to limit successive outside items.

This is a different starting mean from Compensation. For any
prefix application use 1.17 at the stopping rule as well, and
check its hypotheses there. The terminal statement here assumes
the indicated support condition. No change of mean at a fixed
total is licensed by the proof.

Run python -B -m unittest test_side_credit test_side_reset.
The tests check the conditional scores, private moves, orientation
and small unused-mark and adaptive selection calculations. They do not formalize the
general stopping or height argument.
