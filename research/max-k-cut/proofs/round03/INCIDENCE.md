# Degree restrictions from common boundary measures

We use the conventions of the embedded checkpoint high/K7_NEXT_RETURN/PROOF.md. A global is active in a graph if some incident edge has positive weight in it. Every assertion here allows all boundary collisions. The inequalities are lower bounds for the finite criterion and require no symmetry of the input graphs.

## A projected law for real weights

If at most two ordinary globals are active in more than one graph, then

    B / D ≥ 5789997721740986867276246140574730528091278115022514792499602950525444407066517
            / 5889455749701619449802745336173245588866617870000991229244386695703917318035593
          > 0.98311252649.

Use the table pair pairlaw. First turn every type-exclusive global into a private vertex of that graph and leave an isolated replacement. This preserves the joint maximum B because the private choices can be implemented simultaneously. Every old canonical witness remains possible, so D cannot decrease. Move the absent ordinary name to slot 2 by an ordinary rotation, preserving each type.

The common boundary test can now forget the color of that slot. Keep the three primaries, the first two ordinary names and all extras. For each row average over primary permutations, permutations of extra names and ordinary rotations for type one or all ordinary permutations for type zero. These actions also transport the matching inputs, private digits and fixed roles, as in the checkpoint. Normalize the retained equality pattern after projection, using an unordered histogram for the extra positions under their uniform permutation. The two resulting distributions agree exactly by proof/pricing.py. Type two reverses ordinary orientation. Its ordered pair of visible ordinary positions has the distribution of the reversed pair from type one, by cyclic averaging. Type zero is invariant under that reversal. Thus all three projected distributions coincide.

Draw a common projected pattern. For each graph draw its full row and symmetry conditionally, including any hidden color. Align its visible output colors by a permutation extending the bijection of used colors. The omitted slot is isolated and can be assigned any single common color. This preserves all cut comparisons, even when the hidden color coincided with a visible color. Averaging charges over **all** three ordinary slots remains valid for each visible physical attachment since the row construction still uses the full symmetry group before projection.

The same construction with three visible names is the usual full common-law test. The previous unrestricted endpoint is unchanged.

## Scoring each pair of certificates

Let H be total degree of the primaries, G total degree of ordinary globals, O the total ordinary-ordinary weight, J the total primary-primary weight. Write p0, g0, z0 for type-zero private attachments to primaries, ordinary and extra globals, respectively. The corresponding subscript 1 in data files combines the two nonzero types. All counts include weights.

Each matching pair of tables with fee file proves one inequality

    2142 B ≥ q D + Σ_a f_a a.

In the fee file every value is nonnegative. A minus prefix on a key changes the sign of its contribution. The inputs, nonnegative allocations of total q per type, common-law check, fixed comparisons, stabilizer averages and cancelling transfers are as in ../round02/INTEGER.md and checkpoint high/K7_NEXT_RETURN/PROOF.md §§2–3. The following details explain the modified check.

1. Fix an optimal extension at each canonical input once. The canonical allocation total q applied to these extensions gives at least qD. The common boundary gives at most 2142 B for the mass of the constructed cuts. Transfers cancel at identical physical edges and **identical** chosen witness positions. They remain legitimate on zero-row scopes.
2. In each graph average the fixed edge excesses within the six blocks PP, PG, PE, GG, GE, EE, with E denoting extras. For every fixed-to-private block minimize over private words after stabilizer averaging per slot, then average slots and sum scopes. Each resulting lower bound is valid for every physical edge in the block. The check for a private pair is nonnegative in every local orbit. Equal words receive no pair correction.
3. For fees h on H and g on G, the first six required coefficients are 2h, h+g, h, 2g+f_O, g, 0. The unary ones are h+f_p, g+f_g, f_z with the correct type subscript. Entries absent from a fee file mean zero. Both proof/pricing.py and proof/orbits.py compute the nine bounds by independent orbit traversals and proof/fees.py checks their exact agreement and all inequalities. The first traversal also performs the projected-law test. The second traversal supplies an independent check of the edge coefficients, without assuming a common full law when a slot is absent.

