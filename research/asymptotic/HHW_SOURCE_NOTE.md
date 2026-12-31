# Source check for the downward transfer

Unreviewed research note. See Hu, Hwang and Wang,
[A Boundary Problem for Group Testing](https://doi.org/10.1137/0602011),
SIAM Journal on Algebraic and Discrete Methods 2 (1981), 81-87.
I inspected indexed OCR for the article in a
[volume scan](https://www.electronicsandbooks.com/edt/manual/Magazine/S/SIAM%20Journal%20on%20Matrix%20Analysis%20and%20Applications%20%28SIMAX%29/V02.pdf#page=80).
I could not check the page images visually. Some formulas in the
text layer confuse the letter ell and the digit one. The following
paraphrases use this project's argument order, defectives first.

* The introduction gives the proposed boundary including n=3d.
* Section 3, Lemma 3 treats a known contaminated set of k>=2
  among n>d>0. The remaining cost is at least 1+M(d-1,n-1).
* Theorem 2 gives monotonicity through the intermediate bound
  M(d,n)>=1+M(d-1,n-1)>=M(d-1,n), for n>d>0.
* Theorem 3 makes equality M(d,n)=M(d-1,n) force M(d,n)=n-1
  in the nontrivial range.
* Lemma 4, pages 84-85, proves downward transfer. For
  M(d,n)<n-1 its one-step case gives M(d,n)>=2+M(d-1,n-1).
  The proof invokes Lemma 3 for nonsingleton openings and
  Theorems 2 and 3 for the singleton case. The final sentence
  explicitly invokes induction for the general case.

The general formula reads mathematically as
M(d,n)>=2l+M(d-l,n-l) for n>d>=l>0 under the same saving
hypothesis. This range is reconstructed from the OCR and proof.
Independently, after one deletion the remaining cost is at most
n-4, strictly below the new individual bound n-2. Reapply until
the specified number of deletions, allowing zero defectives at
the last step. This checks the formula without relying on every
printed inequality symbol being recognized correctly.

Thus the original paper itself gives the transfer. The evidence
is stronger than a secondary citation but is not a visual
transcription of the typeset range. This note makes no change
to the released paper.
