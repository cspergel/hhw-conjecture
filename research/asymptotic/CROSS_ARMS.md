# Crossing several pending components in one test

Unreviewed AI-assisted research draft. This is an alternative
parameter table for [Pending](PENDING.md). Use its means from
the start, including mu=1/2+4p on fresh positive triples. This
does not use the law or the mean of [Side credit](SIDE_CREDIT.md).

## 1. Result

The following is a local statement about the height comparison.
Call an untouched positive triple S. Call a triple xbc with
one positive pair xe an A, where e was a separate free position.
All components here are disjoint and have no exterior clauses.
A free position is unassigned and has no clause.

* Every test on any number of S and A components and free
  positions, touching at least one component, has a paid move.
  This includes any number of paired or larger side tests on
  still intact copies of A. No matching or order is prescribed.
* Include also a two-edge path P and the eight-position component
  U defined below. Every test touching four or more of these
  four types of components has a paid private hit, even with
  arbitrary additional positions. Here four means four different
  components, with repetitions of types allowed.
* For queries confined to these types and free positions, the
  only allowances needed in this certificate are for tests of
  size two or three touching P or U. Section 4 gives bounds.

These are one-step guarantees. The collection is not closed.
For example, an extension of A can produce a longer arm. A
discharged component contributes assigned positions that can
later appear as padding. Tests with such padding need a separate
argument unless a subset hit suffices. No conclusion about the
total charge or the asymptotic cutoff follows yet.

## 2. Replacement table

Keep the parameters and notation of Pending except for these
rows. A component with v positions, target M and price H carries
debt a M + B(v-M) - H, where p=(3-sqrt(5))/4, q=1-p,
a=-log2 p and B=-log2 q. A private hit means imposing a
positive restriction on a subset of the test. It pays a test
without using the other positions.

| State | Positive clauses as bit masks | M | H | Premature assignment allowance |
|---|---|---:|---:|---:|
| A | 7,9 | 1.742 | 2 | .038 |
| P | 3,6 | 1.542 | 2.126 | .069 |
| U | 7,9,112,144,130 | 3.750 | 4.942 | .026 |

U is new. Its first four clauses are two copies of A in order
x,b,c,e and y,f,g,r. Its last clause is br. The old allowance
.036 for A is replaced by .038. The old allowance .105 for P
can be reduced to .069 here. Do not assume the smaller A
allowance while using this table.

Two disjoint copies of P can be retained in one move, with
additive M and H. The verifier represents this output by
(3,6,24,48). Split it into the two ordinary components immediately.
Their prices and means add even though the public family has a
common total. This is bookkeeping before assignment. No product
assumption on the fixed layer is used.

## 3. The two narrow payments

For two A inputs the target is 3.484 and the price is 4.
Choose between a low and high weight option by public randomness
to average to the target. Each option is a restriction of one
branch. As in Pending, the height dominates either continuation
plus the test, so this mixing is allowed. For an assigned word
of weight w on N positions use probability proportional to
p^w q^(N-w) t^w among allowed words. Let Z be the normalizer,
m the resulting mean, d and g the fixed defective and good
counts outside this word, and M',H' the retained totals. The
two coordinates in these examples are

    L = d + m + M'
    gain = 5 - a d - B g - H' + log2 Z - m log2 t.

For no assigned word take Z=1 and m=0. The gain formula follows
by adding the one test and assigned entropy to the change in
debt, in expectation using the mean identity. The following
options each give average gain greater than .0001 per test.

**Test bf.** On a miss leave two P components and fix two goods.
Then L=3.084. On a hit assign all eight positions with t=1.259921.
Their counts by weight starting at zero are (0,0,0,4,22,36,25,8,1).
The hit mean is about 4.04826. Here keeping both paths on the
miss is important to the payment.

**Test br.** On a miss b and r are good, forcing y defective.
Keep the path c-x-e and assign f,g as free bits tilted by
t=.865537. The mean including the path and y is about 2.88132.
On a hit keep U, giving L=3.750. Its later one-component tests
are checked separately, including free extensions. In particular
the hit is not counted as an entropy payment on eight already
assigned positions.

The gain threshold is checked by the rational test after
subtracting .0001 from the available price. The old single
component menus and tight arm extensions are rechecked too.
The latter keep a+2B=3 and the same bracketing method.

## 4. Coverage

Take a private one-component hit whenever the menu supplies
one. In the remaining masks for A, x cannot occur since x alone
admits such a hit. Exchanging b,c leaves five masks, represented
by 2,8,6,10,14. For two A components, only side with side
and side with root require the exact menu. The first needs
it with zero or one free position, the second only with zero.
With more free positions take a private subset hit. For three
A components just the four multisets of one side or root per
component suffice. All four admit private hits. Two S components
or S with A can use a private hit on one position from each
unless a one-component hit already suffices.

For all four types the verifier enumerates every nonempty mask
without an entire clause or a paid private single-component
hit. For two components it tries a private hit with zero, one
or two free positions. Two always suffice. Until such a hit
is available, check the full two-answer menu. The entries below
are sufficient allowances per test, in thousandths. Unlisted
pairs need zero.

| Components | No free position | One free position |
|---|---:|---:|
| S,U | 19 | 0 |
| A,P | 70 | 0 |
| A,U | 48 | 28 |
| P,P | 80 | 0 |
| P,U | 53 | 22 |
| U,U | 34 | 50 |

The verifier requires zero even in this table if either local
mask has more than one bit, except for both endpoints of P
with bit 4 (mask value) of U and no free position.

For three components select one queried position from each.
A private hit assigning the selected components works except
possibly for the following multisets. Each contains mask 4
in each of two U components. The remaining position and the
allowance for the exact three-position test are as follows.

| Third component and mask | Thousandths |
|---|---:|
| A, 2 or 4 | 13 |
| P, 1 or 4 | 6 |
| U, 4 | 64 |

An extra free position or any proper mask enlargement on those
components admits a private hit. For four components, if any
three chosen labels are outside the list, use those three.
Otherwise at most one label differs from U mask 4, and the
verifier checks the four-position private hit directly. Ignore
any extras. This proves the large-pool assertion for four
or more contacted components of the stated types.

For the private calculations on three or four components,
convolve the weight counts of the components, then subtract
the convolution with the selected labels fixed good. The
difference is the hit inventory. For smaller exact menus add
the pool clause or erase the tested goods, reduce clauses,
and use the same assignment and retention rules as Pending.
The largest new private calculation uses 32 positions, within
the original precision estimates. The new targets are interior
and all changes are bounded, so the fixed-count transfer of
Pending applies with the indicated charges and its original
prefix hypotheses. Every other premature assignment uses its
old allowance. The displayed charges are sufficient bounds,
not lower bounds on what a better comparison must lose.

Run python -B -m unittest test_cross_arms test_pending.
The new verifier loads a separate instance of test_pending.py.
It shares the arithmetic and mask routines with that verifier.
The finite tests do not verify the analytic transfer or control
how often a charged test can arise.
