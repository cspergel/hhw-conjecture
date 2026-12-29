# A padding law that defeats all immediate three-test draws

Unreviewed AI-assisted research draft. This gives a negative answer
to a local extension of [Joint switch](JOINT_SWITCH.md). It does
not assert that an optimal tree and the earlier comparison produce
this posterior.

## Model

Start with an ordinary positive triple x,b,c of target mu and
debt W as in Joint switch. On the assigned data Y take three
independent padding bits R,V,L with miss probabilities .80,.69,.72
respectively. They can simply be distinct singletons in the local
model. Consider the four leaves of the following experiment.

* Test x+R. On a miss project the isolated pair b,c and stop.
* After a hit test b+V. On a hit stop.
* After hit then miss test c+L and stop on either answer.

Use depths 2,2,3,3 respectively, including the projection.
Assign all the triple bits immediately in the resulting encoding.
Call the transcript A and the appended word Z. On the first
leaf retain the reserved defective and spare, with just one
orientation at weight one. Otherwise retain all three labeled
bits. The leaf is determined by Y and the word, allowing the
word to include its route.

Allow any distribution of such words given Y, requiring only
that the mean original weight over the entire law is mu.
This is weaker than the usual per-list martingale condition.
The best gain from these depths and the exact assigned entropy
change is **less than -.009 bits**.

## Proof

For each allowed word of weight w at a given Y let

    K(Y,Z) = 2^(depth+1) p^w q^(3-w),

using the parameters of Joint switch. The weight condition
makes E[log2 K] equal to expected depth minus W. Let P be
the actual law. Then the gain is

    E[log2 K] + Ent(Z | Y) - Ent(A)
      = E[log2(K P(A) / P(Z | Y))]
      <= log2 sum_a P(a) B_a,

where B_a is the expectation over the incoming Y of the sum of
K over every allowed encoding leading to leaf a at that Y.
This follows by concavity of log, cancellation on the support,
and adding any missing nonnegative summands. In particular
P(a) is the actual public marginal. No choice of a common
prediction or numerical optimizer is involved.

Enumerating the seven nonzero words and eight padding patterns
gives the following strict upper bounds.

| Leaf | B_a below |
|---|---:|
| miss with projection | .98886 |
| hit hit | .98420 |
| hit miss hit | .98818 |
| hit miss miss | .99361 |

For instance the last leaf requires b=c=0,x=1 and both V,L
missing, so its sum is 16 p q^2 times .69 times .72 = .9936.
The first leaf gives .80 times 8 p q. Every entry is below
2^(-.009). This proves the stated obstruction. Without the
first projection, counting both orientations but only one
depth unit there can only decrease that leaf sum.

The argument also applies to mixtures chosen independently of
the hidden law with the same conditional input distribution
and the same weight requirement for each option. It does not
exclude retaining obligations past these leaves, changing the
input law, extracting more depth by another reduction, or
recovering credit from outside this experiment. The positive
result in Joint switch has extra hypotheses on the third test.
For example always predicting a hit here gives exceptional
probability .80 times .69 times .72, outside its sufficient range.

Run python -B -m unittest test_cross_gate.Limit for directed bounds.
