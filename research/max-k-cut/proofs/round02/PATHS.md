# The four-vertex path and a tree test

Use the seed inequality (2) of STARS.md, with the same group and boundary conventions. Order the vertices along the path and write a,i,j,b for their base-seven words in a frame. The seed test succeeds for **all endpoint words whenever i and j agree in at least one position**, and in additional cases below. In particular the reflected estimate holds if each of the three majority groups passes. The inputs may use completely different assignments.

## Coupling the middle vertices

Consider one seed pattern of mass m with left and right color marginals u,v both of total m. The least possible equal mass in a coupling is

    Σ_c max(0,u_c+v_c−m).

There is at most one positive term. The lower bound follows by inclusion-exclusion. For sufficiency split off any forced diagonal mass. In the remainder, the transportation network with the diagonal forbidden satisfies all the fractional Hall inequalities. A singleton on the left has enough room on the other six colors. A set of two or more colors reaches every column. The max-flow criterion therefore gives the required coupling, including at collisions and with missing colors.

Use one case of the center table on each side that permits the corresponding endpoint word. Sum the displayed minimum over seed patterns and compare with 36 + 702·agreements. If affordable, couple the two middle colors at each pattern, then draw the two endpoint colors conditionally on their respective middle colors. All four attachment budgets and all three internal budgets hold in the same distribution. Equal middle words have allowance 2142 and can always use any two center tables covering their individual endpoints. This is why equal middle words do not require a separate scan.

The checker validates both old and new tables using checkpoint high/star/checkstar.py. Ten of the 39 new files are the two marginals from five joint solves, covering the last shared-position cases (8,50), (16,100), (16,107), (24,150), (24,157). The other 29 came from minimizing excess over half the pattern mass per color subject to leaf tests. For every permissible transport we merge supports only when the pushed rational center laws agree. Failing to merge different denominator encodings of an identical law could only weaken this test.

| Agreements of distinct middle words | Every endpoint pair | Some | None found |
|---|---:|---:|---:|
| 0 | 112 | 54 | 421 |
| 1 | 365 | 0 | 0 |
| 2 | 98 | 0 | 0 |

There are 575 fully covered distinct middle-pair orbits. Including repetitions, **8,340,064,225 of 13,841,287,201** ordered word quadruples pass in a frame. These counts measure this sufficient rule. They say nothing about the frequency of optimal witnesses. A missing allocation leaves the reflected problem open.

In tables/path.json each row gives i,j, unordered orbit size, number of missing ordered endpoint pairs for this representative, then a sufficient list of rectangles. Each rectangle is two lists of *excluded* leaf words. A pair passes if each endpoint is outside the list on its side in the same rectangle. Transport all four words together, reversing the path if the middles exchange places. The checker compresses all words outside the union of excluded lists to one symbol per side with its exact multiplicity. It enumerates all middle pairs, independently regenerates the entire index, and never assumes that feasibility for individual edges suffices around a cycle.

## Further uses and limits

Any double star passes in a frame when **one** affordable pair of middle tables supports all the leaves on the respective sides. For a tree, select one transported marginal per internal vertex, with each attached leaf supported, and require the same overlap check on every internal edge. Conditional on a pattern, sample the root and propagate the couplings outwards by conditional distributions. This gives all the selected marginals and budgets simultaneously. On a zero-mass conditioning event the choice is immaterial. Pairwise existence without a common selection at shared vertices would not justify this extension. Chords need their own charges.

There is a real limitation to any attempt to cover all paths by the seed alone. The exact weights in proof/separators4.py are defined by each checkpoint star/obstructions.json row. Multiply the three old attachment vectors and their two joining weights by 100000, add one to every old weight including zeros, and add a fourth vertex with ten unit attachments and a unit edge to the center or to the first leaf. This gives five stars and five paths with every indicated weight strictly positive. The checker minimizes exactly by elimination on the tree at every rotated pattern and every canonical input. In all ten examples (2) fails strictly and (1) holds strictly. The last ten lines before the final PASS in the transcript give floor-rounded gaps, scaled by 10 after using these integer weights. The stars are covered by the mixed proof. The examples rule out a seed-only proof in every frame for arbitrary weights. They are not counterexamples to Ni's criterion.
