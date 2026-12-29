# A sharp limit for closing the remaining three-label pattern

Unreviewed AI-assisted research draft. This concerns one
local calculation suggested by [Two partners](TWO_PARTNERS.md).
It gives both a policy and a counterexample to making this
particular policy class lossless. It does not give a
counterexample to an asymptotic conjecture.

## 1. Two successive tests

Start with a fresh positive triple x,b,c and an assigned
exterior with arbitrary positive clauses and any supported
law. Use mu,W of Hidden triples. Test x,y. On a hit test
b,t,u immediately. Here y,t,u are distinct assigned labels.
There are no other unresolved groups in the game. Consider
the following rules.

* Allow all assigned values to be redrawn, subject to the old
  constraints and the new public answers. End with all
  remaining labels assigned. Require zero change in mean
  weight, counting the initial triple at mu.
* On a first miss the remaining positive pair b,c may be
  projected. On a second miss the remaining pair x,c may
  similarly be projected by deleting c and keeping the x,y
  clause. Each projection books one defective and one depth
  by the pendant lemma. The option to project is public.
* Count actual query depth and booked depth, plus the
  entropy of the final assigned word given the public
  transcript, less the old assigned entropy and W.
  Include any additional public choices in the transcript.
  A projected position does not contribute a random bit.

Take the best expected score for a given exterior and then
the infimum over exteriors. The answer in bits lies between
**-.014740185 and -.014740183**. Even allowing unrestricted
changes to the assigned law does not remove this deficit.
The upper examples require only a tree of positive pairs
and two free padding labels outside the triple.

This is a local mean-constrained game. In particular its
converse does not bound what can be earned by leaving some
groups pending, using other reductions, reserving depth
from later tests or leveraging constraints on the incoming
law. A first hit is followed by the specified test, without
switching to a different tree at that point.

## 2. Guaranteed score

Use odds z>0 and set

    M=1+z, L=2+z, U=3+3z+z^2, V=M^2, T=2^W z^(mu-1).

As in Three labels cancel a common z for the original triple.
Each test supplies a factor two times the reference probability
of its answer. Project on the first miss and assign directly
after the second test. The first miss then gives mass 2M
before its test factor, possible only if y=0.

Use reference probability r for the first hit and s for
the second hit conditional on the first. Hold all exterior
labels except y,t,u fixed for the lower calculation. For
each permitted value of y the allowed t,u patterns form
an increasing family. In product masses proportional to
z per one, the fraction on 00 is at most 1/V. Indeed if
00 is present all patterns are present.

On a first hit write J,K for lower bounds on the mass
including the second test, divided by the corresponding
exterior pattern sum, for y=1 and y=0 respectively.
For the two choices below,

    s=1/2:   J=U,          K=V,
    s=1:     J=2(U-L/V),   K=2(V-M/V).

For s=1 use only second hits. A possible miss has mass L
or M before the padding factor. Choose

    r = 2M/(2M+J-K).

This is in (0,1). The two lower estimates after including
the first test agree, since 2rJ = 2rK + 4(1-r)M.
They hold for each outside list regardless of which values
of y are allowed.

It follows that for every z the ratio of reference-weighted
output mass to input mass is at least

    4/T times max(P/Q, R/S),

where the two alternatives are s=1/2 and s=1, and

    P = 3+6z+4z^2+z^3,          Q = 4+3z,
    R = 1+9z+18z^2+15z^3+6z^4+z^5,
    S = 2+8z+7z^2+2z^3.

For completeness the input entropy plus W and the
multiplier log z times input weight are at most log input
mass, by log-sum. The output counterpart including depth
and the expected log reference probability can attain log
output mass using the normalized weighted words. Replacing
the reference by the actual transcript marginal can only
help. Use this calculation with the exterior on all its
allowed patterns, not just its original sampling support.
As in Public mean, compact convexification with independent
public mixing gives the infimum of these log bounds as a
guarantee at zero mean change. This includes arbitrary
initial laws. Even the lower calculation need not retain
any particular assigned values.

