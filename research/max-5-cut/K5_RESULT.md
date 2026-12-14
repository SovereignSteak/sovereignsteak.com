# The sharp five-color gadget bound is 33/34

For every finite gadget triple allowed by Ni’s Max-5-Cut criterion, with nonnegative edge weights, **$B \ge (33/34)D$**. Ni’s triple attains equality with $B=132$ and $D=136$. The minimum of $B/D$ over triples with $D>0$ is therefore **33/34**. This resolves the five-color optimality question for the criterion in Theorem 4.1. The approximation threshold of general Max-5-Cut is a separate question. [Ni, Sections 4, 5 and 8](https://arxiv.org/html/2611.01402v1#S4)

Here $D$ adds the three gadgets’ least values on their respective satisfying inputs. $B$ is the largest total value the gadgets can attain when all three receive the same colors on the primary and global vertices. Each gadget may optimize its own auxiliary vertices. The lower bound holds for any finite number of auxiliaries and includes colorings in which global vertices share a color.

## What certifies the bound

The certificate specifies one probability distribution on 75 complete boundary colorings. It assigns 12 of its 408 mass units to colorings in which the last two globals coincide. For each gadget type, exact rational maps turn optimal colorings at its nine satisfying inputs into a legal coloring on this common distribution. Every nonnegative-weight edge retains at least its share of the certified value in expectation. The nine witness weights are each 44/408, totaling **396/408 = 33/34** for every type.

| Gadget type | Positive map rows | Witness scopes used | Fixed/fixed checks | Local column/column checks | Local fixed/column checks |
| --- | ---: | ---: | ---: | ---: | ---: |
| 0 | 5,781 | 30 singletons or pairs | 28 | 8,130 | 5,520 |
| 1 | 5,112 | 3 triples | 28 | 23,250 | 3,000 |
| 2 | 5,112 | 3 triples | 28 | 23,250 | 3,000 |

A scope lists the inputs a map reads. Type 0 uses overlapping scopes and allocates each witness’s weight across them. Types 1 and 2 group the three inputs that have the same missing old color. The proof sums the local inequalities to cover all $5^9$ possible auxiliary columns and every pair of those columns. Two separately implemented exact checkers passed on the expanded rows. A third replay rebuilt both integer optimization models, recovered their rational solutions from the saved bases, and reproduced the expanded rows for all three types.

## What changed in the search

The earlier 392/408 certificate left a gap of four units. In the original fixed partition, an exact type-0 dual gives an upper bound of 395.692304796 units (rounded) for a specific pool of 25,480 maps at the prescribed marginal. Averaging candidate maps over color and primary permutations allowed different witness pairs to contribute on different rows. Type 0 then reached 396. For types 1 and 2, three-coordinate maps and dual-guided map generation closed the remaining gap. GLPK supplied candidate bases. The theorem uses exact rational arithmetic on their reconstructed data.

## Review and scope

Extract `K5_REVIEW.zip` and run `python3 -B acceptance.py` in the extracted directory. The packet includes the proof, expanded certificate, two checkers, raw baseline graphs, matrix and basis replay, and regression tests. The accompanying acceptance log records a run from a fresh extraction. The original starter ZIP was unavailable. The campaign used the preserved design and raw inputs from the workspace and rebuilt the baseline from its edge data.

The five-color search has reached its mathematical stopping condition. Independent review can start with `PROOF_NOTE.md` and the standalone exact checkers in the ZIP.
