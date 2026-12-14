#!/usr/bin/env python3
"""Exact independent Ni-family checks, using cycle DP and integer arithmetic.

Only the Python standard library is required. E_graph.json is copied from the
previous return's raw_controls.json. No optimizer or floating-point arithmetic
is used to calculate values. All graphs are included in the resulting JSON.

DP correctness: after fixing the first cycle color, the state retains the last
color. Every edge lies either between a primary/extra global and an auxiliary
(a unary score), on the six-cycle (a transition or closing edge), or between two
extra globals (a constant). Maximization over the states enumerates all choices
implicitly; a maximizing path is retained and evaluated against the raw graph.

Boundary completeness: cut weights depend only on equality of colors, so one
restricted-growth string per equality partition of the three primaries plus
active extra globals covers the soundness maximum. Canonical completeness is
computed separately on all 27 tuples in {0,1,2}^3, with globals colored 0..k-1.
The first three globals have no incident edges and cannot affect values.
"""

from __future__ import annotations

import argparse
from fractions import Fraction
from itertools import combinations, product
import json
from pathlib import Path
from time import perf_counter


def read_E(path):
    graph = json.loads(path.read_text())
    assert graph['primaries'] == [0, 1, 2]
    assert graph['auxiliaries'] == [3, 4, 5, 6, 7, 8]
    assert graph['vertex_count'] == 9
    assert all(isinstance(w, int) and w > 0 for _, _, w in graph['edges'])
    assert len(graph['edges']) == 18
    assert len({tuple(sorted((u, v))) for u, v, _ in graph['edges']}) == 18
    assert all(0 <= u < 9 and 0 <= v < 9 and u != v for u, v, _ in graph['edges'])
    aux = set(graph['auxiliaries'])
    neighbors = {u: [] for u in aux}
    unary = {u: [] for u in aux}
    for u, v, w in graph['edges']:
        if u in aux and v in aux:
            neighbors[u].append((v, w))
            neighbors[v].append((u, w))
        elif u in aux:
            assert v in graph['primaries']
            unary[u].append((v, w))
        elif v in aux:
            assert u in graph['primaries']
            unary[v].append((u, w))
        else:
            raise AssertionError('unexpected primary-primary edge in E')
    assert all(len(v) == 2 for v in neighbors.values())
    assert all(len(v) == 2 for v in unary.values())
    order = [min(aux)]
    edge_weights = []
    previous = None
    current = order[0]
    while True:
        nxt, weight = min((v, w) for v, w in neighbors[current] if v != previous)
        edge_weights.append(weight)
        if nxt == order[0]:
            break
        assert nxt not in order
        order.append(nxt)
        previous, current = current, nxt
    assert set(order) == aux and len(order) == 6 and len(edge_weights) == 6
    return graph, order, edge_weights, unary


def raw_cut(graph, colors):
    assert len(colors) == graph['vertex_count']
    return sum(w for u, v, w in graph['edges'] if colors[u] != colors[v])


def max_A(k, x, extra, model):
    _, order, weights, unary = model
    scores = [[sum(w for p, w in unary[u] if c != x[p])
               + sum(c != d for d in extra)
               for c in range(k)] for u in order]
    best = None
    for first in range(k):
        states = {first: (scores[0][first], (first,))}
        for i in range(1, 6):
            next_states = {}
            for color in range(k):
                alternatives = [
                    (value + scores[i][color] + weights[i - 1] * (prev != color), path + (color,))
                    for prev, (value, path) in states.items()
                ]
                next_states[color] = min(alternatives, key=lambda z: (-z[0], z[1]))
            states = next_states
        for last, (value, path) in states.items():
            candidate = (value + weights[-1] * (last != first), path)
            if best is None or (-candidate[0], candidate[1]) < (-best[0], best[1]):
                best = candidate
    value, path = best
    colors_by_vertex = dict(zip(order, path))
    witness = tuple(colors_by_vertex[u] for u in range(3, 9))
    value += 3 * sum(a != b for a, b in combinations(extra, 2))
    return value, witness


def max_N(k, x, extra):
    constant = sum(a != b for a, b in combinations(x, 2))
    constant += 3 * sum(a != b for a in x for b in extra)
    alternatives = [(constant + 3 * sum(q != a for a in (*x, *extra)), q) for q in range(k)]
    value, color = min(alternatives, key=lambda z: (-z[0], z[1]))
    return value, (color,)


def make_graphs(k, E):
    # p0,p1,p2; g0,...,g{k-1}; private auxiliaries.
    amap = {i: i if i < 3 else i + k for i in range(9)}
    extra = list(range(6, 3 + k))
    a_aux = list(range(3 + k, 9 + k))
    a_edges = [(amap[u], amap[v], w) for u, v, w in E['edges']]
    a_edges.extend((u, g, 1) for u in a_aux for g in extra)
    a_edges.extend((g, h, 3) for g, h in combinations(extra, 2))
    q = 3 + k
    n_edges = [(u, v, 1) for u, v in combinations(range(3), 2)]
    n_edges.extend((q, v, 3) for v in [0, 1, 2] + extra)
    n_edges.extend((p, g, 3) for p in range(3) for g in extra)
    common = {'primaries': [0, 1, 2], 'globals': list(range(3, 3 + k)),
              'active_globals': extra, 'k': k}
    return {
        'I0': {**common, 'vertex_count': 9 + k, 'auxiliaries': a_aux,
               'edges': [(u, v, 2 * w) for u, v, w in a_edges]},
        'I1': {**common, 'vertex_count': 4 + k, 'auxiliaries': [q], 'edges': n_edges},
        'I2': {**common, 'vertex_count': 4 + k, 'auxiliaries': [q], 'edges': list(n_edges)},
    }


