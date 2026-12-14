# A sharp barrier for the five-color gadget criterion

## Definitions and claim

Let $I_t$, for $t=0,1,2$, be finite graphs with nonnegative edge weights, three ordered primary vertices, five named global vertices and private auxiliary vertices. Colors lie in $K=\{0,1,2,3,4\}$. For a boundary $b=(x,y)$, let $V_t(b)$ be the maximum cut weight over auxiliary colorings extending it. Write $y^\circ=(0,1,2,3,4)$. Put $S_t=\{s\in\{0,1,2\}^3:\sum_i s_i=t\bmod 3\}$ in lexicographic order, indexed from zero. Define

$$
 C_t=\min_{s\in S_t} V_t(s,y^\circ),\qquad
 D=\sum_t C_t,\qquad B=\max_{b\in K^8}\sum_t V_t(b).
$$

Then $34B\ge33D$. A gadget attaining equality has $D>0$. Symmetry of the input graphs is unnecessary for the lower bound.

## The finite evidence

Masses below are in units of $1/408$. Each type has a finite list of rows $(b,R,h,w)$ with nonnegative rational weight $w$. Here $R$ is an increasing list of witness indices, and $h:K^R\to K$ is a table in lexicographic order with the last coordinate varying fastest. The total weight at each full boundary is the same for all three types. It sums to 408. The common marginal uses 63 boundaries with canonical globals and 12 where the last two globals coincide. The latter have total mass 12.

The file also supplies nonnegative allocations $q_{R,s}$ for $s\in R$. Set $q_s=\sum_{R\ni s}q_{R,s}$. For each type, each $q_s=44$ and $\sum_s q_s=396$. Write $c_s(u)$ for the color of fixed vertex $u$ in $(s,y^\circ)$. Brackets below denote the indicator of a proposition.

1. **Two fixed vertices.** For every pair $u,v$, the checker verifies $\sum_r w_r[b_r(u)\ne b_r(v)]\ge \sum_s q_s[c_s(u)\ne c_s(v)]$.
2. **Two auxiliary columns.** For every scope $R$ and local states $a,a'\in K^R$, it checks
   $$
    \sum_{r:R_r=R} w_r[h_r(a)\ne h_r(a')]\ge
    \sum_{s\in R}q_{R,s}[a_s\ne a'_s].
   $$
   Equality of local states gives zero on both sides.
3. **One fixed vertex and one auxiliary column.** For fixed $u$, the checker calculates
   $$
    L_{u,R}(a)=\sum_{r:R_r=R}w_r[b_r(u)\ne h_r(a)]-
                 \sum_{s\in R}q_{R,s}[c_s(u)\ne a_s].
   $$
   It verifies $\sum_R\min_{a\in K^R} L_{u,R}(a)\ge0$ for all eight fixed vertices.

Every row belongs to exactly one scope. For arbitrary full columns $f,g\in K^9$, use $a=f|_R$ and $a'=g|_R$ in item 2 and add over scopes. The left counts each row once. The right counts witness $s$ with coefficient $q_s$, including when scopes overlap. For item 3, $L_{u,R}(f|_R)$ is at least the displayed minimum for every $R$. Summing proves the full fixed/column inequality. Independent attainment of the local minima is unnecessary. This point permits the 30 overlapping type-0 scopes. Identical full columns give zero on both sides of item 2.

## From the finite check to arbitrary graphs

Fix a type. At each of its nine canonical satisfying boundaries choose one optimal extension to the gadget’s auxiliaries. Each auxiliary $v$ now has a column $f_v$ recording its nine colors. A certificate row sends each fixed vertex to its indicated boundary color and every auxiliary to $h_r(f_v|_{R_r})$. This gives one simultaneous legal assignment to every vertex. For each edge the full-domain inequality above bounds its expected cut indicator below by the weighted sum of its cut indicators in the nine chosen extensions. Multiply by the nonnegative edge weight and sum over the finite graph. The optimal extension at the sampled boundary can only increase that row's cut. Thus, with $\mu$ the normalized common marginal,

$$
 \mathbb E_{b\sim\mu} V_t(b)\ \ge\
 \sum_{s\in S_t}(q_s/408)V_t(s,y^\circ)
 \ \ge\ (396/408)C_t .
$$

The second inequality uses $V_t(s,y^\circ)\ge C_t$. Summing the three expectations uses one and the same boundary distribution. Its expected total is at most $B$, so $B\ge(33/34)D$. This reasoning also applies when $D=0$.

## Attainment and the published criterion

The baseline construction $(2A_2,N_2,N_2)$ has $C=(66,35,35)$, $D=136$, $B=132$, and total edge weight 138. Rebuilding its edges from the base gadget and enumerating all 52 equality patterns of the three primary and two incident global colors gives these values. The remaining three named globals have no incident edges in this example. The boundary payoff is invariant under all primary permutations, which verifies the primary-swap hypothesis in Theorem 4.1 for the attaining example. Combining its ratio with the universal inequality proves the precise minimum for that criterion. [Ni, Theorem 4.1 and Section 5](https://arxiv.org/html/2611.01402v1#S4)

The weight-six edge between the last two globals also explains the necessity of collisions at equality. At the sharp ratio the baseline exhausts the total expected lower bound. Every nonnegative weighted edge slack must vanish. Its two globals differ at all canonical witnesses, so the marginal cuts that edge with probability 396/408. The actual marginal assigns the complementary 12/408 to their collision.

At the sharp ratio, every positive row also has to give an optimal baseline coloring at its boundary when applied to optimal completeness assignments. To see this, insert the actual row cuts between the expected boundary optima and the witness lower bounds in the proof above. Baseline equality leaves zero total slack. A positive-mass row with a suboptimal cut would contribute strictly positive slack. The argument applies to any choice of completeness optimizers, so it covers their Cartesian product on the witnesses a row reads. This justifies the baseline filter used during discovery. The offline row-pullback check enumerates those choices for each positive map and evaluates the resulting assignments on the raw edges.

## Evidence and independence

`checkers/check_full.py` sums cut weights on listed rows and computes local minima directly. `checkers/check_agreements.py` independently groups vertex and state labels by equal output color and forms exact agreement matrices to obtain distances. Each program reads only the flat certificate and checks the three types separately. The second recomputes fixed/fixed cut weights from the individual rows. Neither uses an orbit, an optimizer or a discovery routine. The matrix rebuild and rational basis recovery in `reconstruction/` provide separate provenance. Type 2 was generated from type 1 by color/coordinate relabeling and is checked from its own expanded records. All probability, feasibility and attainment claims above use integer or rational comparisons.
