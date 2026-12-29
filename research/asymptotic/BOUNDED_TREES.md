# Bounded degree suffices for the three-contact obstruction

Unreviewed AI-assisted research draft. In [Three-contact limit](THREE_CONTACT_LIMIT.md)
the sharp upper examples can be taken to have only positive
pairs in the assigned exterior, forming a forest of maximum
degree **15**. This holds at both stated odds. The number
of vertices can grow. The proof uses an order-independence
property for standard star projections on a graph with a
single transverse triple. This is an obstruction for the
specified local score. The asymptotic problem remains open.

## 1. Projection order

Suppose the positive clauses consist of the edges of a
simple graph, optionally with one positive triple whose
three vertices are in distinct graph components. Use the
pairwise-union projection of [Star lift](STAR_LIFT.md),
removing supersets. Let D be the vertices deleted.

* The final pair graph connects surviving vertices whenever
  there was a path between them with all internal vertices
  in D.
* For each vertex v of the original triple take its boundary
  B(v). For v surviving use {v}. Otherwise use all surviving
  vertices reachable from v through deleted vertices only,
  up to the last endpoint. The remaining triples are the
  Cartesian product of these three boundaries, one choice
  from each. In particular they disappear if one set is empty.

Indeed eliminating a vertex turns its current neighbors
into a clique. This implements the path rule by induction.
Each boundary is a clique, since two boundary points are
joined through the deleted component containing v, or
there is only one point. If a deleted vertex belongs to
a current boundary, replace it there by its neighbors,
taking the union with the other boundary points. This
implements the reachability update. The unions from one
incident triple and one pair give precisely the new choices.
Two distinct incident triples differ in a boundary other
than the one being updated. Their residual union contains
a pair of distinct vertices in that clique, so is redundant.
There are no pair edges between the three components.
This proves the description for every order.

In particular, if some vertices of D are instead retained
and fixed defective, any final word for D extends by those
ones to a word for the smaller deletion set. Old surviving
endpoints can only lose paths. Any new triple all of whose
vertices are old survivors was present before, since a
boundary can acquire only newly retained vertices. This
last assertion also covers retaining the original vertex
itself. New clauses involving a newly retained item are
automatically satisfied.

Apply the result after removing fixed positions. In the
three-contact game, if no triple member was fixed good the
triple is transverse. After a miss it has become a pair
or a forced singleton. The other constraints are pairs
or fixed positions. Thus the projection rule applies on
every stopping path.

## 2. Protecting parts of the exterior

Use z from Three-contact limit and put p0=z/(1+z)<.2.
Consider a center with k designated private leaves, k=2,3
or 4. These leaves have only their positive pair with the
center. Neither the center nor these leaves is in the
original triple. Suppose they are not fixed at the outset.

If a projection set contains the center and j designated
leaves, replace it by the set retaining the whole package.
Fix the center defective and assign all k leaves freely.
Indeed they have no obligations when the center is retained
defective, and the extension property preserves the other
constraints. On the old side the surviving leaves form a
clique, so at most one is good. Divide their mass including
bookings by z(1+z)^k, the new mass. For j=0 the ratio
is at most 2 times the probability of at most one good
among k independent bits with defective probability p0.
This is at most 2[1-(1-p0)^2]<1. For j>=1, even dropping
the clique gives at most 2(2p0)^j<1.

If the center stays and just j>=1 leaves are deleted,
restore the leaves. They never served as internal paths
or as triple boundaries while the center stayed. At fixed
other values the center is either forced defective or
optional. The forced ratio is (2p0)^j. The optional ratio is

    (2z)^j [z(1+z)^(k-j)+z^(k-j)] / [z(1+z)^k+z^k]
      <= (2p0)^j + 2^j p0^k/z < 1.

The last inequality is checked for the indicated k below.
This proves that a maximizing projection sequence can
avoid every such disjoint package, even when the centers
have edges to each other. If the center is already fixed
defective any newly free leaf can just be retained, since
2p0<1.

## 3. A bounded-degree family of branches

Detach the edge to the parent before computing any child
probability. For a center with independent child trees whose
top vertices have defective probabilities p_i, its own
probability is z/(z+product p_i). A bare leaf has probability
p0. Write

    c=p0^2/z,  a=1/(1+c),  b=1/(1+p0^3/z).

A two-leaf star gives a, and a three-leaf star gives b.
A new center with two private leaves, i children of type a,
j of type b and one recursively chosen child of probability
x gives

    f_ij(x) = 1/(1+c a^i b^j x),    i+j<=7.

At each of the two z, the images of J=[.875,.935] under
these 36 decreasing maps cover J. This is a rational
interval check below. Every map has derivative magnitude
at most c<.16 on [0,1]. Thus for any target in J, select
an image containing it, take a preimage in J and repeat.
At depth m replace the final preimage by a two-leaf star.
The resulting probability is within .16^m of the target.
All internal centers have at most 11 neighbors including
their parent. All centers have protected leaf packages.

For each pad odds w of Three-contact limit attach its root
as there. Use e=2 bare leaves at the root for the first pad
Y, e=0 otherwise. Add n children, k of type a and n-k
with the same target x in J. Choose

    p0^e a^k x^(n-k) = w-z,    0<=k<n,    1+e+n<=15.

The interval verification gives the following (n,k).

| Odds | Y | T | U0 | U1 |
|---|---|---|---|---|
| p/q | 7,0 | 11,6 | 13,12 | 9,8 |
| root for mu=1/2+4p | 12,9 | 11,9 | 14,5 | 10,0 |

Here p/q uses the notation of Three-contact limit. The root
attached to Y also has a protected package. At other roots
there are no bare leaves. All added positions off the four
roots and pads therefore avoid projection in a maximizing
sequence. For the first root itself one may also omit its
projection. The single-flag upper bound of Three-contact
limit now applies verbatim, using the product of child
probabilities, which tends to w-z. Disjoint packages below
a root fixed defective remain protected. This proves the
same limiting obstruction with degree at most 15.

## 4. Checks

Run python -B -m unittest test_bounded_trees test_three_contact_limit.
The new test checks all graph choices on five labels and
all choices of internal graph edges on blocks of sizes
3,3,2 with one transversal triple. It checks every deletion
set and every next deletion against the path description.
It uses rational outer enclosures of both z values and
inner enclosures of the 36 images to check coverage,
and verifies the existence of the displayed choices and
leaf estimates. The order argument and the iteration to
unbounded depth are mathematical proofs, not finite
extrapolations.
