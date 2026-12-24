# Counterexamples to the Hu–Hwang–Wang conjecture for adaptive group testing at every d ≥ 9

Craig David Spergel, DO • 24 December 2026 • v1.4.0 • Unreviewed research preprint

Version 1.4.0 generalizes the persistence theorem from $n=3d$ to every fixed offset $n-3d$, shows that the largest n for which individual testing is optimal grows by two or three when d increases by one, and shows that a saving of two tests persists. It also corrects a credit. Version 1.3.0 said that no earlier statement of the downward transfer was known. It is due to Hu, Hwang and Wang (1981). Version 1.3.0 has a new title. It proves that a failure at $n=3d$ persists for all larger $d$, adds three exact values, and credits earlier values by Yolanda101 that already imply the lower bounds in Theorem 2. Version 1.2.0 credits the [earlier counterexample by NickPlaysCrypto](https://github.com/lefttosolve-bio/left-to-solve-biology/pull/933), posted on 15 December 2026, and presents the exact values as the main result. Version 1.1.0 credited recent related work, including an earlier statement of the isolated-pair lemma. Version 1.0.1 corrected the author name. The (9,27) certificate is unchanged from v1.0.0.

Read [the paper](HHW.pdf) or see [the Typst source](HHW.typ). Compile with Typst 0.15.1 using `typst compile paper/HHW.typ paper/HHW.pdf` from the project root. The PDF uses Libertinus Serif.

## Checks from the repository or replication archive root

~~~sh
python -B test_927.py
python -B -m unittest -v test_lower_927
python -B build_927.py rebuilt.bin
python -c "import gzip,pathlib; assert pathlib.Path('rebuilt.bin').read_bytes()==gzip.open('hhw_927.bin.gz','rb').read()"
clang++ -O3 -std=c++17 verify_927.cpp -o verify927
./verify927 rebuilt.bin
clang++ -O3 -std=c++17 test_lower_927.cpp -o lower927
./lower927
python -B -m unittest -v test_1030
python -B test_offset.py
~~~

Use Python 3.10 or later, a fresh output filename and assertions enabled. See [the Lean check](../formal/README.md) for the upper-bound proof. No lower-bound code is needed to check the counterexample.

The [first certificate commit](https://github.com/cspergel/hhw-conjecture/commit/67de02a2bab81a8f5c28b65dbaef033a5c1861a4) is the version covered by the separate Claude audit. The paper and Lean proof were added later. The certificate is unchanged.

## License

© 2026 Craig David Spergel, DO. The paper (`paper/HHW.typ`, `paper/HHW.pdf`) and decision-tree certificates (`hhw_927.bin.gz` and `hhw_1030.bin.gz`, including the decompressed trees) are released under [Creative Commons Attribution 4.0 International](https://creativecommons.org/licenses/by/4.0/). This notice does not change the licensing of code or other repository materials.
