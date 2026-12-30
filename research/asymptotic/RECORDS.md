# A forced comparison at records of diagonal saving

Unreviewed AI-assisted research draft. The asymptotic cutoff remains
open. We separate the two stopping parameters in [Two cost
comparisons](TWO_COMPARISONS.md). A cutoff failure then supplies
one of the comparisons even for linearly growing targets. Section 3
explains a limitation of using scalar inequalities for the other.

## 1. Two stopping parameters

Let F(d,g)=M(d,d+g), t=F(d,g), s=d+g-1-t. Choose integers
N>=2, L>=1. Put H=2(N+L), I=N+L-1. Assume d>H, g>=2L+2,
s>=L+1 and

    F(d-H,g)       >= t-2H,                         (A)
    F(d-I,g-2L)     > t-2I-L.                       (B)

Then the tight disjoint list conclusion of [Two cost comparisons,
section 1](TWO_COMPARISONS.md) holds with excess N, 0<=b<L,
0<=a<=min(1,b), N<=i<=H. Its base has k=d-i defectives,
G=g-2b+a goods and F(k,G)=t-2i-b.

Here are the changes to that proof. By downward transfer the
saving persists and increases by at least one per deleted defective.
Thus (A) forces equality at every deletion through H. For i<=H,
z<=2L, the lower bound is t-2i-ceil(z/2) at (d-i,g-z).
Indeed violating it leaves positive saving, so restoring pairs then
a possible singleton contradicts equality. For i<=I at z=2L the
bound is strict, since equality or less gives saving at least
s+i-L and transfer would contradict (B).

Use exactly the forest transitions of sections 3-4 there, stopping
at excess E=N or miss count b=L. With T selected triples, J current
links and P link hits, we still have

    T<=E+b,  J<=P<=max(0,T-1),  i=T+J<=H,  z=2b-a<=2L.

These bounds include the stopping step and cover the root-rule
comparisons at i-l for 0<=l<=J. The same budget excludes a second
singleton miss. If b=L comes first then T<=N-1+L=I. Fixing the
J child endpoints gives a lower bound F(d-T,g-z)+m-2J, where
m counts cores and links. Since z<=2L this strictly exceeds
t-2i-L+m by the strict bound at T. This excludes the miss stop.
The bounded increasing sum T+P+b ensures termination, and the
same disjoint projection proves the claim.

## 2. Records supply (B)

Put s_d=3d-1-F(d,2d). Failure of the fixed-ratio cutoff is
equivalent to limsup s_d/d>0. Indeed a saving at a fixed positive
fraction of d below 3d gains at least one per restored pair up to
3d, by the two-more-items rule. Conversely deleting h goods loses
at most h saving by monotonicity, so linear saving on the diagonal
gives failures a fixed fraction below it. See also [Saving
grid](SAVING_GRID.md) and the [project paper](../../paper/HHW.typ).

Under failure take 0<lambda<min(1/2,limsup s_d/d). At arbitrarily
large strict records of s_d-lambda*d this quantity is positive
and s_d-s_(d-I)>lambda*I for every 1<=I<d. Set g=2d and

    L=floor(lambda*d/2),  N=1+floor(lambda*L).

Both grow linearly. Eventually d>H since lambda*(1+lambda)<1,
and s_d>=L+1. As I>=L and lambda*I>=N-1,

    F(d-I,2d-2L) >= F(d-I,2(d-I))
                  = t-3I+s_d-s_(d-I) > t-2I-L.

Thus at each such record either there is a tight list of linear
excess at a base weight still linear in d, or somewhere in the
first H deletions at fixed g the cost drops by at least three.
The latter is precisely failure of (A). The [improved excess
bound](EXCESS_BOUND.md) still allows the former.

## 3. A scalar obstruction to (A)

The following artificial table obeys counting, individual testing,
monotonicity in population and in defectives at fixed population
(on the nontrivial range), restoration, strict saving for g>2d,
the pair recurrence, downward transfer and two more items. It
also obeys all fixed power-of-two batch upper bounds below.
It has linear diagonal saving but fails (A) at every sufficiently
large record with the parameters above. It need not be realizable
by OR tests.

Use zero on trivial layers, ceil(log2(g+1)) at d=1. For d>=2,
g>=1 choose 3/5<c<=31/50 and a positive integer C fixed throughout.
Write cg-1.2d-C=w+u with w integral and 0<=u<1. Put z=w except
that z=1 when w=0 and u>=.8. Take the least of

    d+g-1,   d+g-1-z,    U_j=(j+1)d+floor(g/2^j)-1  (j>=1).

Each U_j is a genuine upper bound. With m=2^j and g>=m test m
labels. A miss removes m goods and a hit locates one defective in
j more tests, ignoring extra information. When g<m skip the first
test as a padded group of m is certainly positive. Retain known
goods as needed. There are at most floor(g/m) misses and d searches. If all
allowed misses are used, either g reaches zero with unsearched
defectives, or a subsequent search skips the initial test. In
either case we save the unit.

For counting, set x=2^(-2.2), y=2^(-.38). Then x+y<1
(x<.22, y<.77 by raising to powers 5 and 50). The term
binom(d+g,d)x^d y^g is at most half the sum because the two
neighbors together are at least 2 sqrt(dg/((d+1)(g+1))) times
the term, hence at least the term. Thus log2 binom(d+g,d)
is at most 2.2d+.38g-1. The z cost is at least 2.2d+.38g-.2
even with rounding up. The other costs are genuine bounds.

Write S for saving, the maximum of zero, z and
g-floor(g/2^j)-jd. Each increases by zero or one per good and
is nonincreasing in d at fixed g. This gives population monotonicity,
restoration and fixed-population monotonicity, the last across
d=1 by counting. At g=1 saving is zero. For g>2d the j=1 term
is positive. A positive winning term gains at least one in two
more goods and at least one on deleting a defective. For z this
uses 2c>1 and 1.2>1, with a rounded-up site having raw w at
least two at both successors. This proves two more items and
transfer within d>=2. From d=2 to one, each U_j drops by at least
two and U_j(1,g) bounds binary search. The z cost minus two
is at least 2.2+.38g, above U_2(1,g). At d=1 the rules follow
directly from binary search (saving starts at g=3).

For the pair recurrence with g>=2, if S>0 then g>2 and
S(d,g-2)<=S-1. Indeed every positive predecessor gains at least
one. Thus the miss term suffices. If S=0 then g<=2d and we need
S(d-1,g)<=1 for the hit term. For d>=3 the j=1 term there is
at most one, and j>=2 uses j(d-1)>=g-2. The previous z is at
most one since w+u<.8 here and deletion adds 1.2. For d=2 check
g=2,3,4 by binary search. At d=1 a pair hit costs two in total
and the recurrence follows from the usual binary depth formula
(for g>=4, g+1<=2(g-1)).

At g=2d no batch term gives positive saving, so s_d eventually
equals floor((2c-1.2)d)-C. At H>=6 deletions with d-H>=2 the
raw saving increases by at least floor(1.2H)>H. Hence (A) fails.
For example c=.62, C=1, lambda=.03, d=10000 gives a strict
record with s_d=399, L=150, N=5 and I=154. The slope can be
arbitrarily small. This rules out deriving the required long run
from these scalar rules alone. It leaves open a proof using
additional constraints from legal tests.

Run python -B -m unittest test_records test_two_comparisons.
The numerical checks sample three parameter pairs through d=200,
g=600 and one record sequence through d=10000. They do not verify
the infinite argument or construct a counterexample.
