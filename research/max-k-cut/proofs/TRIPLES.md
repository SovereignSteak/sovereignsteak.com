# Seven colors, all components of order at most three

## Statement

Use the definitions and the verified signed-law reduction in K7_NEXT_RETURN/PROOF.md §§1–3 and §5. The boundary has three ordered primaries, three ordinary globals and four extra globals. Fix arbitrary nonnegative real weights on a triangle of private vertices and on all 30 private-to-boundary incidences. Zero weights are allowed. Let F be the optimum cut of this component with the boundary pinned. Let A_t be the uniform average over the nine canonical inputs of type t, with globals set to their names. For type one we have

    E_{μ′} F ≥ (117/119) A_1(F).

Exchanging ordinary names and digits 1 and 2 gives the type-two estimate under μ. Hence all three-vertex components, including paths, can be omitted from the signed penalty. There are no restrictions on attachment weights, degree or boundary collisions in this statement.

## What the seed proves

Write w for the 33 nonnegative edge weights. List ten attachments per vertex in vertex order, then the internal edges 01, 02, 12. Write W for the sum of all weights. For a boundary b and private color tuple z let I(b,z) be the 0–1 vector of equalities on those edges. Write ℓ(b) for the minimum of I(b,z)·w. Then F(b) = W − ℓ(b).

Use M = 2142 μ′. The required estimate in loss form is

    ∑_b M(b) ℓ(b) ≤ 36 W + 234 ∑_{u in S_1} ℓ(u).                       (1)

Take an optimum at each input. Group the inputs by majority digit a, and within a group order them by minority position. Relabel each ordinary digit and its name by subtracting a modulo three. Leave extras alone. In this frame the ordered inputs are 100, 010, 001 with globals fixed. Each vertex has a three-digit word. Fixed slots have these three primary words followed by the seven constant words. Use base-seven indices with the last digit varying fastest.

Take L, of mass 2142 on 192 normalized boundaries, from pairs/pair7.json.gz. Write η for the three ordinary-slot adjustments, divided by the stored denominator. Let E repeat the ten-slot vector of adjustments at each vertex, with zeros on all slots outside the ordinary block and zeros on all three internal edges. The pair checker proves these facts.

* L is invariant under primary permutations and extra-slot permutations, up to relabeling output colors. Equality patterns normalize labels in order of first occurrence.
* The average of the three rotations of L on the ordinary global slots equals M on **all** ordered equality patterns. The reference file pure7b is reflected before averaging. The equality is checked by enumerating all 432 permutations and rotations per row, retaining multiplicities, including at collisions.
* The three entries of η sum to zero.

Let A be the sum of the three incidence vectors at the chosen group optima. Each entry counts agreeing positions of two words. Our local target is

    ∑_b L(b) ℓ(b) ≤ (36·1 + 702 A + E)·w.                              (2)

Weights here are indexed in the relabeled frame. In physical labels normalized slot i goes to i+a modulo 3. Thus the correction on each physical attachment sums to zero over a. Averaging (2) gives (1). In particular, if (1) fails strictly, at least one group fails (2) strictly. We work in the frame of that group. The true law M and the set of nine inputs are invariant under this rotation, as well as simultaneous primary or extra permutations. The same transformations act on words, attachment positions and normalized boundaries. Permuting the three private vertices merely permutes edge coordinates. This explains the orbit reductions below.

Repeated private words can be identified. In that group the right side is unchanged by summing weights for identical incidences. Internal edges between copies always cost 2142 per unit weight on the right and at most that on the left. The pair certificate proves (2) for at most two distinct words, with every copy using the same color. This argument also applies to an arbitrarily large component in any group with at most two words.

## Genuine joint allocations

In the remaining cases a direct certificate splits the mass of each boundary into color tuples. If the resulting expected vector of uncut incidences in mass units lies componentwise below 36·1 + 702 A + E, multiplying by w and minimizing proves (2). No compatibility of distinct pair certificates is assumed.

A path certificate instead fixes the law of the center color at each boundary. This gives atoms (boundary, center color) of mass p. For each eligible leaf word the certificate splits each atom into leaf colors of masses m_c summing to p. One can sample every requested leaf independently conditional on the same atom. This proves the path bounds whenever the center distribution is shared. A leaf with the center word can copy the center. Repetitions are harmless.

This gives the stronger star result recorded by checkstar.py. For 252 of the 343 possible center words the same center distribution works with all leaves. For other centers any family covered by a single point is valid. One must meet such a test separately in each majority group to invoke (2) this way. Across simultaneous symmetries there are 25 center classes. The checker actually transports each distribution, using the induced color permutation on present labels and an increasing bijection on absent labels. It merges leaf sets only for identical transported center distributions. There are 30 center points and 3,707 leaf tables. Of 20,000,673 paths on distinct words with specified center and unordered leaves, only 96 in five orbits need more. The exact path alternatives use the argument in the next section with edge 12 omitted. checkbridge.py also minimizes on the integer weight examples in obstructions.json and verifies strict failure of (2) and strict satisfaction of (1) in each. The failures concern the fixed seed.

