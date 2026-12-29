# Paying for returns to the same triple

Unreviewed AI-assisted research draft. Use the comparison
of [Hidden triples](HIDDEN_TRIPLES.md). This is a different
policy from [Adaptive triples](ADAPTIVE_TRIPLES.md). It
anticipates a later test in the same triple. It needs no
assumption of independent padding or a lower bound on its
hit probability. The asymptotic conjecture remains open.

## 1. Three choices

At a public time begin with a fresh intact triple x,b,c.
Test x with arbitrary assigned padding. A first miss ends
the sequence in every version. On a positive answer the
sequence waits for a return. Unrelated observations and
reports may intervene, provided the actual private records
of waiting triples do not change. Even the selection of the
second member can be adaptive. All gain bounds below are
per start in expectation, including the first-miss outcome.

* **General return.** Gain at least .050. On the return use
  one of the following queries. A single member x or b can
  be accompanied by arbitrary assigned padding. Alternatively
  test x together with another member of the triple and
  arbitrary extras. If the return is at b alone among the
  unfinished labels, a negative answer there requires one
  further unit of depth. The policy fixes x defective and c
  good on that branch. A later test containing x or a test
  of c alone pays this unit. More generally any later
  test with a known answer can pay it.
* **Unpadded second member.** Gain at least .068. The return
  tests b alone without padding. The whole triple is assigned
  at this step. There is no obligation on a third test.
* **Same member.** Gain at least .217. The return includes x
  with any extras. The whole triple is assigned there. Again
  no obligation on a third test.

A protocol is chosen before its first probe. Use the actual
tree and count even a test whose answer has become forced
in the comparison. The anticipated depth does not follow
from the local constraints alone. If no such test is available,
subtract one for every unpaid unit. Count each test once only.
In particular, a test with two known defective positions
does not give two units. If a sequence is interrupted before
its return, subtract .264 for the general version and one
for either special version. This includes sequences still
waiting at the stop. Break off before a conflicting move
and retain its ordinary successor inventory. As in Adaptive
triples, scheduling and accounting are public. There is no
assumption that an optimal tree will supply these returns.

## 2. First probe

Use p, alpha=2p, mu, W and binary entropy h of Hidden triples.
Use hit prediction r. Denote the following expected log score
at hit probability t by

    L(r,t)=1+t log r+(1-t) log(1-r).

The log prediction replaces minus answer entropy after
averaging over the private list. Conditional on that list,
the local surrogate is L plus the entropy of new bits
including the answer and the expected change in debt.
No entropy can be claimed for an extra random choice
that is absent from both the assigned list and the answer.

If the padding hits, answer positively and leave the triple
active. Call this case A. Its first score is L(r,1).
Otherwise use a new hit probability beta. A hit forces x
and leaves the other two positions free at p. Call this
return state F. A miss fixes x good and leaves an isolated
positive pair at mean 1+s and debt 1+h(s), where

    s=(mu-1-2p beta)/(1-beta).

The mean matches since beta(1+2p)+(1-beta)(1+s)=mu.
At the first future contact on this isolated pair, give
priority to a private hit on a tested member and assign
the other as an s-bit. This pays the changed debt exactly,
even with extras. Until then it is a separate group with no
other triggers. Its target is interior and the usual stop
estimate applies. If the pair is used for such a hit, that
test cannot also be a return in this calculation.

The first score conditional on a padding miss is

    O(r,beta)=L(r,beta)+h(beta)+beta 2h(p)
                  +(1-beta)(1+h(s))-W.

Only with probability beta on this side do we need the
return state F.

## 3. General return

Take r=.61, beta=.52 and return prediction u=.60.

If the next probe tests x again with assigned padding,
apply the ordinary rule. In case A the score is L(u,1)
or L(u,alpha), in F it is L(u,1). If the query covers
x and another member use the K hit of Hidden triples,
earning at least .463 in A and one in F.

For a probe at b with assigned padding, a padding hit
leaves the triple as it was and earns L(u,1). Include b
among the visited members. When the padding misses take
the following laws.

| State | Hit probability t | On a hit | On a miss |
|---|---|---|---|
| A | .56 | b defective, x,c independent at (mu-1)/(2t) | x alone defective |
| F | .30 | x,b defective, c at 2p/t-1 | x alone defective |

Assign all three positions. Prior clauses at x are satisfied
in A by the old padding and in F by x itself. The new mean
is mu in A and 1+2p in F. Keep all past answer constraints
even for newly assigned positions.

On a miss record one unit due as in section 1. If paid, the
scores in these rows are bounded below by

    L(u,t) + h(t) + t j h(v) - D + (1-t),

where j is two or one, v is the displayed bit parameter
and D is W or 2h(p), respectively. Taking the least of
all available return bounds in each state gives values
V_A,V_F. The verifier checks

    L(r,1)+V_A > .050,    O(r,beta)+beta V_F > .050.

Also both V values are less than .264. This gives the
abandonment allowance by telescoping the actual waiting
values, as in Adaptive triples. On the b miss, keep x and c
fixed for the later payment. This is a legitimate public
restriction of that branch and does not announce a private
coin. A helper test spent here contributes no other gain.

## 4. Special returns

For unpadded b take r=.57, beta=.46 and u=.27. Use the
ordinary split on b. In A its miss leaves an active pair.
Assign that pair at probabilities p,q/2,q/2 on 11,10,01
at cost p. Assign the remaining free bits at p in all
other cases. The branch scores for the full sequence are

    L(r,1)+L(u,alpha)-(1-alpha)p,    O(r,beta)+beta L(u,p).

For the same-member version use r=.78 and beta=.52. On
return give a private hit at x and assign the other bits
independently at (mu-1)/2 in A, at p in F. Thus the scores
are

    L(r,1)+1+2h((mu-1)/2)-W,    O(r,beta)+beta.

The return scores in these two protocols are at most one.
No claim is made about a branch conditioned on the future
return actually occurring.

Run python -B -m unittest test_return_probes test_hidden_triples.
The verifier checks the displayed means and bounds using the
proxy and log tolerances of Hidden triples. All new bit
parameters are strictly between .1 and .3. The mean formulas
use the exact p, and the 10^-9 guards exceed the effect of
the proxy and log errors. These are local checks only.
