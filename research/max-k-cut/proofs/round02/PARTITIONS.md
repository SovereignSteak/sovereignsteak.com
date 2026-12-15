# Nine and ten colors

These results use the ordinary-global hypothesis of checkpoint high/OTHER_RESULTS.md. Every ordinary name is active in at most one graph and may be treated as private there. Work with the selected witnesses attaining the required thresholds, in the tables' coordinate order and with type two reflected. These tests apply to components with the same law and allocations as in the checkpoint. All negative results in this note are table specific.

## Two joint distributions

Recall review/PARTITIONS.md. For each pair of words the prescribed common permutation of map labels gives uncut cost pS+(1−p)T if p is the probability of the words receiving the same label. S and T are the group-averaged same-map and different-map masses. Write C=δ+h·agreements for (δ,h) equal to (36,1080) or (114,4092). When S>C the cap on p is (C−T)/(S−T), otherwise one. Fixed comparisons remain unchanged. One joint distribution must supply all the probabilities.

The following complete word sets work, including all repetitions and arbitrary edges within the set. Here z runs over all extra names. The same transported conclusions apply after one common coordinate permutation.

| Colors | Label count | Patterns | Words |
|---|---:|---|---:|
| 9 | 3 | 01z, 0z0, 10z, 12z, 21z, z00 | 36 |
| 10 | 2 | 01z, 0z1, z01 | 21 |

In tables/parts.json choose a template (flag,v,mass) with probability proportional to its positive integer mass. For flag zero use label v[i] on pattern i. For flag one take a uniform bijection of the extra names onto 0 through k−4 and add the image of z to v[i] modulo the label count. Use one bijection throughout. Finally apply the uniform common permutation of labels. For different extras the two images are uniform ordered distinct integers. This gives the small sum in proof/parts.py. The script imports the checkpoint integer computation of the S,T caps, checks every pair and checks a clique requiring more than the available labels under the prior deterministic crossing tests. The nine-color clique also obstructs the old two-map rule. The 21 words at ten are all outside the 769-word set and include a pair with no agreeing position. The established ratios 90/91 and 2046/2065 therefore extend to these labeled components. These are distinctions for specified words, without a claim that a gadget cannot choose other witnesses.

## Obstruction to a universal random partition

On r+1 vertices every partition into at most r parts co-locates some pair. Thus the sum of the pair caps must be at least one. Exact upper bounds for the three fixed tables are below.

| Colors and maps | Words | Cap sum at most |
|---|---|---:|
| 9, two | 000,233,424 | 0.609446 |
| 9, three | 000,111,222,233 | 0.677299 |
| 10, two | 000,111,122 | 0.710955 |

This rules out universal row-independent random label partitions with the common random permutation and componentwise pair comparisons for those tables. The obstruction does not apply to redesigned maps or partitions depending on the sampled row.

## A stronger obstruction for the fixed 769-word table

Freeze high/K7_NEXT_RETURN/ten/O12_D1_D2.exact.json, its weights, symmetry sampling, old outputs and boundary colors. Require comparisons against every old word and each fixed slot. **No single omitted word can be added**, even with randomized new outputs depending on the entire sampled row and symmetry. The four orbits have sizes 42,42,21,126 with representatives 013,023,033,034.

Here is the separating argument. Use the input order 001,010,100. Fixed primary columns have words 001,010,100 and the fixed extras are constant. Keep a fixed column distinct from a private word with the same digits. A ray in tables/rays.json assigns nonnegative integer weights w(x,y) on ordered pairs of an omitted word x with an old or fixed comparison y. Entries are [fixed flag, six digits, coefficient] and are extended under simultaneous coordinate and extra-name permutations. Thus for any fixed x the linear combination of comparisons has invariant coefficients under its stabilizer. The cap sum is constant over its orbit O.

For row r with mass m_r, denote the old output on comparison y by f_r(y), using the pinned value for a fixed column. After transport the index x is uniform over O. At any specific symmetry element all the old comparisons are permuted bijectively, preserving the weights as a function of the transformed pair. Any new color has weighted cost at least the minimum over colors at that transformed index. The checker proves

    Σ_r m_r Σ_{x in O} min_c Σ_y w(x,y) [f_r(y)=c]
        > Σ_{x in O} Σ_y w(x,y) (114 + 4092·agreements(x,y)).

Divide by |O| to contradict the required comparisons for even one chosen x. Output renaming does not affect the minimum. The exact gaps divided by total coefficient weight exceed respectively 26.03, 32.47, 55.80 and 56.13 mass units. The proof recomputes each minimum from the table independently of the LP. This leaves open changing old outputs, reallocating masses, relaxing which edges must be tested or choosing new witnesses.