def equality_representatives(length, k):
    def visit(prefix, largest):
        if len(prefix) == length:
            yield prefix
            return
        for color in range(min(largest + 1, k - 1) + 1):
            yield from visit(prefix + (color,), max(largest, color))
    yield from visit((0,), 0)


def evaluate(k, boundary, model, graphs, canonical=False):
    x, extra = boundary[:3], boundary[3:]
    av, aw = max_A(k, x, extra, model)
    nv, nw = max_N(k, x, extra)
    globals_ = tuple(range(3)) + tuple(extra) if canonical else (0, 0, 0) + tuple(extra)
    witnesses = {'I0': tuple(x) + globals_ + aw,
                 'I1': tuple(x) + globals_ + nw,
                 'I2': tuple(x) + globals_ + nw}
    values = {'I0': 2 * av, 'I1': nv, 'I2': nv}
    for key, graph in graphs.items():
        assert raw_cut(graph, witnesses[key]) == values[key]
        assert all(0 <= color < k for color in witnesses[key])
    return {'boundary': list(boundary), 'values': values,
            'sum': sum(values.values()), 'witnesses': witnesses}


def direct_max(graph, k, fixed):
    best = -1
    for colors in product(range(k), repeat=len(graph['auxiliaries'])):
        assignment = list(fixed)
        for u, c in zip(graph['auxiliaries'], colors):
            assignment[u] = c
        best = max(best, raw_cut(graph, assignment))
    return best


def verify_k(k, model, crosscheck):
    E = model[0]
    graphs = make_graphs(k, E)
    boundary_rows = [evaluate(k, b, model, graphs)
                     for b in equality_representatives(k, k)]
    completeness_rows = [evaluate(k, x + tuple(range(3, k)), model, graphs, canonical=True)
                         for x in product(range(3), repeat=3)]
    C = []
    argmin = {}
    for t in range(3):
        rows = [row for row in completeness_rows if sum(row['boundary'][:3]) % 3 == t]
        ct = min(row['values'][f'I{t}'] for row in rows)
        C.append(ct)
        argmin[f'I{t}'] = [row for row in rows if row['values'][f'I{t}'] == ct]
    D = sum(C)
    B = max(row['sum'] for row in boundary_rows)
    W = sum(sum(w for _, _, w in graph['edges']) for graph in graphs.values())
    direct_checks = {'E_k4_primary_tuples': 0, 'A_k4_boundary_orbits': 0}
    if crosscheck and k == 4:
        for x in product(range(4), repeat=3):
            direct = direct_max(E, 4, list(x) + [0] * 6)
            dp, _ = max_A(4, x, (), model)
            assert direct == dp
            direct_checks['E_k4_primary_tuples'] += 1
        for row in boundary_rows:
            fixed = list(row['witnesses']['I0'])
            assert direct_max(graphs['I0'], k, fixed) == row['values']['I0']
            direct_checks['A_k4_boundary_orbits'] += 1
    expected = {4: ([48, 23, 23], 90, 94, 96),
                5: ([66, 35, 35], 132, 136, 138)}[k]
    assert (C, B, D, W) == expected, (k, C, B, D, W)
    return {'k': k, 'C': C, 'B': B, 'D': D, 'W': W,
            'ratio': str(Fraction(B, D)), 'completeness': str(Fraction(D, W)),
            'soundness': str(Fraction(B, W)), 'graphs': graphs,
            'boundary_orbit_count': len(boundary_rows), 'boundary_rows': boundary_rows,
            'completeness_rows': completeness_rows, 'minimizers': argmin,
            'maximizers': [row for row in boundary_rows if row['sum'] == B],
            'direct_crosschecks': direct_checks}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--input', type=Path, default=Path(__file__).with_name('E_graph.json'))
    parser.add_argument('--output', type=Path, default=Path(__file__).with_name('ni_family_exact.json'))
    parser.add_argument('--skip-direct-crosscheck', action='store_true')
    args = parser.parse_args()
    started = perf_counter()
    model = read_E(args.input)
    results = [verify_k(k, model, not args.skip_direct_crosscheck) for k in (4, 5)]
    data = {'status': 'EXACT_NI_FAMILY_PASS', 'method': 'integer six-cycle DP plus direct N enumeration',
            'source': 'https://arxiv.org/html/2611.01402v1#S5',
            'E_cycle_order': model[1], 'results': results,
            'elapsed_seconds': perf_counter() - started}
    args.output.write_text(json.dumps(data, indent=2) + '\n')
    print(json.dumps({'status': data['status'], 'elapsed_seconds': data['elapsed_seconds'],
                      'results': [{key: row[key] for key in ('k', 'C', 'B', 'D', 'W', 'ratio',
                                                           'boundary_orbit_count', 'direct_crosschecks')}
                                  for row in results]}, indent=2))


if __name__ == '__main__':
    main()
