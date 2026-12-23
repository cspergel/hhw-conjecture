# The ninth query must link an isolate by a pair

**Unreviewed computer-assisted research draft.** Continue
[EDGE_AB1](EDGE_AB1.md) at its eight-hit state of height 15.
The four candidates there reduce to **258 and 320**. Both are
pairs joining an isolated triple to a nonisolated triple by private
items. The latter triple belongs to the triangle for 258 and the
separate edge for 320. This also holds for any ordering of these
eight hits with the same remaining budget.

**Follow-up.** [EDGE_TEN](EDGE_TEN.md) excludes 258 on its hit.
[EDGE_RETURN](EDGE_RETURN.md) reduces the miss on 320 to one
smaller hit problem and constructs optimal trees for its sibling.

Use the same masks and [checker](test_pair_seventh.js). For each
of the two ninth triples take the miss. For each ensuing menu
enumerate all queries up to equal membership columns and check
both children through **seven** levels. The additional rejections
below use one selected answer per class. Masks are local after
compression. The [test](test_edge_nine.js) verifies the menus
and exchanges by explicit item permutations.

## Both items from the triangle

On 1048594 M the masks are 3,6,56,448,3584,28672,32773,196616
on (8,23). There are 12,879 assignments at height 14. The triangle
now contains two pairs. The separate edge consists of 56 and
196616, interchangeable by swapping 16 with 65536 and 32 with
131072. The three isolated triples remain interchangeable.

| Tenth mask | Equivalent masks | Selected answer at height 13 |
|---:|---|---|
| 80 | 528,4112,65600,66048,69632 | Hit fails at depth 8 |
| 327696 | | Miss fails at depth 8 |
| 786496 | 786944,790528 | Miss contracts to 19 items |

For the last row remove three goods and contract isolated pair
192, spending one further test. The masks on (7,19) are
3,6,56,448,3584,4101,24584 with 3,165 assignments at height 12.
Only 98320 and 106496 survive the menu check. These take two
fresh positions and one private member of either end of the
separate edge. Exchange 16 with 8192 and 32 with 16384. The
miss on 98320 fails at height 11 through nine levels.

## One item from each nontrivial component

On 1048642 M the masks are 3,48,14,448,3584,28672,32773,196624
on (8,23). There are 13,149 assignments at height 14. Now there
is a pair in the triangle and one on the separate edge.
The surviving tenth masks are 262148,327712,786464,65600,66048
and 69632. The last three exchange the isolated triples.
Every representative fails on its miss at height 13 through
eight levels. This excludes the second ninth triple.

## A common restriction after either pair miss

The 65600 miss after 1048642 M leaves an isolated
pair 192. Contract it to obtain the following obstruction on (7,20)
at height 12. There are 3,351 assignments and the menu is empty.

    3,48,8208,14,448,3584,4101

The components are a triangle with one pair, two pairs meeting
at one point, and two isolated triples. The exact same labeled
state occurs twice more. After either remaining ninth pair misses,
contract isolated pair 384. This gives a necessary problem on
(7,23) at height 13. In that reduced problem the following first
tests fail on a miss.

* After 258 M, mask 81952 takes a private item from each end of
  the separate edge and one fresh item.
* After 320 M, mask 81922 takes a private item from a triangle
  triple, a private item of the triple on the separate edge, and
  one fresh item.

The original tenth masks before contraction are 327712 and
327682 respectively, in the compressed labels after the ninth
miss. Both avoid pair 384. Taking the tenth miss first and then
contracting the relabeled pair 192 gives exactly the same masks
above, with height 12. No correspondence of arbitrary next tests
under contraction is assumed.

## Boundary

Run `node test_edge_nine.js` after the checks in EDGE_AB1.
The result does not decide either ninth pair, the forced eighth
miss, or the original seventh choice. In particular it does not
rule out AB1. The six-disjoint-triple and four-set histories are
outside the starting assumption.
