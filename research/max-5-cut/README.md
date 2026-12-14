# A sharp 33/34 bound for five-color cut gadgets

SovereignSteak · [Research article and interactive example](https://sovereignsteak.com/projects/max-5-cut/) · [Proof note](PROOF_NOTE.md) · [Verification transcript](evidence/acceptance.txt)

Ziang Ni asked in [Section 8](https://arxiv.org/html/2611.01402v1#S8) whether the ratio
33/34 could be improved for five colors under [Theorem 4.1](https://arxiv.org/html/2611.01402v1#S4.Thmtheorem1).
The computer-assisted lower bound here is **34B ≥ 33D** for every finite triple of
five-color gadgets with nonnegative edge weights, with any number of private auxiliary vertices.

For each type, optimize the auxiliary colors at each satisfying input with the globals
fixed to distinct colors in order. Add the three worst such values to get $D$.
For $B$, maximize the sum of the three optimized values over one shared coloring of
the primaries and globals, allowing repeated colors. [Ni’s Section 5 construction](https://arxiv.org/html/2611.01402v1#S5)
has $B=132$ and $D=66+35+35=136$. Thus the minimum of $B/D$ for $D>0$ is **33/34**.
The general approximation threshold for Max-5-Cut remains open.
The inequality also holds when $D=0$. The equality example with positive
denominator in the proof note is Ni’s triple.

## Construction and optimality

For every $k \ge 3$, put $L=k-3$. For Ni’s family, [Lemma 5.1](https://arxiv.org/html/2611.01402v1#S5.Thmtheorem1)
gives $B=D-4$ and $D=2(29+18L+3\binom{L}{2})=3k^2+15k-14$.
The construction ratio in [Theorem 1.2](https://arxiv.org/html/2611.01402v1#S1.Thmtheorem2) is therefore

$$
\frac{B}{D}=1-\frac{4}{3k^2+15k-14}.
$$

| Colors | Ni’s $B$ | Ni’s $D$ | Achieved ratio | Inequality needed for optimality over all allowed triples |
| ---: | ---: | ---: | ---: | ---: |
| 4 | 90 | 94 | 45/47 | $47B \ge 45D$ |
| 5 | 132 | 136 | 33/34 | $34B \ge 33D$ |
| 6 | 180 | 184 | 45/46 | $46B \ge 45D$ |

The four- and five-color questions in Section 8 concern the universal inequalities
in the last column. This package proves the five-color inequality. For six colors
the construction already gives 45/46, and a matching lower bound would require
a separate proof.

## Review the proof

The [result summary](K5_RESULT.md) and [proof note](PROOF_NOTE.md) describe the
certificate and the argument that extends the finite checks to all graphs.
Each type uses the [same distribution on 75 boundary colorings](reference/seed_75.json).
The last two globals coincide with probability 12/408. The nine satisfying inputs
of each type receive a combined weight of 9 × 44/408 = 33/34.

The files here are a selection from the review archive. From this directory, run
the two checkers on the [expanded rational certificate](certificate/k5_sharp_396.json)
using Python 3.10 or newer and the standard library.

```sh
python3 -B checkers/check_full.py certificate/k5_sharp_396.json
python3 -B checkers/check_agreements.py certificate/k5_sharp_396.json
python3 -B checkers/check_baseline.py reference/E_graph.json reference/ni_family_exact.json
python3 -B checkers/test_local.py certificate/k5_sharp_396.json
```

The [direct checker](checkers/check_full.py) sums the weights of cuts. The
[second checker](checkers/check_agreements.py) counts agreements and subtracts
them from the total weight. Compare their [direct](evidence/k5_sharp_396_verification.json)
and [agreement](evidence/k5_sharp_396_agreements.json) reports. The last two commands
rebuild Ni’s example and test rejection of corrupted data.

## Reproduce the full run

Save [K5_REVIEW.zip](https://github.com/SovereignSteak/sovereignsteak.com/releases/download/max-5-cut-v1/K5_REVIEW.zip)
and [K5_REVIEW.zip.sha256](https://github.com/SovereignSteak/sovereignsteak.com/releases/download/max-5-cut-v1/K5_REVIEW.zip.sha256)
in an empty directory. The 58 files in the ZIP include the original search
records, matrices, solver bases and reconstruction programs.

```sh
sha256sum -c K5_REVIEW.zip.sha256
unzip -q K5_REVIEW.zip -d review
cd review
python3 -B acceptance.py
```

The offline run also verifies the manifest, enumerates the baseline from raw edges,
checks optimal extensions, and recovers the rational certificate from the two saved
bases. It requires no solver. The final line begins with
`ACCEPTANCE_PASS sharp_ratio=33/34`. The [fresh run transcript](evidence/acceptance.txt)
uses relative paths for the two model directories.

## Source

Ziang Ni, [*Improved NP-Hardness of Approximation for Max-3-Cut and for Max-k-Cut with Small k*](https://arxiv.org/abs/2611.01402v1),
arXiv:2611.01402v1, 1 November 2026. See also [Ni’s code and certificates](https://github.com/ziangni-sys/max-3-cut)
and the [three-color certificate argument in Section 7](https://arxiv.org/html/2611.01402v1#S7).
The archive documents the search inputs in `source/SOURCES.md`. The original starter
archive was unavailable during the search. The baseline was rebuilt from preserved graph data.