Signed fees permit q above 2106. Such q alone says nothing about an unrestricted gain. Each exclusion below substitutes the indicated corner into **one** inequality. No slack is pooled.

## Integer application

Assume nonnegative integer weights, actual D≤238 and strict 119B<117D. The inherited checks leave only (178,175) and (237,233). Privatize every exclusive active global. D is unchanged, since an increase of one violates the unrestricted bound with the old B. All necessary conditions can be applied afresh to this representative, with isolated names dropped from the active count. At least two ordinary names remain by the signed contrast test. Indeed if fewer than two remain, two zero ordinary attachment vectors can be exchanged on every nonzero component. Each active degree is at least seven. Thus G≥14.

The full laws ordinary and ordinary2 exclude G≥20 at the smaller scale and G≥24 at the larger. At 178 this forces exactly two remaining ordinary names, each of degree at most 12. Each aggregate weight at such a vertex is at most one by the deletion lemma, hence O≤1. The projected laws now apply.

| Pair prefix | Excluded at 178 in the two-slot case |
|---|---|
| tiny | G≥17 |
| hm | H≥68 |
| zmin, zmax | z0≤21 or z0≥29 |
| pmin, pmax | p0≤12 or p0≥18 |
| gmin, gmax | g1≤7 or g0≥3 |
| forkp014 | O=0 and p0≥14 |
| osplitg02 | O=0 and g0≥2 |
| osplit-z024 | O=0 and z0≤24 |
| t25H63 | O=0, p0≤13, g0≤1 and z0≥25 |

The last four rows cover O=0 by integrality. The smallest branch margin is greater than 0.08573 in mass units. Every fee and both exact maps are under certificates/incidence. The checker reports the floor in millionths. In particular at 178

    14 ≤ G ≤ 16,  O = 1,  63 ≤ H ≤ 67,  22 ≤ z0 ≤ 28,
    13 ≤ p0 ≤ 17,  g0 ≤ 2,  g1 ≥ 8,  J = 0.

The last claim follows from the deletion argument below. At 237 the new unconditional integer restriction is G≤23. Neither row is known to be attainable.

## Rechecking deletion and marks

The premises used are checkpoint review/integer/INTEGER_CUT_NOTE.md, high/conflicts/CONFLICTS.md, high/K7_NEXT_RETURN/MARGINS.md and the Round 02 saturation proof. In particular every positive primary-private and ordinary-private edge is cut in **every** satisfying optimum of its type. The primary-ordinary edge total is below one by the separate margin inequality, hence zero. All 27 canonical boundaries attain the joint maximum. The conflict, margin and saturation certificates are separate.

Write L=D−B, P=21L, h=H−P. Fix the other two primary digits. Each type gives one satisfying completion at the missing primary. Keep the chosen optimal extensions and delete that primary. The remaining boundaries agree. For reinsertion in each color i let w_i be its incident load in this joint partial coloring. Let u be total lost uncut weight at deletion and s the sum of satisfying values above the three minima. The cut after reinsertion is D+s+u−w_i. In particular d_p≥7L and H≥P.

At a private degree-seven vertex touching a primary all incident weights are one and all are cut. If one were uncut then every color would occur at least once among the neighbors. That would permit an optimal recoloring matching a primary, contrary to the conflict theorem. Mark a contact to the deleted primary if fewer than six colors appear on the other six neighbors. Of its marked neighbors originally colored i, all b_i can be recolored to avoid their neighbors after reinsertion in i. They form an independent set, since all their original incident edges were cut, and private vertices in different graphs have no edges between them. Each recovers one lost unit. Thus

    w_i ≥ L+s+u+b_i.

Sum over i, average over the nine remaining digit pairs, and sum over the three deletions. Every type sees uniform satisfying inputs. Every internal primary edge is uncut with probability one third and is counted at both deletions. Discard only the nonnegative satisfying excess. Thus

    h ≥ 14J/3 + Σ_v E b_v,

