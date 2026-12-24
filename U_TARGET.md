# Two pair types in the 70,209-input problem

**Follow-up.** [U_CHAIN](U_CHAIN.md) excludes 98304 and certifies the miss of 65544.

**Unreviewed computer-assisted research draft.** Continue
[U_FOUR](U_FOUR.md) with the same hypotheses. On (8,23) take
positive masks 7,56,448,3584,32769, clearing 28672 in the
26-position labeling. A height-17 solution must start with
one of two pairs.

* **65544** takes a private member of an isolated triple and
  a fresh position. Its hit gives two separate components,
  each a pair meeting a triple, and two isolated triples.
  It leaves 39,616 assignments at height 16.
* **98304** takes the private member of the existing pair
  and a fresh position. Its hit gives a path of widths 3,2,2
  and three isolated triples, leaving 41,067 assignments at
  height 16. Its miss forces 1 defective. Discharging 7 leaves
  three disjoint triples on (7,20) with 29,142 assignments
  at height 16. This miss fits by the [29,142-leaf
  witness](u_29142.txt) of U_FOUR. Only the free labels change.

In the second miss, the witness universe excludes 28672,
32769 and 2. The actual reduced universe excludes 28672,
98304 and 1. Swap 2 and 65536, preserving 56,448,3584.
This identifies the two problems.

## Coverage

The [checker](test_u_target.cpp) enumerates all informative
capacity-compatible splits using the rules of [EDGE_HIT](EDGE_HIT.md).
Nine levels on each child leave 17 representatives within identical
membership columns. Permuting the three isolates gives this table.
Numeric rejections are sufficient depths from a child.

| Query | Class size | Disposition |
|---:|---:|---|
| 65538 | 1 | 10 |
| 196610 | 1 | 10 |
| 72 | 3 | 10 |
| 196616 | 3 | 10 |
| 10 | 3 | 11 |
| 32770 | 1 | 11 |
| 65544 | 3 | Open |
| 98304 | 1 | Hit below |
| 458752 | 1 | Hit by EDGE_MISSES |

A hit on the fresh triple 458752 would give five triples with a
single pendant pair. This is again the 40,905-assignment
[A2 miss](EDGE_MISSES.md) at height 16. The checker compares
the full columns with a separate row for cleared positions.

## On extending the pair

On 98304 positive the same nine-level child screen leaves
131080,131136,131584,196608,917504. The fresh triple 917504
fails at depth ten from a child. This leaves only two pair
types again. The first three masks attach a pair to an isolate
and are equivalent. The fourth extends the free end of the
path. A surviving query does not certify either child.

~~~sh
clang++ -O3 -std=c++17 -mpopcnt test_u_target.cpp -o verify_target
./verify_target
python -B -m unittest test_u_four
~~~

Keep assertions enabled. The question remains whether either
initial pair has two feasible answers at height 16.
