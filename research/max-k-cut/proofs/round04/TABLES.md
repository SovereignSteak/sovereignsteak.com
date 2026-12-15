# Charging selected witness loads in boundary comparisons

This gives the comparison used in INTEGER.md. The older construction is in Round 03 INCIDENCE.md and checkpoint 01 high/K7_NEXT_RETURN/PROOF.md §§2–3. The new charges depend on the actual colors in the chosen satisfying witnesses. The last two modes exploit an exact deficit array.

## Rows and symmetry

Set Q=2142. In each type fix one optimizing private coloring per satisfying input. In lexicographic order the input list consists of triples with the required sum, followed in each row by globals 0 through 6. A scope R indexes several rows, starting at zero. The word of a private vertex lists its colors there. A table entry consists of a boundary b, a scope, a function h on all words of length |R| (base seven, first digit most significant) and a positive mass. Color every private vertex by applying h to its word. This is one joint cut, irrespective of the private graph. The total mass is Q. The comparison side uses nonnegative allocations theta to input positions of scopes totaling q in each graph. It therefore contributes at least qD across the graphs.

Use uniform permutations of the primaries, of extra digits together with their slots, and of ordinary digits together with their slots (rotations only in type one). These transport canonical inputs and fixed roles. For each relabeling take the already selected physical witnesses at the transported inputs, read their digits in table coordinates and take the indicated cut, returning the slots to their physical positions. No invariance of a graph or of the witness choices is required. Type two uses the type-one construction under negation of digits and ordinary names. This reverses the ordinary orientation.

For a physical edge compare its mass of cuts to the theta-weighted witness cuts. Take this difference before averaging. The optional transfers add a signed value at one position and subtract it at another with the **same input**. They apply to a specified fixed role and private digit or to an unordered pair of distinct private digits. The two terms cancel for each physical edge and each relabeling because the witnesses are fixed.

## Charges before minimization

For a primary-private edge subtract the following amounts in addition, per unit of edge weight. The amounts may be signed. The suffix U means that the other primary digits agree, D that they differ.

* In type zero use just R=(0,) and (1,2). For each ordinary private digit subtract three times the sum of the fee on zero and that on zeroU or zeroD. The singleton covers a uniformly random constant input. The two positions of the other scope are each uniform on the six permutations. Multiplication by three therefore counts each of the nine inputs once in expectation.
* In type one use R=(0,1,3), the three one-minority inputs with majority zero. At a private digit one higher modulo three than the primary subtract three times the fee on opp plus three times its suffixed fee. At one lower use same instead. The target sums are respectively two and zero. In type two read after reflection. There are three positions each uniform over nine inputs, giving the same multiplier.
* For an ordinary-private edge in the nonzero tables, at normalized slot j and each of the three positions subtract three times the fee on f_j if its private digit is j+1 modulo three, or on b_j if j−1 modulo three. This counts precisely the occurrences in INTEGER.md. For each physical input and edge, reflection where needed and the rotation sending its majority to zero determine j uniquely. The position probabilities already account for the slot rotation. There is no second slot factor.

No other private charges are subtracted. The ordinary digits here are witness colors, unrelated to how many ordinary slots collide in a map output. For primary loads the graphs have no PP or PG edges when these charges are used. Extra attachments to fixed primaries or ordinary names cannot supply ordinary colors in a canonical witness.

## Local inequalities

Average the residual for a scope first over the subgroup preserving its input set. It permutes the positions, private words and marked fixed slot together. For every pair of private words the averaged residual is nonnegative. Equal words have zero residual. For an edge with one fixed endpoint take the minimum over words at each fixed slot after this averaging. Average these lower bounds within each fixed block and add over scopes. Indeed averaging also over the rest of the group gives the full uniform average, and the orbit of each slot is its block. The estimates are valid even when a vertex occurs in many scopes. For fixed-fixed edges average the full residual within each block pair.

Write h,g for fees on H,G. The nine resulting coefficients must dominate, in order PP, PG, PE, GG, GE, EE and the private contacts to P, G, E,

    2h, h+g, h, 2g+fee(O), g+fee(GE), fee(EE),
    h+fee(p_t), g+fee(g_t), fee(z_t).

Here E means extra names. Subscript 1 in fee keys combines both nonzero types. Missing fees vanish. This is just incidence counting. The projected branches omit PP and PG only after their weights vanish. There is a further omission in b2 explained below. Thus the total constructed cut mass is at least qD plus the signed fees times their actual statistics, including the earlier subtractions returned to the right-hand side.

## Upper bound and offsets

Let λ_t be the mass-Q distribution on boundary equality patterns. Keep three primaries, all extras and either all ordinary slots or just slots 0 and 1 with the third isolated. One can use a histogram for the uniformly permuted extra slots. A common pattern permits simultaneous realization, by extending each correspondence of used colors to a permutation. Hidden slots are isolated and can be pinned consistently. This argument includes every collision. Under projection, reflection yields the reversed visible pair by cyclic invariance. With all names it swaps 1 and 2. The constructed cut mass is at most Σ_t λ_t·V_t.

1. In common mode all three distributions coincide. The upper bound is QB.
2. In adjust mode they agree except on canonical patterns. Call a pattern normal if the four extra slots are distinct and no primary uses their colors. It is canonical if also the two visible ordinary slots are distinct and avoid extras. Complete the missing digit using the seventh color and read the primary sum. Each law has the same canonical mass m. On this set V_t=C_t−δ_t with the table in INTEGER.md. Since D−B=4, the upper bound becomes QB−adv with

       adv = Σ_t Σ_canonical λ_t δ_t − 4m.

3. In blind mode (b2 only), g0=0. First move all fixed GG and GE edges from type zero to a nonzero graph. The boundary sum is unchanged pointwise, the moved weights are always cut canonically, and the shifts in the individual C_t are constants. Thus D, all δ, chosen private witnesses and every statistic used here are preserved. We may omit the two fixed blocks in type zero. Its V_0 now ignores ordinary slots entirely. Compare all three laws to λ_1. Off the normal set λ_0 and λ_1 agree after forgetting ordinary slots. On the normal set δ_0 equals three exactly for two distinct primary colors and zero otherwise, by completing the ordinary names arbitrarily to a canonical boundary. The normal masses coincide. Also λ_2 agrees with λ_1 off the canonical set. Subtract the following from QB, using cancellation of the constant parts on each varying region,

       adv = Σ_normal (λ_0−λ_1) δ_0 + Σ_canonical (λ_2−λ_1) δ_2.

In each branch evaluate qD−QB+adv plus the signed fees at the stated lower bounds for positive fees and upper bounds for negative fees. Strict positivity gives a contradiction. The value of q alone carries no guarantee here.

## Exact implementation

The three comparisons for 178 are in proof/lines.py and the 29 for 237 in proof/scale.py. In certificates/lines and certificates/scale the suffixes a, b and fees designate the two map files and their coefficients. Each comparison recomputes the nine residual bounds twice by different orbit traversals in loads_a.py and loads_b.py. The first also computes λ by ordered patterns. Independently marginal.py groups colors using primary counts, extra counts and visible ordinary membership, including direct type-two transport, and checks the offsets again. Floors in the transcript are for display only. Every decision uses integers or rational arithmetic.
