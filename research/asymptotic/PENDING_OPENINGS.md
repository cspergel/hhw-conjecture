# Releasing pending triples one at a time

Unreviewed AI-assisted research draft. This strengthens the
opening alternative in [Narrow returns](NARROW_RETURNS.md).
The asymptotic conjecture remains open.

## 1. Result

Let a tree on 3d items with d defectives have height at most
3d-S, S>=0. Choose either row of this table, for large d.

| c | margin m |
|---|---|
| .54 | .0357 |
| .40 | .0003 |

Use k=floor(cd) reserved triples with the mapping rule below.
There is a path with J returns from actual triple openings,
P two-item openings and D releases satisfying

    .4552 J + .4552 P + .872 D >= S + m d.                 (1)

The J returns reduce to pairs after earlier misses, each
with a defective witness in its assigned triple. The assigned
triples are disjoint, all assigned openings and returns are
at different indices, and the incidence matrix of the J
returns on their witnesses is the identity. A two-item
opening counted by P is a different event. Its actual pool
may include padding and it is never counted among J.

Write H for the number of queries mapping one or two fresh
labels during this procedure, including the P queries.
If .4552 J < S + m d then

    H >= (3d-3k-2)/2 + (S + m d - .4552 J)/.436.           (2)

For example at c=.54, either J>=.0784d+S/.4552 or H is
at least .69d-1, with H>=.7718d+S/.436-1 when J=0.
At c=.40 the J=0 bound is .9006d+S/.436-1. The two
parameter choices can select different paths. H counts
newly mapped labels, so queries tallied here can also
contain many previously mapped labels.

## 2. Mapping procedure

Start with k pending disjoint triples of canonical positions
and 3d-3k unmapped exterior positions. A fresh actual label
has no canonical position yet. Use deterministic tie breaking.
While a pending triple remains:

* With at least three fresh labels in the query, map three
  to the next pending triple and require their triple hit.
  This opens a mark for subsequent assignments. Do not map
  any other fresh padding in this query.
* With at most two fresh labels and enough exterior room,
  map them there and perform the full query.
* With two fresh labels and fewer than two free exterior
  positions, map the two to the next pending triple and
  require their pair hit. Release the third position as
  unmapped exterior. Increment P.
* With one fresh label and no exterior room, release one
  pending triple as three free positions. Increment D.
  Map the label to one of these positions and perform the
  full query.

After the step consuming the last pending triple, including
any attached ordinary query, complete the bijection and
continue normally. At any leaf complete the bijection too.

To formalize this, begin on the **unrestricted** canonical
fixed-weight family. Pending triples have no actual positivity
constraint. A required hit is a special query of the selected
triple or pair alone. On a miss use a dummy identifying
subtree, for instance individual tests, and forbid this branch
in the scored conclusion. On a hit the real padded query
certainly hits. A release without testing is a unary event
immediately before the ordinary query. Ordinary queries do
not touch pending triples. Their mapped labels may include
positions of previously released triples.

This canonical tree identifies its input. On a successful
history the completed permutation depends only on the
history and the original answers are valid under it.
The original leaf identifies the actual input, so it
identifies the canonical word as well. A dummy subtree
identifies separately. We next justify why all the required
hits can be obtained on a high-scoring path.

## 3. A score with pending marks

Use b total active and pending triples, p of them pending.
Only active triples are constrained positive and available
for return assignments. Use the same exterior mass sum Z as
in Narrow returns, with r equal to residual defectives minus
b minus exterior weight. For the purpose of the mass only,
reserve one defective per pending triple as well. Add to
the minimum for U(b,r) the option

    2^(-2.028) sum_{j=0}^3 binom(3,j) U(b-1,r+1-j).

It stays positive on the old support. At density .38 sample
j from three independent bits of mean .46 each. The shift
j-1 has mean .38 and

    3 H2(.46) - 2.028 > H2(.38),

where H2 is binary entropy. Near current density x=.38
replace .46 by (1+x)/3. This choice is on support for
large b there. Away from that neighborhood use j=1 or 2
with probability of 2 equal to x. The bounded shifts and
strict local gap give the same entropy estimate as in
[Star returns](STAR_RETURNS.md), including the O(log(b+2))
loss at r nearest .38b.

Claim that when Z>0 some successful path processes every
pending triple and has

    L + .4552 J + .4552 P + .872 D >= 1.9 b + p + log2 Z - 1.

