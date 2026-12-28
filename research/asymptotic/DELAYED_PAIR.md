# Delayed pair contractions and split padding

Unreviewed research draft with AI assistance. There are two
**alternative** comparisons here. The first changes the packet
law and follows a triple through arbitrarily many queries. The
second keeps [Hit continuation](HIT_CONTINUATION.md) and gives
three additional two-test rules. Do not sum the bounds on
different paths. Both use the earlier exterior and prefix
lemmas and leave losses uncontrolled.

## 1. An exact packet identity

Keep p=(3-sqrt(5))/4, q=1-p, a=-log2 p and B=-log2 q.
In a positive triple distinguish x and call the other items
b,c. For a labeled configuration i of weight j write
D(i)=1 for x good and b,c both defective, zero otherwise.
The seven numbers

    pi(i) = 2 p^j q^(3-j) 2^D(i)

sum to one. Indeed 3 times 2pq^2 is 3/4, and the remaining
mass is 8p^2 q+2p^3=1/4. The mean weight is mu=7/2-sqrt(5).
Taking minus the log gives exactly

    H(pi) + Pr(D=1) = a mu + B(3-mu) - 1.

This prices the isolated triple at one if the D configurations
can be paid by pair contractions. This is a different credit
from the miss double in [Padding odds](PADDING_ODDS.md).
Here a double may earn its credit much later.

## 2. Comparison process

Use the inventory and estimates of [Exposed arms](EXPOSED_ARMS.md),
changing the isolated-triple stopping mean to mu. It lies
strictly between one and three, and the same bounded-edit and
feasibility arguments apply. For I=h marked triples draw a
uniform permutation of a multiset of labeled configurations
with counts h*pi(i)+O(1) at the required total mu*h+O(1).
Round all except a single and a double, then solve for those
two counts. Their limiting frequencies are positive. Use the
same exterior layer and bounded-population conventions as in
Padding odds. Type entropy and the identity give

    packet entropy + number of D packets
        >= h (a mu + B(3-mu) - 1) - O(log(h+1)).

Take the first query of a deterministic optimum on the full
remaining family. Make real observations, re-optimizing after
restrictions. No private steps are needed. At first touch
assign the next packet. If exactly one site is tested make
it x. If two are tested make the omitted site x. Break all
other ties by label, including ordering simultaneous packets.
An OR containing an entire untouched triple is forced. At
termination fill any unused slots in label order. As in
[Packets](PACKETS.md), from the completed original assignment
one replays this deterministic process to recover the entire
sequence, including labels later projected away. Thus its
entropy adds to the independent exterior entropy. No estimate
of conditional packet probabilities is needed.

On each negative answer remove all tested sites as known goods.
Keep positive clauses on the remaining slots. Simplify by deleting
duplicates and strict supersets. For every newly missed x with
both b,c still present, look for the following certificate.

* Among positive clauses incident to either b or c, the only
  minimal clause is the pair b+c.

Contract every such pair by the isolated-pair lemma of
[Draft](DRAFT.md) whenever at least one good remains. The
comparison projects its two bits to their double indicator.
The pair is isolated so the other clauses are unchanged, and
the contracted slot is free before further tests. A contraction
preserves the number of goods. Do not contract other pairs
by this rule. If no good remains, stop and use section 3.

A sufficient condition for the certificate on a D packet is
that no earlier test separated b,c, meaning it contained exactly
one of them. Indeed neither was removed and all clauses touching
either contain both. The triple implies the pair after x misses.
Even earlier separations are harmless when their clauses are
redundant at this point. For example after x+P hits, a hit of
b+P is redundant once x misses, because P is then positive.
Here P can be an arbitrary old pool. A hit using only part
of P need not be redundant.

## 3. Wide last misses

Suppose a miss uses up all remaining goods and would simultaneously
certify h0 pairs. In the resulting assignment they are all doubles.
In the family immediately **before** the query there are at least
3^h0 assignments. For each of these triples independently keep
the double b,c or exchange one of its members for x.

For clarity, lift the exchanges through the simplification at
the miss. Every minimal clause after removing the tested goods
either avoids all certified pairs or is one such pair. All these
clauses remain hit because at least one member of each pair is
retained. Every old positive clause contains one of those minimal
clauses after removal of the tested sites. Restoring some tested
sites as defective can only help. Earlier fixed goods are not
changed and the total is preserved. Each nontrivial choice hits
the current query.

