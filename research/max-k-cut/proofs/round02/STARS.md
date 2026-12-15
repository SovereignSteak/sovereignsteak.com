# Seven colors, weighted stars of every order

## Statement and reduction

Take any finite private star in a nonzero graph, including all its private-to-boundary edges. Give the edges arbitrary nonnegative real weights. Write F for the maximum cut of these edges at a pinned boundary. With the laws of checkpoint 01, type one satisfies

    E_{μ′} F ≥ (117/119) A₁(F).

The type-two assertion exchanges the ordinary digits and names 1 and 2 and uses μ. No leaf omissions, degree restriction or restriction on the number of copies of a word is needed. This includes every four-vertex star.

Use the definitions in the embedded checkpoint, high/TRIPLES.md and high/K7_NEXT_RETURN/PROOF.md §§1–3,5. The ten boundary slots are three primaries, three ordinary names and four extra names. At the nine type-one inputs the globals have their named colors. Input u[3a+j] has primary color a except for digit a+1 modulo 3 at position j. Indices start at zero. A₁ denotes the uniform average there. The reflected law M=2142μ′ on ordered equality patterns is certified by the checkpoint, including collisions. Denote total edge weight by W and the minimum uncut weight by ℓ so F=W−ℓ. Our target is

    M·ℓ ≤ 36 W + 234 Σ_{u} ℓ(u).                                      (1)

Choose any joint optimum on each input. Group by majority a, rotating ordinary colors and ordinary slots together to put that majority at 0. In this frame the three inputs are 100,010,001. Each vertex has a word of three chosen colors, coded in base seven. The fixed words in order are the three primary columns then seven constant words. For an edge e let A_e count agreements in this group. Let η_e be the seed correction on a private attachment to an ordinary name and zero otherwise. Write L for the checkpoint mass 2142 on 192 patterns from high/pairs/pair7.json.gz. The pair checks show that the average of its three ordinary-slot rotations is M and the three corrections sum to zero. The seed target in this frame is

    L·ℓ ≤ Σ_e (36 + 702 A_e + η_e) w_e.                               (2)

If (1) fails, (2) fails in at least one frame by averaging. Work there. Primary permutations act on the word positions too. Extra-name permutations act on corresponding word digits. These symmetries preserve both laws, the canonical sum and the comparisons, with output labels aligned at each pattern. This argument uses neither gadget symmetry nor distinct boundary colors.

## What remained after the old tables

The old seed tables give a center color distribution for each pattern and conditional allocations for listed leaf words. Transports with identical center laws can pool their supported leaves. Repeated leaves may sample separately. A leaf equal to the center word may copy the center color since the joining allowance is 2142. For the 252 universal center words the old tables suffice directly. For the remaining five orbits, proof/stars.py transports all center atoms, including unused colors, normalizes rational scales, and intersects the requirements to hit every missing set. At each step it retains inclusion-minimal hitting sets. Any set containing a discarded superset already contains a retained subset. The only minimal gaps are pairs.

| Center code | Word | Minimal missing leaf sets | Three-leaf orbits | Four distinct words |
|---|---|---|---:|---:|
| 9 | 012 | 50,112 | 77 | 74 |
| 10 | 013 | 50,168 | 141 | 138 |
| 66 | 123 | 107,169 | 141 | 138 |
| 74 | 134 | 157,225 | 131 | 129 |
| 114 | 222 | any two of 171,228,285,342 | 45 | 43 |

These are gaps in simultaneous coverage by those transported tables. There is no minimal three-leaf gap. To list all uncovered three-leaf multisets, append any word to each minimal pair, sort and minimize under the center stabilizer. The full list of 535 representatives, 522 with all four words distinct, is tables/gaps.json. The checkpoint separately rechecks the old strict seed separators on the true reflected law. None refutes (1).

## Mixing the two laws before attaching leaves

Write t=h/e, where e and h are the first two fields in a stored center record, and N=(1−t)L+tM. Choose a list of slot charges for the center and one for each leaf. A repeated index means repeated payment. Write T_e for the resulting count on the physical edge. The lists below guarantee

    Σ_e T_e w_e ≤ Σ_{s=3}^8 ℓ(u[s]).                                  (3)

