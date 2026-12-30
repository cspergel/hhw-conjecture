# Singleton returns to a pad after two or three hits

Unreviewed AI-assisted research draft. This extends
[Fourth pair](FOURTH_PAIR.md) without changing its opening
predictions. It handles a singleton return to any acquired
pad, provided later answers supply enough entropy savings.
No claim that arbitrary trees supply these savings. The
asymptotic conjecture remains open.

## 1. The additional move

Retain the plans, feasibility buffer, opening gain .001,
interruption costs and public mean convention of Fourth pair.
After j=2 or 3 consecutive hits on this triple (interleaving
allowed), the strategy may test any of its j reserved pads
alone. Pair the pad with the original item from the contact
that acquired it. Redraw the pads and assign the triple as in
a closure, with the following restrictions.

* On a miss the original must be defective by the earlier hit.
* On a hit require the original to be good. The other two
  originals must therefore contain a defective. Charge
  log2(49/25) = 0.97085... bits on this branch only.

Release the pads. Retain all assignments and restrictions.
The latter charge is provisional in the sense that one can
offset it with the savings below. No subsequent test is
automatically counted. This is a rule for an actual singleton
of a pad, not for an original or a pad plus unknown extras.

In detail, let H be the number of pad hits **at these returns**
and let A be the random set of designated ordinary assigned
observations in the block. Designate them by public history
before seeing their answers. At such a node v let e_v be the
conditional probability of a wrong public binary prediction.
Write h for binary entropy. In the Fourth pair score add

    E[ sum_{v in A} (1 - h(e_v)) - H log2(49/25) ].       (1)

Here the probabilities are for the constructed comparison law,
conditional also on the public choice of plan. Equivalently
one can prove a uniform lower bound on this additional score
over admitted laws before applying public mean separation.
Do not charge an observation twice. In particular use neither
a projection nor a forced-hit credit on these same tests.

## 2. Supporting prices

Use the direct first-contact option of Fourth pair for odds
z <= 33/200 **or z >= 1/3**, with no new moves. The direct ratio
there exceeds 2^.001 at both endpoints. The increasing slope
in [Three-contact limit](THREE_CONTACT_LIMIT.md) is already
above mu-1 at 1/3, so the right ray is covered too.

In between keep C, p, S_j, R_j and D_j from Fourth pair.
Predict a singleton return miss with probability q_2=.46 or
q_3=.11 according to the stage. For pad pattern a and triple
word w satisfying all j earlier hits and the original positive
triple, put

    f(a,w) = q_j                            if the chosen pad is 0,
             (1-q_j) (49/25)               if pad 1 and partner 0,
             0                              otherwise.

For every nonempty increasing family E of pad patterns,

    sum_{a in E} z^|a| [
        2^(j+1) S_j sum_w z^(|w|-1) f(a,w) - R_j(a)
    ] >= 0.                                                   (2)

The factors outside the word sum are 2360 and 2752 respectively.
This is a finite polynomial inequality. For each of 2*5+3*19
cases substitute z=(33+100X)/(200+300X), multiply by
(200+300X)^5 and check every coefficient is nonnegative.
This covers the interval by continuity. The factor 49/25
cannot just be omitted with these predictions and restrictions.
For each choice some family fails at the left endpoint without it.

To apply (2), hold all other assigned bits fixed. Their clauses
leave an increasing family on the reserved pads before imposing
the local hits. Other live prices are unchanged. The two outputs
record the real answer. Normalizing the weighted output masses
and paying answer entropy by the prediction cross entropy gives
the same comparison as Fourth pair, with the extra log factor
on the hit side subtracted from the guaranteed score. At an
ordinary assigned observation the retained list determines the
answer. The exact entropy loss averaged over the public answers
is its conditional entropy, hence the saving in (1). These
identities telescope even when the designated tests are delayed.
The closure changes at most three pads and three originals, so
the previous buffer suffices. Keep restrictions until the end
of the block. In particular a query deterministic under them
earns depth only when present in the actual tree being followed.

For precision about separation, (1) is first a bonus at a fixed
multiplier on top of the adjusted base score. For each such
law put its own bonus on the cost side before taking the hull.
Take public mixtures of these laws, keeping the mixture index
public. Expected conditional entropies use those same indices.
The finite plan spaces are compact with continuous weighted
entropy terms, including at zero probability nodes. Thus the
same zero mean argument applies. In the direct option H and
the designated count are zero.

## 3. Ways to cover the charge

A real singleton of the now good partner suffices, as does
a real query containing both other originals. Intervening
assigned observations are allowed. More generally the following
criteria avoid requiring a particular test.

* After a hit take an adaptive prefix-free cut of assigned
  observations with feasible transcripts L. If
  K=sum_{l in L} 2^(-depth(l)) <= 25/49 then the charge is
  covered. Indeed the entropy of the transcript is the sum
  of conditional answer entropies in expectation. Comparing
  with reference probabilities 2^(-depth(l))/K gives expected
  depth minus entropy at least -log2 K. Use disjoint cuts.
  This uses only feasibility, with no independence assumption.
* For r outstanding charges at a public node, a fixed length
  m block whose transcripts determine r of their bits from
  the others up to a list of size L has at most 2^(m-r) L
  possibilities. Here use the same r positions throughout.
  L <= (50/49)^r suffices. For example one binary ambiguity
  across 35 charges is affordable, while the same count bound
  at 34 falls short. The list may use the entire remaining
  transcript, including future bits.
* Alternatively designate one observation per charge on each
  path and give public predictions. If expected errors are at
  most E[H]/400 then concavity of h, weighted by node reach
  probabilities, bounds expected total entropy by
  E[H] h(1/400). This suffices since
  400^400 / 399^399 < (50/49)^400. This is a sufficient
  condition on the comparison law. An empirical error rate
  on chosen paths would not justify it.

The last two variants were prompted by the small auxiliary
variable in [GLN's H_carry](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/AbcConjecture/Foundations/Heights/CarryModel/FanoInequality.lean)
and its [finite-variable Fano bounds](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/AbcConjecture/Foundations/JetTheory/FiniteVariables/Entropy.lean).
For binary answers the error bit and the prediction recover
the answer exactly. No GLN theorem or code is needed here.

## 4. A cut without a guaranteed later probe on every path

After three hits and a singleton hit on y take x good.
Test b OR v_i with a new assigned outside bit at each round
until the first miss or n rounds. On a miss test c and stop.
Since b OR c holds, c then hits. The all-hit transcript has
no extra test. The possible strings are contained in

    H^i M H for 0 <= i < n, and H^n.

Their Kraft sum is (1+2^(-n))/2. Six rounds suffice, since
65/128 <= 25/49. Five give 33/64, too large for this
criterion. With free outside bits all displayed paths occur
in the local Boolean model. Before restricting x, c can also
miss after b misses, giving Kraft sum one. This example uses
actual queries conditional on the strategy supplying them.
It gives no reason why the strategy must ask c.

## 5. Checks

Run python -B -m unittest test_pad_return test_fourth_pair
and lean PadReturn.lean with Lean 4.37.1. Python uses exact
rational coefficients and the earlier interval code. Lean
checks the packed finite comparisons and a no-carry bound
using the method of Fourth pair. The denominator for the
new factors is 2500. Each monomial after substitution has
coefficient sum at most 500^5. At stage two the Lean loop
restricts the three-bit families to third bit zero, allowing
duplicates and empty restrictions. Every two-bit family
occurs by taking its product with a free bit. Lean checks
the arithmetic only. The entropy transfer, interpretation
and relevance to arbitrary optimal trees remain separate.