Consequently the height drop on that miss is at least
ceil(h0 log2 3), since the child is a singleton. For h0>=2
this covers the real test and h0 double credits. For h0=1
it does too, since ceil(log2 3)=2. For h0=0 use the ordinary
one-test bound. Thus even a last query of unbounded width
needs no terminal exception.

## 4. The resulting obstruction

Let A count D packets whose x was missed but the certificate
failed. Let C count D packets whose x was never missed. Both
refer to the hidden labeled assignment in the comparison.
Every A packet had a separating positive test **before** the
miss of x. More precisely at least one surviving minimal
clause meets just one member, or a singleton forces a member.
Neither b nor c can have been removed as good on D.

Every C packet has two distinct positive tests, one for each
of b,c, with that member the only defective in the test and
with x absent. To see this, exchange that member for x in
the terminal assignment on the remaining slots. Both are
still present. No previous negative forbids the exchange.
Without a blocking positive clause the exchange contradicts
uniqueness. On these slots a blocking clause comes from a
real test, since the initial triple has both members and no
other initial clause touches them. Removing goods only erases
zeros. Contractions of other isolated pairs keep the outside
clauses and introduce no new positives. In the original test
the member is therefore the sole defective as well. Such a
test cannot witness two different members. This also rules
out an entirely untouched terminal D packet.

Let Z be the sum over real observations of 1-h2(y), with y
the conditional miss probability at the observable history.
The height decrease pays the entropy of the binary observation
plus this slack. Each isolated-pair contraction pays one depth
unit and loses at most one orientation bit on a single and
none on a double. Use section 3 for the last miss. Telescoping
on the full families leaves the initial entropy plus E[Z]
and all D credits except E[A+C]. In particular the type
estimate of section 2 replaces the isolated-triple estimate
in Exposed arms, giving

    n-T + (3d-n+F)/2 + max(-D0,.001 D0) + E[Z]
        <= E[A+C] + .045 E + O(sqrt(n)).

As before E without brackets counts exposed arms. In particular
arbitrarily long delays and arbitrary changes of padding carry
no isolated-triple loss when the two remaining items stay
together until x misses or termination. The argument does not
show that a general optimum has this property. Counting two
witnesses per C packet does not by itself pay their entropy cost.

## 5. A separate two-test bound for split padding

Return to the exact law, mean and comparison of Hit continuation.
This part does not use sections 1-4. Suppose the first query
is a narrow contact x+P. Let Q be a nonempty subpool of P.
At the observable history **before either answer** put

    t = Pr(P misses),    d = Pr(P hits and Q misses).

Here .72<t<.87. If the next query after a hit is one of the
following exact queries, use the corresponding two-test block.
The three integers are comparison leaf weights in order
first miss, hit-miss, hit-hit. Normalize by their sum.

| Second query | Condition | Weights |
|---|---|---|
| Q | all | 1,23,8 |
| b+Q | d >= .023 | 1,46,17 |
| b+c+Q | d <= .080 | 45,1,18 |

The b,c exchange is allowed. Use these as fallback rows only
when no previous row was selected. On the first miss contract
b,c as before. No later contraction is needed in these rows.
The multiplier for an orientation is its normalized leaf weight
times two to the observed depth, doubled again for a contracted
double. This is the same supporting-line calculation as in Hit
continuation, with cuts given by the conditional leaf weights.
Orient proportionally to the multiplier given the actual old
pool results and weight. The independent comparison score is
the base of Padding odds plus the weighted mean of the log
average multipliers at each weight and pool result.

The three pool results (both miss, P alone hits, both hit)
have probabilities t,d,1-t-d. The score is affine in t,d.
On each row it exceeds .001 at every corner, checked with
rational bounds in test_delayed_pair.py. The same bounded
transfer proof applies. If L counts these additional blocks
selected before either answer, omit their contacts from N0
and subtract .001 E[L] on the right of Hit continuation's
bound. In particular for a fixed split the two tests b+Q
and b+c+Q cannot both evade this table. The tester can still
choose an uncovered test. No uniform conclusion follows.

Run python -B -m unittest test_delayed_pair test_hit_continuation
test_padding_odds on one line. These check local implications,
the normalization and numerical certificates, not the general
proof.