where b_v counts marked primary contacts at v. In particular h≤4 implies J=0. With a=2 primary contacts the colors differ with probability 2/3. In that event removing either contact cannot both leave six distinct colors, since the original seven entries use at most six colors and only members of a unique duplicate pair could have that property. With a=3 there is always at least one mark by the same argument. Consequently the total of (a−1)₊ at private degree-seven vertices is at most 2(h−14J/3). This argument verifies the analytical step in review/addedbounds/PRIMARY.md independently of its arithmetic checker.

## A refined order bound

Write n for active vertices, W for total weight and e for the number of remaining active extras. Put Z=22 or 28 as appropriate. The shared extras have degree sum at least Z+e. Each contributes at least one unit beyond its type-zero private attachments. Write f′ for their surplus over 7e, f=max(0,Z−6e), S=2W−P−7(n−3). Then f′≥f. A degree d vertex has every incident weight at most floor(d/7). Thus private vertices above degree seven have primary weight at most 3 floor(d/7) ≤ 1+2(d−7). Extra-to-primary weight is at most min(3e+3 floor(f′/7),7e+f′−Z). Count primary incidences, using at most n−5−e private vertices, the previous marks, and private degree surplus at most S−h−f′. After dropping the terms unfavorable to feasibility in h,J one gets

    P ≤ n−5−e + 2(S−f) + min(3e+3 floor(f/7),7e+f−Z).

To justify substituting f, if f>0 the second term inside the minimum is e at f and increases by at most f′−f. For f=0 each candidate for the minimum increases by at most f′. This also covers the discontinuous first term.

The balanced coloring check assigns colors uniformly subject to class sizes differing by at most one. If n=7m+r the uncut probability on every edge is [r(m+1)m+(7−r)m(m−1)]/[n(n−1)]. Its expected cut cannot exceed B.

Now give distinct colors to the three primaries, then greedily color the other vertices in uniform random order. With incident weight j already colored, the gain is at least (6j+(j mod 7))/7. Let R be the expected residue at a remaining vertex of degree d and primary weight a. Up to degree 20 all incident weights are one or two. With r single and s double contacts outside the primaries, the probability of i single and j double contacts preceding it is

    binom(r,i) binom(s,j) / ((r+s+1) binom(r+s,i+j)).

Minimize the expected residue of a+i+2j over every possible number of doubles, allowing none below degree 14. For d≥21 the complementary order gives at least ((d+a) mod 7)/2, and even zero suffices for the following planes. The checker proves

    R ≥ u + b a − c(d−7) − t 1[d=7](a−1)₊

with u=21/8 and (b,c,t) equal to (13/40,13/30,0), (31/100,233/600,0) or (3/8,7/12,3/40). For the tail use a≤3d/7 and the value at 21. Apply this estimate to ordinary and private vertices. Ordinary vertices have a=0. For extras use a separate correction C given by minimizing the sum of R−u−ba+c(d−7) over e degrees with total surplus at least f and 0≤a≤3 floor(d/7), using the computed lower bound on R below 21 and zero above. The dynamic program can cap d at 28+f. A larger degree can be reduced by seven, staying in the zero-residue relaxation and still meeting the required total, without increasing this relaxed minimum since 7c≥3b.

The internal primary weight contributes J in addition to 6W. Other primary contacts total H−2J and remaining surplus is S−h. Use the mark bound. The coefficients on h and J are b+c−2t and 1−2b+28t/3, both nonnegative. Dropping these terms proves

    7B ≥ 6W + u(n−3) + bP − cS + C.

The exact enumeration in proof/size.py starts from the reviewed inequalities and retains 2,117 of 4,169 rows at D=178 and 4,081 of 7,646 at D=237. Each row records n, the private upper bound n−5−e, W and e. See certificates/rows for the first failed test or retention. The active caps become 44 and 57. The private caps are still 36 and 49. These tests are necessary only.