## 3. Crossing

Let z0 be the unique positive root of

    RQ-PS = -2+3z+22z^2+32z^3+21z^4+7z^5+z^6.

The first alternative dominates below z0 and the second
above. The first ratio including 1/T is decreasing up to
z0, and the second is increasing thereafter. To check this
for a numerator D and denominator E take the sign of

    z(D'E-DE')-(mu-1)DE.

In both cases all coefficients except the constant are
positive. In the first case the value is negative at .214,
in the second positive at .21, and .21<z0<.214. Thus the
guaranteed score is log2(4P/(QT)) at z0.

## 4. Matching upper bound

Use z=z0 throughout this section. Take a product-weight
law on the entire assigned family, normalized after
requiring its positive clauses. Let t,u be free. For a
fixed configuration of the other exterior bits apart
from y,t,u, either y is forced or it is optional. Write a
for the probability of the forced case in this law.
First use the limiting value

    a = 1-P/Q = 1-MU/(2M+L).

The following are output to input mass ratios, including
depth but **before** reference probabilities. Entries
are to be divided by T. The first miss uses projection
and neither second outcome uses projection.

| Case | First miss | Hit then miss | Hit then hit |
|---|---:|---:|---:|
| Forced | 0 | 4L/V | 4(U-L/V) |
| Optional | 4 | 4(M+zL)/(MV) | 4[(V+zU)-(M+zL)/V]/M |

Average the rows with weights a and 1-a. The first entry
is 4P/Q. All three entries agree. Indeed each prediction
in section 2 now holds with equality, including the 00
fraction. At the crossing both predicted averages equal
the first entry. Since r is positive and the second
predictions differ, the last two entries must also equal it.

Omitting the first projection can only lower its ratio
as L<2M. On a second miss, projecting c would replace the
second entry of the averaged row by

    4 [a 2M + (1-a)(2z+2zM)/M] / V,

strictly smaller than 4P/Q by the interval check. Here
when y=0 the retained x is forced, giving 2z after
cancellation. When y=1 it is free, giving 2M.

This is an upper bound even on a rule that changes all
assigned values. Use its actual public transcript law as
reference. For each transcript the final word support
is contained in the corresponding allowed output family.
The log-sum upper bound on output entropy plus depth,
log reference and multiplier terms is log of the
reference-weighted mass sum. The input entropy bound is
an equality because of the chosen starting law. The
multiplier cancels by mean matching. The resulting
score cannot exceed the log of the largest transcript
ratio. Public subdivisions, including a decision whether
to project, are covered by this maximum.

## 5. Realizing the exterior

Make y adjacent to v by a positive pair. Apart from that
edge let v be the center of a tree with n neighbors, each
with k private leaves. Each edge requires a hit. Without
y let d be the tilted probability that v is good. Then

    p0=z/M,  w_k=z/(z+p0^k),
    d=w_k^n/(z+w_k^n),     a=z d/(M-d).

Indeed a neighbor without the central edge is defective
with probability w_k. A good center requires every neighbor
defective. Adding y gives mass z when v is good and M
otherwise. The desired d=aM/(z+a) is strictly between zero
and 1/M. Take n to be a nearest integer to
log(z d/(1-d))/log(w_k). As k increases, w_k tends to one
from below and w_k^n tends to z d/(1-d). Hence finite
trees approach the required a. Continuity of the transcript
ratios proves the upper bound for the infimum.

A small independent example already rules out zero. Use
odds .2134, four neighbors at v besides y, and respectively
0,1,1,2 leaves on them. Including x,b,c,y,t,u and v gives
15 labels. The verifier enumerates all 32768 words. All
five transcript log ratios are below -.013 bits.

Run python -B -m unittest test_two_test_limit. It isolates
the crossing by rational bisection, checks the derivative
signs, projection bound and interval estimates, and compares
the formulas against direct enumeration for every nonempty
increasing family of three bits at six sample odds. This
is a limit on a particular local method. It does not
establish a gap for adaptive group testing heights.
