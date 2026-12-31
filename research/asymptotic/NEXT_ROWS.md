# Two projections after a crossing and two rows after a fresh test

Unreviewed AI-assisted research draft. Assume the setup of
[Weighted minimum](WEIGHTED_MIN.md) section 4, including absence
of tight excess four at the nearby bases used below. Write
h=F(k,g), j=k-1, r=g-2k>=6. A higher tight excess would also
suffice, by shortening and contracting pairs. We use the same
constants a,A,B,eta,D and the ordinary bound (1) there.
Every height called normalized below subtracts the pool count.

## 1. A crossing with a selectable follow-up

In [Crossing pairs](CROSS_MIN.md) suppose the opening xy hits
and the next query contains a selectable triple U. Then

    F(k-2,g) <= h-5.

Indeed perform the hit construction of section 3 there, without
assuming anything about the vertical drop. The q' disjoint
rows have excess four and carry one additional link xy between
distinct rows. Their budget is h-3+q'. Each incident row has
at least three labels. Apply [Star lift](STAR_LIFT.md) at x,
then y. The first step replaces the x-row by that row with
x exchanged for y. The second unites the incident rows minus
both endpoints. Sizes b,c become b+c-2, preserving excess.
There are now q'-1 rows, two fewer defectives, the same goods
and budget h-5+q'. Thus base k-2 has normalized cost at most
h-4 for excess four. Equality of the ordinary cost with h-4
would give the excluded tight list. No match between the two
shapes on the opening miss is needed.

In particular if F(j,g)=h-2, then with i=k-2,

    F(i,g-1)=F(i,g)=h-5,   F(i-1,g)=h-7.

Indeed h-5 gives D(i,g)=3a+2A-5=.995, so any lower value
violates nonnegativity. A drop at g-1 would give at most
.2955-e, below both a and 3 eta. A vertical drop of three
would give .394, below both a and 4 eta. The reserves are
at least nine and twelve respectively. Use transfer for the
other direction. Applying the same endpoint projections to
the original link alone gives tight (5) or (4,3) at (j,g)
in this case. For (5), [Pool growth](POOL_GROWTH.md) also
forces F(j,g+2)=h-2, since a rise yields a tight six-pool.

## 2. A fresh second triple

Instead suppose the original opening Q of size u>=3 is as in
[Second query](SECOND_QUERY.md). Take its hit and suppose the
next query S is a triple avoiding every row including Q.
Put f=h-3. Then

    F(j,g-5)=F(j,g-4)=F(j,g-3)=f-1,
    F(j,g-2)=F(j,g-1)=F(j,g)=f,
    F(j,g+1)=F(j,g+2)=f+1.

The last two runs were already known. On the S miss merge
the shared labels of Q. The resulting disjoint list at
(j,g-3) has excess u+1 and normalized budget f. Thus the
ordinary value is at most f-1 and two more items from g-3
to g-1 give equality. A further drop at g-5 would give
D<=.596+5B-2=.0985-5e below eta at reserve at least three.

On this projected miss problem take any tree within budget.
A singleton miss retains at least three excess units with
normalized budget f-1 at g-4. This contradicts the minimum
even after shortening to excess two, since D=.798-4e<2a and
reserve is at least four. A disjoint pair miss gives tight
excess at least four at g-5. A pair with one contact can
only occur for u=3 and r<=8. Otherwise its miss gives either
tight excess at least four or tight excess three with reserve
at least six and D=1.0985-5e<3a. Two contacts in one row
force excess at most one outside that row: require their
pair positive on the hit and use D(j,g-3)=.4975-3e<2a.

On the S hit the projected list at (j-1,g) has excess u+2
and normalized budget f-1. The ordinary value at g and g-1
is f-2. A singleton miss gives tight excess at least four,
and a pair with at most one contact forces F(j-1,g-2)=f-3
by the same argument and two more items. Two contacts in
one row force excess at most two outside it by D=.995<3a.

These last statements concern roots of projected problems.
They do not identify the literal next query in the original
tree. Repeated fresh triples and crossing pairs are not excluded.

## 3. If Q itself is a fresh triple

Its miss retains the original list at (k,g-3) within normalized
h-1. A value h-2 would give D=.0985-3e<eta, impossible.
Thus the list is tight there. Since D=3a-eta<3a the reserve
there must be below six, so r<=8. A rise at g-2 would enlarge
the list by [List transfer](LIST_TRANSFER.md), giving tight
excess four. Hence F(k,g-2)=h-1. For the lone five the
two-good extension similarly gives F(k,g-1)=h-1.

Run python -B -m unittest test_sharp_products test_cross_min.
These check constants and contacts, not the infinite proof.