The tables allocate N to colorings with each edge's mass of coincidences at most

    (1−t)(36 + 702 A_e + η_e) + t (36 + 234 A_e + 234 T_e).             (4)

For each boundary draw the center color from its mass distribution. Conditional on this atom, take the indicated leaf allocations independently. This produces an actual joint coloring law on the entire star. The total loss of this experiment bounds N·ℓ from above. Equations (3) and (4) contradict simultaneous strict failure of (1) and (2). It is essential that each center table works for all the prescribed leaf alternatives. A different mixture coefficient for each leaf would not give this argument.

## Off-group charges

Center slots 0 through 9 refer to the fixed boundary in order. Each leaf has its own slots 0 through 9 and slot 10 for the edge to the center. Let I={0,1,2,3,6,7,8,9}, J={0,1,2,4,6,7,8,9}. Every input of the second block u[3..5] sees all seven colors on I. The third block u[6..8] does so on J.

* For every center, a leaf with word 114 can use three copies each of a slot from I and one from J. Indeed each block costs at least three times the corresponding minimum attachment. For centers 10 and 66 the alternatives with six copies of one primary p are omitted. If both minima use p, at four of the six inputs the slots still see every color after removing p. Let b be a cheapest slot in the union excluding p. Four hits costing at least w_b and two costing at least w_p cover three of each since w_b ≥ w_p. The pair p,b can be put in the required block order. This bound applies to actual leaf assignments regardless of center colors.
* For centers 9,10,74 use no center charges. All other leaves can use zero.
* For center 66 read the actual center color c in an optimum at u[5]=112 with globals fixed. Charge every center attachment of color c there. For each leaf other than 114, for each of the seven possible leaf colors at that input, the checker requires a certified list contained in the matching incidences among the ten slots and c, with no duplicates. This pays only from the one input. The 114 leaves use their separate edges and the six-input rule above.
* For center 114 select, in each remaining block, an input attaining the least **whole-star** loss of that block, with an optimal coloring. Three times each selected loss is affordable. Choose any center hit a in I and b in J at the respective inputs. Charge each three times. Up to simultaneous primary and extra permutations these ordered choices give eleven cases. When b is an extra, the selected third-block center color is b−3. For every other leaf needing a nonempty list besides word 114, the checker tests that its permitted triple charges see every color on each possible selected third-block boundary augmented by that center color. Thus the leaf can charge three times one actual hit. These charges come from distinct edges of the selected whole-star optima. For a 114 leaf one can still pay its two block minima out of its own contributions to those same tripled optima. Empty lists need no payment.

These alternatives prove (3) for any finite collection of leaves. All centers use a single table per selected case. The arguments permit ties and zero weights.

## Reading the certificates

The baseline denominator is D_seed. Normalize each pattern in order of first appearance, and sort all 381 patterns from the three rotations. Each file tables/i_tag.gz contains JSON [i,[e,h,P],rows]. Atom [7r+c,m] gives mass m/(e D_seed) at pattern r with center c. Every leaf row [word,list,defaults,d,exceptions] splits each atom in units of 1/(d e D_seed). An exception [j,color,n] takes n units from atom j. Its default receives exactly d times the atom numerator less all its exceptions. The verifier rejects negative remainders, checks pattern sums and all 10 center and 11 leaf comparisons by integer arithmetic. It constructs the charge alternatives independently of pricing. There are 21 laws and 8,137 conditional allocations.

## Consequences

For each nonzero type choose nine canonical optima. Restrict equal full nine-digit words to one vertex and pin matches to boundary slots. This preserves the canonical average and cannot increase the opposite-law optimum. Delete loops and combine parallels. Peeling private vertices with fewer than seven distinct positive neighbors contributes a constant by reverse coloring. The checkpoint verifies all 45 boundary comparisons and the triangle theorem. By additivity of deficits and the two signed laws, a strict improvement requires in **each** nonzero type a remaining positive-deficit component of at least four distinct nonboundary words which is not a star. This holds for every choice of nine optima. The positive contrast, primary and shared ordinary tests of checkpoint 01 still apply. If either type reduces entirely to covered components, B/D ≥ 117/119. The old attaining family qualifies. No inference of swap symmetry for a quotient is used.
