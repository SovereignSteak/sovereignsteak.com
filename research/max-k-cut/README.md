# When do better cut gadgets appear?

**SovereignSteak · Research draft for review · 15 December 2026**

[Article and interactive comparison](https://sovereignsteak.com/projects/max-k-cut/) · [14-page report](../../apps/site/public/projects/max-k-cut/MAX_K_CUT_REPORT_v2.pdf) · [LaTeX source](MAX_K_CUT_REPORT_v2.tex) · [Release and checksums](https://github.com/SovereignSteak/sovereignsteak.com/releases/tag/max-k-cut-v1)

How small can the ratio B/D be in [Ziang Ni’s Theorem 4.1](https://arxiv.org/html/2611.01402v1#S4)? Three graphs have a common boundary. D adds their worst satisfying scores with the globals fixed canonically. B is the best total with one shared assignment, including assignments where globals share colors. Each graph optimizes its private vertices. Smaller ratios give stronger factors under this criterion.

## Main results

| Colors | Certified lower bound | Attained upper bound | What follows |
|---|---:|---:|---|
| 4 | 45/47 | 45/47 | Exact |
| 5 | 33/34 | 33/34 | Exact |
| 6 | 45/46 | 45/46 | Exact |
| 7 | 0.983073487059 | 117/119 | Open for unrestricted weights and graphs |
| 8 | 0.986149196538 | 147/149 | Open |
| 9 | 0.988429258063 | 90/91 | Open |
| 10 | 0.989854361288 | 2046/2065 | Open, strictly below Ni’s 108/109 |

Decimals round down. [EXPECTED.txt](EXPECTED.txt) gives the full interval endpoints. Ni supplied the upper examples at four through nine. The sharp lower bounds at four through six apply without a graph-size bound, including for asymmetric triples. The examples have the required swap symmetry. See also the original [five-color work](../max-5-cut/).

For every integer k ≥ 10 the [new construction](family/THEOREM.md) attains

$$
1-\frac{114}{57k^2+741k-720}.
$$

It beats [Ni’s Section 5 example](https://arxiv.org/html/2611.01402v1#S5). At ten colors the difference is 6/225085. The first improvement among k ≥ 4 must occur at 7, 8, 9 or 10. The construction alone gives an upper bound. The [matching comparison](family/TERNARY_TAIL.md) assumes a restricted witness class. Report page 12 extends that class to varying extra-only words under its stated hypotheses.

## A small reproducible calculation

With Python 3.10 or newer, run these commands from this folder. No packages are needed.

~~~sh
python3 -B -S demo.py
python3 -B -S family/check_family.py
python3 -B -S family/check_tail.py
python3 -B -S family/interpolate.py
~~~

The demo computes the crossover polynomial and the seven-color arithmetic candidates. The next program verifies the finite core losses that make the new family work. The last two test the restricted lower certificate. Read the two family proofs above for the deductions that apply to infinitely many k.

## Seven colors

**Integer weights.** At actual 0 < D ≤ 295, every triple has 119B ≥ 117D. The general lower bound leaves only the pairs (D, B) = (178, 175) and (237, 233) as possible improvements in this range. Exact comparisons exclude both. Ni’s example has (D, B) = (238, 234), so every cap from 238 through 295 has the same optimum of 117/119. Cancelling a fraction does not shrink the instance. The proof gives no general bound on the scale needed to clear rational weights.

**Real weights.** At seven, a covered component can be a graph on at most three private vertices, a star of any size, a four-vertex path or a four-cycle. Internal and attachment weights can be arbitrary nonnegative reals. If every private component in either type 1 or type 2 is covered, the bound follows for the whole triple. A strict improvement would require an uncovered component in each of those types. The star result also holds at eight with target 147/149.

| Question | Proof notes in reading order |
|---|---|
| Which shapes are covered? | [Triangles](proofs/TRIPLES.md) · [Stars](proofs/round02/STARS.md) · [First path comparisons](proofs/round02/PATHS.md) · [Paths and eight-color stars](proofs/round03/TREES.md) · [Four-cycles](proofs/round04/CYCLES.md) |
| How are the two integer cases excluded? | [Saturation](proofs/round02/INTEGER.md) · [Incidences](proofs/round03/INCIDENCE.md) · [Integer proof](proofs/round04/INTEGER.md) · [Exact comparisons](proofs/round04/TABLES.md) |
| How do the conditional tests at nine and ten compose? | [Partition laws](proofs/round02/PARTITIONS.md) · [Two-vertex separators](proofs/round03/SEPARATORS.md) |

The notes here are selected for reading. References within them to data, programs and earlier comparisons use the paths in the complete verification ZIP. The earlier notes record intermediate statements. For final scope, see the report and the ZIP’s top-level guide.

## Verify the whole checkpoint

Download [the verification archive](https://github.com/SovereignSteak/sovereignsteak.com/releases/download/max-k-cut-v1/MAX_K_CUT_VERIFICATION.zip) and [its SHA-256 file](https://github.com/SovereignSteak/sovereignsteak.com/releases/download/max-k-cut-v1/MAX_K_CUT_VERIFICATION.zip.sha256) into an empty directory. On Linux run

~~~sh
sha256sum -c MAX_K_CUT_VERIFICATION.zip.sha256
unzip -q MAX_K_CUT_VERIFICATION.zip
cd MAX_K_CUT_VERIFICATION
python3 -B -S verify.py > ../observed.txt && cmp EXPECTED.txt ../observed.txt
tail -1 ../observed.txt
~~~

On FreeBSD, compare `sha256 -q MAX_K_CUT_VERIFICATION.zip` with the first field in the sidecar instead of using `sha256sum`. Use a clean extraction and leave output outside the verified directory. The transcript ends with `PASS complete offline verification through Round 04`. The standard library is sufficient. The full check needs several minutes and a writable parent directory. Use `--workers 1` for less parallelism.

Archive SHA-256 is `47b714ddce92ee450ece0f47d2fe00b3701b4ac53526e2c734a93d8dce8da8db`. The release asset keeps large certificate tables outside the site and Git history. It contains the inventory, four proof layers, complete checkers, the report and its source. To rebuild the report, copy its TeX source to a working directory and run `pdflatex -no-shell-escape MAX_K_CUT_REPORT_v2.tex` twice with a TeX distribution including Latin Modern, TikZ and microtype.

## Credit and scope

Ziang Ni, [*Improved NP-Hardness of Approximation for Max-3-Cut and for Max-k-Cut with Small k*](https://arxiv.org/abs/2611.01402v1), version 1. See Sections 4–5, 7–8 and Appendix B, and [Ni’s code and data](https://github.com/ziangni-sys/max-3-cut). Ni introduced the framework, the original family and the three-color result. The four- and five-color questions appear in Section 8. The retained [upstream MIT notice](NI_MIT_LICENSE.txt) applies to the material it covers.

Research agents assisted with construction searches, mathematical arguments, code, checks and drafting. The computations are reproducible. The deductions from them still deserve independent review. This work concerns a particular finite criterion and leaves general approximation thresholds open. No claim of priority or outside endorsement is made.
