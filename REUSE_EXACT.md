# Transferring the reuse information bound to an exact count

**Unreviewed conditional research draft.** This extends
[REUSE_INFORMATION](REUSE_INFORMATION.md) under explicit record
and source hypotheses. It uses the child-answer method of
[TRANSFER section 4](TRANSFER.md). It is not a proof of the full
conjecture or a bound on rolling fallback.

## Experiment and claim

Let P be the exact law and Q the comparison law. Assume a finite
horizon with T = O(H) ordinary opportunities and full underlying
record divergence D(P||Q) = delta = o(H) in bits. Include all
latent labels used below. The full record can be generated
sequentially with old padding known before each fresh recipient.
Under Q each ordinary fresh recipient keeps its independent Gibbs
law even in that record. The public policy never sees the extra
labels. All projections used below are the same maps under both
laws. The claim applies for instance to conditioning on an event of
Q-probability exp(-o(H)) when the other assumptions hold.

Track public, predictable assignments with one old Gibbs padding
bit u on the opening test, and a fresh recipient i. An opening hit
starts an interval. Count its next assigned ordinary use of u as a
return before seeing the answer, allowing other padding on return.
There is at most one live interval per bit. A return may itself be
the next opening. A miss using u permanently removes it. A policy
can drop an interval without collecting a return. Each test has
at most one counted return and one opening. Use the Q public miss
lower bounds .467 for A and .468 for P-type recipients, including
at the return. Here the type P denotes a pendant, distinct from
the exact probability law P.

Require the live comparison flip with ratio z=.235 on every
counted return, preserving its earlier recipient value. In addition,
the flip must preserve the old padding and opening recipient labels
of earlier returns on **other** sources. This holds for coordinate
flips on disjoint labels when no opening recipient can later serve
as a tracked source. For example one can restrict sources to free
bits born on ordinary misses and recipients to the separate fresh
blocks on opening hits, with no relabeling that identifies their
coordinates. No flip is assumed for the exact law.

Write N_ij for expected return counts under P, by opening and
return types. With the auxiliary variables X, public history F
and observations Y of REUSE_INFORMATION, the claim is

$$
.0080 N_{AA}+.0307 N_{AP}+.0009 N_{PA}+.0174 N_{PP}
\le \sum_t I_P(X_t;Y_t\mid F_t)+o(H).
$$

All information terms on the right are now under the exact law.
The observation sequence includes any public disclosures. This
does not identify the right side with the comparison information.

## 1. Transfer of selected labels

For a record with at most T selected bounded statistics in [0,1],
one per selected step, replacing their exact conditional means
by comparison conditional means at the same record histories costs
at most e = sqrt(T delta ln(2)/2) in aggregate expectation.
This is the divergence chain rule, Pinsker and Cauchy-Schwarz.
Only predictable selections in the corresponding record are used.

Fix types i,j and first restrict to the first L counted returns
per source, for fixed L. Call the resulting expected count N.
Let U be the expected sum of indicators u=0 there. The public
record gives at least l_j N - e expected misses, with l_j the
relevant miss floor. The full sequential record gives at most
m_j U + e, since the new recipient must miss, where m_j is its
fresh zero probability. Thus U >= r_j N - 2e/m_j, with
r_A=.639 and r_P=.739.

For return number h from 1 through L use its own auxiliary record.
It observes the public transcript and reveals (u,i) at the h-th
counted return of each source, just before the new answer. Here
i in the pair denotes the original recipient value. Do not expose
labels for the other return numbers in this record. This distinction
matters because a previous revelation of the same u would invalidate
the conditional flip. The numbering is over all type combinations.

Under Q conditional on that record so far, the probability of
(u=1,i=1) is at least z times that of u=0. Indeed the opening hit
forces i=1 in the latter case and the flip preserves every earlier
revelation. Apply the transfer estimate to the indicator of
(u=1,i=1) minus z times the indicator of u=0, rescaled from
[-z,1]. The exact expected sum V of (u=1,i=1) therefore satisfies

$$V\ge zU-(1+z)L e.$$

These records are separate analyses of the same experiment. The
policy is never changed.

## 2. Paying for the exact posterior

At each opening hit use the earlier auxiliary bit, equal to the
recipient if u=1 and an independent Bernoulli(p_i) draw otherwise,
where p_i=1-m_i. Use independent draws under both laws. They do
not affect selection, so the expected sum of stored ones removed
on the selected returns is V+p_i U. It is at least

$$[p_i+g_{ij}]N-O_L(e),\qquad
g_{ij}=r_j(p_i+z)-p_i>0.$$

Use the joint posterior divergence potential from REUSE_INFORMATION
under P, with the same product of comparison birth laws as reference.
Removing a variable with exact public one-probability b pays at
least 2.88(b-p_i)^2 bits. Use the tangent lower bound
2.88 times [2g_ij(b-p_i)-g_ij^2] and sum. This pays at least
2.88 g_ij^2 N - O_L(e), even if individual posteriors fall below
threshold. The four rounded prices follow from the earlier tests.

Insertions need a correction. In the augmented transcript recording
each auxiliary bit at birth, under Q the new bit conditional on
all earlier recorded bits and public answers including the hit
has law Bernoulli(p_i). Under P the increase in potential from
an insertion is the conditional divergence of the inserted bit
given the active bits from that birth law, averaged over the active
bits. Conditioning additionally on discarded bits can only increase
this average by convexity. The sum of the enlarged insertion charges
is at most delta by the chain rule on this augmented transcript.
This transcript does not include the other proof-only revelations.
The remaining increases are precisely the public information terms.
Thus for fixed L the displayed claim holds for truncated counts
with error O_L(e)+delta. Keep **all** variables in the potential
until their usual removal, even when only some removals are priced.

## 3. Removing the cutoff

Let B_h be the expected number of h-th returns, all types. Each
(h+1)-st return requires a hit on its own h-th return. The public
record gives B_(h+1) <= .533 B_h + e. In particular
B_(L+1) <= .533^L T + e/.467. To bound the whole tail, apply the
same public estimate once to the union of returns beyond L.
Every such return after the first in that tail requires a distinct
earlier hit in the tail. Its expected size is therefore at most
(B_(L+1)+e)/.467. Divide by H, take limsup for each fixed L,
then let L grow. This proves the o(H) form with no bounded-reuse
assumption.

## What remains

The argument does not transfer pointwise posterior bounds. Even one
revealed bit can have different conditional laws after exact-count
conditioning. The restriction to distinct other-source labels in
each layer and the full-record divergence assumption require checking
for any proposed rolling policy. More importantly, the information
sum has no sufficiently small upper bound here. A bit of information
is not automatically a bit of surplus in the depth inequality.

[Tests](test_reuse_exact.py) check a fixed-count example, the
failure of re-revealing a label for the flip, and the finite
arithmetic. They do not verify the rolling hypotheses.
