# Formal upper bound

With Python 3.10+ and Lean 4.12.0, run from the repository root.

~~~sh
python -B formal/prepare.py
cd formal
lean -s 65536 ./HHW.lean
~~~

The preparation script turns every little-endian word of the gzip certificate into five printable base-64 digits, least significant first, with ASCII offset 32. It produces a disposable 46,868,245-byte file named `tree.ascii`. No Mathlib dependencies are needed. A successful run prints

~~~text
'HHW.upper' depends on axioms: [propext, Lean.ofReduceBool, Quot.sound]
~~~

The theorem quantifies over every 27-bit assignment with exactly nine set bits. The inductive definition `Exact` constructs such masks one low bit at a time. A `Strategy 25` is a tree of height at most 25 with nonempty 27-bit pool masks. A leaf predicts an entire assignment. The evaluation function takes just one branch according to the OR response.

The proof has three parts.

1. `covered` proves that the list generator contains every assignment described by `Exact`.
2. `sound` proves that success of the recursive check on any sequence of proposed masks implies the existence of a strategy correct on the given list. A zero query indicates a leaf and is accepted only for a singleton list. A nonzero return value is the cursor after a successful subtree.
3. `upper` uses `native_decide` for the specific finite computation, then applies the two theorems. This trusts Lean's compiler and runtime through `Lean.ofReduceBool`. It is a computer-assisted proof with this explicit trust assumption.

The conclusion is existence. The parser need not consume trailing data to prove it. For strict format validation, including rejection of trailing words and redundant tests, use the independent Python or C++ certificate verifier. The lower bound is outside this formalization.
