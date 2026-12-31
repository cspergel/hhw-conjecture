# Prescribed crossing pairs on the exactly-one slice

Unreviewed AI-assisted research draft. This concerns a restricted
product, not the unrestricted fixed-count conjecture. Compare
[Four products](FOUR_PRODUCTS.md) and [Sharp products](SHARP_PRODUCTS.md)
for motivation and the density argument with four-way factors.
No claim of priority.

## Statement

Start with 2m disjoint positive triples on 6m items and exactly
2m defectives. Thus each triple has one defective. Pair the
triples and require the first m tests to query one specified
member from each side of each pair. Even with these openings
the entire height is at most

    3m + ceil(m/3).

This is exact under the prescribed openings for 1<=m<=36.
Compared with identifying the triples separately in 4m tests,
this saves floor(2m/3) tests. In particular a path with many
disjoint crossing tests is not by itself a contradiction in
this product. The original HHW problem supplies neither the
initial positive rows for free nor the per-triple counts.

## Construction

Each miss leaves two independent binary choices. A hit gives
a block on triples 012 and 345 with positive link 03. Its
possible defective pairs, in order, are 03,04,05,13,23.
One, two and three independent blocks have exact heights
3,5,7. The lower bounds count leaves. Here is a deterministic
recipe for the upper bounds, with exhaustive replay in
test_link_clocks.py.

Encode a local miss set by the integer whose bit j is one
when option j survives. Enumerate the 64 subsets of six
items and retain all distinct nonzero miss masks, including
the full mask. The latter corresponds to querying nothing
in that block. Sort the masks in increasing order. For n
blocks list n-tuples of masks lexicographically. Each product
of local miss sets is a legal miss set by querying the union
of the corresponding subsets. For a concrete query use the
least item mask realizing each local miss mask.

With h tests left take the first tuple that splits the
current candidates nontrivially with both child sizes at
most 2^(h-1). Recurse in both children, ending at singletons.
This greedy rule is not assumed to work in general. The
test checks that it never fails at these three starting
heights and reaches exactly 5,25,125 leaves respectively.

For u hits, group their blocks in threes, allowing a remainder
of one or two. The height including the prescribed tests is

    m + 2(m-u) + ceil(7u/3) = 3m + ceil(u/3).

## Why the bound is exact through 36

Consider independent five-state blocks together with any
number of four-state factors, even granting arbitrary local
subsets for each. Queries still have rectangular miss sets.
At remaining height H define density as candidate count
divided by 2^H. If the number of five-state blocks is
not divisible by three, density above 25/26 is impossible.

Indeed any split must have miss fraction strictly between
12/25 and 13/25. Its nontrivial factors are i/4 or i/5.
Four factors already give at most (4/5)^4. Enumeration of
one to three factors leaves just 1/2 on a four-state factor
or (4/5)^3. In the first case take the miss and strip out
the resulting binary choice, spending another unit of height
by fixing a queried orientation at first touch as in Four
products. Density is unchanged and one four disappears.
In the other case take the miss. Three fives become fours
and density grows by 128/125. A five always remains by the
congruence assumption. Induction on the number of fives and then
fours rules out any tree above the threshold. In fact three
fives at height seven have density 125/128, so the condition
matters.

On the all-hit branch the population is 5^m. One less
than the claimed remaining height ceil(7m/3) is impossible
by leaf count for 1<=m<=36 except m=31 and 34. In these
two cases density exceeds 25/26 and m is not divisible by
three. This proves the stated range.

Run python -B -m unittest test_link_clocks.
