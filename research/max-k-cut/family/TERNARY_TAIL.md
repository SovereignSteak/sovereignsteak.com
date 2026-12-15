# Sharp ratio for the ternary witness class at every k ≥ 10

The source of the question is [Ziang Ni, arXiv:2611.01402v1, Sections 4–5](https://arxiv.org/html/2611.01402v1#S4). The claim here concerns the single-primary finite gadget criterion. Assume the first three globals are isolated. The other globals Z can have arbitrary incident edges. All graph edge weights are nonnegative.

For clarity, let \(V_t\) be the best cut at a fixed primary and global boundary. Let \(C_t\) be the minimum of that value on the nine canonical satisfying primary triples of sum \(t\) modulo three, with each global carrying its own color. Write \(D=\sum_t C_t>0\) and \(B=\max_b\sum_t V_t(b)\), with a common unrestricted boundary \(b\). The selected satisfying inputs are

- type zero, 000 and 012
- type one, 100, 010 and 001
- type two, 200, 020 and 002.

At each selected input assume an extension cutting weight at least \(C_t\) such that each auxiliary across its type's selected extensions either uses only colors 0, 1, 2 or has one fixed extra color throughout. The latter case can be represented by the corresponding extra global in all the comparisons below.

**Theorem.** In this class the exact minimum of \(B/D\) for every integer \(k\ge 10\) is

\[
  1-\frac{114}{57k^2+741k-720}.
\]

The graph in the accompanying THEOREM.md attains this ratio. Its ordinary witnesses meet the hypothesis. The rest of this note proves the matching lower bound, even for asymmetric graphs. At ten colors the value is \(2046/2065\). Unrestricted sharpness remains open.

## A polynomial certificate

Set \(s=k-10\ge0\), \(L=k-3=7+s\) and \(W=12390+1881s+57s^2\). Record an auxiliary's witness colors as a word. The primary words are 00, 01, 02 in type zero and 100, 010, 001 in each nonzero type, where type two first exchanges 1 and 2 throughout. Include all 9 or 27 possible words. A table assigns one output color to each word, including the primaries. Pulling this assignment back along the word labels yields one simultaneous coloring of the graph. Isolated globals can all be given zero.

For each degree \(d=0,1,2\), use the corresponding tables from tail_rows.json multiplied by \(s^d\), with the constant factor taken as one even when \(s=0\). Each mass is nonnegative. The complete unnormalized law has these marginal masses.

| Class | Primary prototype | Extra prototype | Mass |
|---|---|---|---|
| A | 000 | distinct 3 through k−1 | \(3042+342s\) |
| B | 100 | same as A | \(3420+342s\) |
| C | 012 | same as A | \(1140+114s\) |
| D | 013 | same as A | \(2394+342s\) |
| E | 012 | replace initial 3 by 4 | \(2394+741s+57s^2\) |

For each row average over the six permutations \(p\) of 0, 1, 2. At input word \((a,b)\), type zero reads its table at \((a,p(b))\). Each nonzero type reads its table at the permuted coordinates of its word. Average independently over permutations of the names of Z. These operations give the same primary and extra law across all three types. The checker compares the full joint distributions after primary averaging and before the common random permutation of Z. Their total mass is \(W\).

Use witness allocations \(q_0=4068+456s\) and \(q_1=W-114-q_0\) for type zero. Each nonzero witness gets \((W-114)/3\). The allocations in each type have nonnegative coefficients and sum to \(W-114\).

## Edge tests

For two word labels, the verifier checks, separately in each polynomial degree, that the mass separating the words is at least the sum of allocations of witnesses separating them. This uses exactly the six primary transports per row. Identical labels have zero on both sides.

For a word label and a named extra, every witness separates them. A row giving the word output color \(c\) has agreement probability \(m(c)/L\), where \(m(c)\) counts occurrences of \(c\) on its extra prototype. Every table output is at most 9, so \(m(c)\) is independent of \(s\). It equals \([c\ge3]\), adjusted in E by adding \([c=4]-[c=3]\). The checker bounds the total weighted multiplicity coefficientwise by \(114L=798+114s\). Dividing this polynomial inequality by \(L\) bounds agreement mass by 114.

For two distinct named extras, only E permits an agreement. Its conditional probability is \(1/\binom L2\). Its mass is exactly \(114\binom L2\). Thus the separation mass is \(W-114\).

This proves the required comparisons for every edge. All coefficientwise tests are sufficient because \(s\ge0\). Weight and sum the edge inequalities. The expected cut of the row colorings in type \(t\) is at least \((W-114)C_t/W\). Optimizing the auxiliaries at each boundary can only increase that value. Sum over the three types under the common law and bound the average by \(B\). This proves the theorem.

## Verification and discovery

Run `python3 -S -B check_tail.py` here, and run the accompanying `check_family.py` for the attaining graph. Only the Python standard library is required. The lower certificate has 50 constant, 14 linear and 3 quadratic representative rows across its two templates. No solver output is trusted.

The discovery calculation fixed the five class masses to make the component losses of the attaining graph tight. The E cycle incurs 114 at class B, the one-center star incurs 62 at C, and the primary–extra and extra–extra edges incur 114 at D and E respectively. These suggest masses equal to the weights of those components times 114 divided by the indicated loss. A receives the remainder. Existence of a certificate with those masses is sufficient, irrespective of whether another law works.

After the constant calculation succeeded, the linear and quadratic coefficients were solved separately, clearing the extra multiplicity denominator first. The discovery search used heuristic pricing. A failed search would leave optimality undecided. The verification needs only the exact rows and the Python programs included here.