L counts queried nodes, including special queries but not
unary releases. The path touches each active mark before
termination and every genuinely opened mark is touched
again after opening. Here a touch need not be an assignment.

Induct as for Narrow returns, using b first and tree size
second. A positive mass word has realizations with one or
two defectives in each triple, including pending ones.
Rotation rules out a leaf for b>0. At b=0 use leaf counting.
Ordinary moves only act on active marks or exterior labels,
so the old induction and the wide-hit allocation apply.
Retiring a mark always touches it. The one-good exceptional
singleton miss can have no pending mark at positive mass,
since then b<=1.

* A triple opening spends one query, lowers p by one and
  keeps the mass unchanged. Require a hit.
* A pair opening requires the pair positive and projects
  it, leaving the third bit free. This lowers b and p by
  one. The projected slot and free bit give A+2H+C in
  the notation of Star returns. The gain is at least
  1+.4552+1+.4448=2.9 including the projection.
* A unary release lowers b and p by one. Three available
  bits give exactly the convolution in the new option,
  before the discount. Thus .872+2.028=2.9 suffices.

### Projection and successful branches

For the isolated pair projection, trim the old restricted
tree at identification on its full family, counting even
inputs which would later enter dummy subtrees. As usual keep
internal forced tests. The current pair lies outside all
surviving marks and pending triples. On the first touch,
skip that hit with a queried member fixed defective, then
skip later tests containing it. All these skips are ordinary
queries. Special queries still involve only untouched pending
positions. Unary releases persist. Apply the induction to
the projected tree, which still identifies the contracted
family. Its selected path processes all pending triples,
so lifting a touching path preserves every special success
and all the required touches.

For clarity, if the selected path avoids the pair, both
its members are defective on lifting by symmetry. A sole
leaf is impossible by exchanging one for a good. The last
node before the leaf is a separating query in the old
trimmed tree, since on an avoiding path the projection
has not skipped any test. Keep the projected tree through
its old leaves before applying the induction. The sibling has an input with some exterior
defective absent from this word. Add that defective and
remove one pair member. This preserves all earlier answers,
including special hits. The last answer cannot have been
a hit since the exchanged input would still hit, violating
identification. Therefore it was an ordinary miss, since
a successful special query always hits. The hit sibling
cannot be a leaf because swapping the now asymmetric pair
would leave all answers to that point unchanged.

All pending events on this chosen path were already processed
before that final miss, by induction. The exchanged word
therefore takes at least one extra ordinary test with no
risk of a later forbidden branch. The last query itself
is still asked, preserving every required touch. The earlier
assignments, reductions and opening credits survive. This
is the full unit needed in the no-touch case. A suffix
trimmed at identification can be reattached after processing
all pending triples. This proves the strengthened induction.
In particular the projected path is selected by induction,
not by maximizing a score over paths that may leave pending
triples unprocessed.

## 4. Returning to actual queries

The exterior term at r nearest .38k gives the same comparison
as in Narrow returns, now without losing any returns to
unopened marks. For both table rows,

    c(2.9+H2(.38)) + 3(1-c) H2((1-1.38c)/(3(1-c))) - 3 > m.

The strict margin absorbs rounding and logarithmic losses.
Map the selected successful path back. Only special hits
can regain padding. They are unassigned and contain outside
items for every other active mark. All ordinary queries
have their actual pools under the final permutation, and
the earlier misses are unchanged. Thus L<=3d-S and the
score proves (1).

If P+D>0, at the last shortage at most two exterior places
remain free immediately afterwards. Subsequent triple
openings consume no exterior places. Count up to the end
of the procedure, before the final arbitrary completion.
Starting with 3d-3k exterior places we have released P+3D
more. The two-item openings themselves mapped 2P more
labels outside this exterior count. Each unary release
is followed by a single introduction, so

    2H-D >= 3d-3k + 3P + 3D - 2.

The inequality remains valid when the last release consumes
the final pending triple, by counting its attached ordinary
query as part of the procedure. Since .436(1.5P+2D)
is at least .4552P+.872D, (2) follows. Nothing here
proves that either the pair returns or the small
introductions alone are too expensive.

Run python -B -m unittest test_pending_openings. The tests
check the margins, all abstract introduction counts through
seven triples and small adaptive mapping examples. The
pending-mark induction remains a hand proof.
