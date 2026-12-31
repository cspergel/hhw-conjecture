# When independent choices cannot fill the spare leaves

Unreviewed AI-assisted research draft. See [Four products](FOUR_PRODUCTS.md)
for the binary projection argument and Palvolgyi's related question
about products of independent choices. Here we also have an exterior
with exactly d defectives on n items. Choices are disjoint groups
with exactly one defective each, independent of the exterior.

## Two exact examples

With d=2, adjoining q independent four-way choices costs exactly
2q extra tests for n=23 and n=91, for every q>=0. The heights
are respectively 9+2q and 13+2q. The upper bounds follow by
[TWO_TRIPLES](TWO_TRIPLES.md) and separate searches.

Set h=8 or 12 respectively and Z=binom(n,2). At budget h+2q,
divide both child counts by 4^q. The miss must lie between
Z-2^(h-1) and 2^(h-1). Three touched choices already leave too
little since Z(3/4)^3 is below this interval. The only possible
miss is binom(r,2) times one of 1,3/4,9/16,1/2, where r exterior
labels survive. Smaller factors fail immediately. In both examples
only r=n and factor 1/2 fit (test_two_triples.py). This leaves a
binary choice on the miss. Removing it saves another test, reducing
to the same budget with q-1 choices. At q=0 there is no legal cut.

## Fixed offsets and a growing number of choices

Fix integer c, n=3d+c sufficiently large. Adjoin any number t of
ternaries and q<=sqrt(n)/2 four-way choices. If

    binom(n,d) 3^t 4^q / 2^H >= .97,

height H is impossible. In particular this excludes the information
bound when the next power of two has sufficiently little slack.

Follow misses, stripping independent binary choices by projection.
After j exterior removals the density (words divided by budget
capacity) will equal its initial value times

    product over 0<=i<j of (1+(c-i)/(2(n-i))).

Indeed a miss on a four alone leaving two choices uses one test
and stripping the binary saves one more, so density is unchanged.
A miss retaining two of a ternary and three of a four also leaves
density unchanged after binary removal. A miss on one exterior
label and one member of a four multiplies density by
(3/2)(n-j-d)/(n-j), as stated. Each operation consumes a four.

To see that these are the only options, induct along the path.
For j<=q the log of the product is -j^2/(4n)+O_c(1/sqrt(n)),
by expanding log(1+x) with total quadratic error O_c(1/sqrt(n)).
Thus density stays above .91 since .97 exp(-1/16)>.91.
Either child must have fraction between 1-1/1.82 and 1/1.82.
Two exterior labels leave at most 4/9+o(1) on a miss. One gives
2/3+o(1), so requires exactly one factor 3/4 alongside it.
Without exterior labels three factors leave at most (3/4)^3,
two factors 3/4 give 9/16, and two factors at most 2/3 give
at most 4/9. Checking the remaining products of 1/4,1/2,3/4,
1/3,2/3 gives just the two pure choice operations above.
The estimates are uniform in j. When the fours run out, many
exterior assignments remain and no cut is possible.

The argument does not handle unrestricted q at fixed offset.
Taking hits instead can couple a choice to an exterior label,
so independent factors can no longer be assumed. This lower
bound alone does not reach individual testing in general.