For a triangle, independent conditional sampling has additional uncut mass ∑_c m_c n_c / p at an atom of positive mass p, where n is the other leaf split. In checktri.py the rational products are rounded **up** in units of the center denominator. This still fits the third-edge cap on 48,873 orbits. The direct T and R files supply full joint assignments on another 16,336 orbits. The checker validates conservation, all ten loads at each vertex and all three internal coincidences. It enumerates the simultaneous action on every certified triple, checks disjointness, and counts images in the entire set of unordered triples of distinct words. There is no restriction on whether the chosen private colors at an input form a proper coloring.

## What replaces a failed seed inequality

For the six representative triples in the table, we prove it is impossible to violate both (1) and (2) strictly. Word order matters for decoding the certificates.

| Word indices | Private words | Deterministic plans | Mixtures |
|---|---|---:|---:|
| 9, 50, 112 | 012, 101, 220 | 142 | 116 |
| 10, 50, 168 | 013, 101, 330 | 64 | 28 |
| 59, 114, 169 | 113, 222, 331 | 134 | 168 |
| 66, 107, 169 | 123, 212, 331 | 246 | 559 |
| 74, 157, 225 | 134, 313, 441 | 26 | 1 |
| 114, 171, 228 | 222, 333, 444 | 200 | 89 |

A deterministic plan selects one output triple at each boundary in L or M. Let C be its aggregate uncut vector in the corresponding mass units. For a plan of kind g define its excess vector by

    g=0, L plan       V = C − 36·1 − 702 A − E
    g=1, M plan       V = C − 36·1 − 234 A.

Let T be the sum of incidence vectors for optimal extensions on the other six canonical inputs. Under simultaneous strict violations of (1) and (2), every plan obeys

    (V − g·234 T)·w > 0.                                               (3)

Indeed, every plan costs at least the corresponding sum of minima. In the group under consideration A records exactly the three chosen witness losses. No condition on properness of the other six extensions is used.

Each stored mixture gives nonnegative integer multipliers m_r of positive total, and a threshold vector t with

    ∑_r m_r V_r ≤ 234 (∑_r g_r m_r) t                                  (4)

componentwise. Whenever t·w ≤ T·w, this contradicts the sum of (3) with those multipliers. It is unnecessary to use the same measure for all plans. The contradiction uses the two strict inequalities together. These alternatives make no assertion that (2) holds on its own.

Here is the exact finite test that supplies such a mixture for every w.

1. For each of the other six canonical inputs enumerate all 343 private color triples. Retain only incidences on a chosen subset of the 33 coordinates. The subset is recorded as the nonzero entries of a mask. It can be arbitrary since dropping nonnegative costs is safe. Discard a projected form when its support strictly contains another available support.
2. Ordinarily take the product of these six lists. Some choice sums to a vector u ≤ T componentwise. In the cases beginning with 59 and 114 use two lists instead. Within each of the two remaining majority groups take the union of the three projected lists, again discarding supersets. Triple each form. For any w, three times the cheapest form in this union costs no more than the sum of the three actual losses in that group. Thus some resulting u satisfies u·w ≤ T·w. No componentwise claim about T is needed in this variant.
3. Verify that every such u dominates a stored t componentwise. The checker can terminate a branch as soon as its partial sum dominates t, since subsequent additions are nonnegative. Negative entries of t are permitted. In the path-only certificate for 114 the cheaper bound instead uses three times the minimum center attachment on a set of slots seeing all seven colors in each input of the respective block. The checker tests this visibility explicitly.

This closes all six representatives. The other six exceptional orbits each have the property that **every column of the three words permutes 2,3,4**. No primary color equals any of these. Every such column has identical cost when transferred to any of the three inputs in its majority group, with the same weights and global names. Repeating the cheapest column therefore gives another optimal choice at all three inputs. This gives the last representative in the table up to vertex permutation. In particular the scalar right side of (2) is preserved. This step need not transport an allocation for the original triple.

The count is 48,873 + 16,336 + 6 + 6 = 65,221 orbits, expanding to all 6,666,891 unordered triples of distinct words. In particular (1) holds. As an independent diagnostic, separators.py checks integer rays for the twelve exceptional seed orbits by minimizing over all 343 assignments at every seed boundary, at its rotations and on the nine canonical inputs. For each ray the specified first three assignments are optimal, (2) fails strictly, and (1) holds strictly. These examples prove genuine limitations of the fixed seed.

## Scope of the result

Remove private vertices of positive-edge degree below seven repeatedly. Reverse coloring cuts all edges lost at removal, adding a constant. In each remaining nonzero graph let d_t sum the positive parts of A_t(F) − A_{3−t}(F) over components still untreated. With r = 117/119 the signed-law argument gives

    B ≥ rD − (6/17) min(d_1,d_2).

Thus strict improvement requires a positive-contrast component of order at least four in **each** nonzero graph. If either graph has only components of order at most three, the sharp value is r, attained by the known construction with singleton nonzero private vertices. There is no restriction on type zero or on the opposite nonzero graph.

Two further consequences clarify the use of words for larger components.

* If one can choose nine optima partitioning the vertices into at most three common classes, with identical full words within each class, contract each class. The contracted cut is bounded above by the original at every boundary and agrees at all nine chosen inputs. Internal edges within a class never contribute under this restriction. The theorem applies to the contracted component.
* If the partition varies by majority group, the two-word test still works independently in every group. The direct three-word certificates also work group by group outside the exceptional orbits. For the exceptional mixed inequalities the quotient on the other six inputs might cost more than the original component. A three-word test with varying classes cannot be inferred from this proof alone.
