#!/usr/bin/env python3
"""Check a symbolic restricted MAX-k-CUT lower bound for every k >= 10.

Read TERNARY_TAIL.md for how to combine the three coefficient tests.
The standard library suffices. No search routines are imported.
"""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, permutations, product
import json
from pathlib import Path
import sys

# The coefficient of s^d has the indicated total mass and allocation.
# Here s = k - 10 and L = k - 3 = 7 + s.
TOTAL = (12390, 1881, 57)
ALLOCATION = (12276, 1881, 57)
WORD_Z_CAP = (798, 114, 0)            # 114 L
ZZ_CAP = (2394, 741, 57)             # 114 choose(L,2)
CLASS_MASSES = ((3042,3420,1140,2394,2394),
                (342,342,114,342,741),
                (0,0,0,0,57))
FIXED = dict(A=(0,0,0), B=(1,0,0), C=(0,1,2), D=(0,1,3), E=(0,1,2))
PERMS = tuple(permutations(range(3)))


def require(ok, description):
    if not ok:
        raise ValueError(description)


def test(record, d, t):
    fields = record['columns']
    require(all(type(v) is str for v in fields), 'column encoding')
    width = 2 if t == 0 else 3
    words = [tuple(map(int, v)) for v in fields]
    require(len(words) == 3**width and
            set(words) == set(product(range(3), repeat=width)), 'word universe')
    if t == 0:
        require(words[:3] == [(0,0),(0,1),(0,2)], 'type-zero primaries')
        q = F(record['A_coefficient'])
        theta = (q, ALLOCATION[d]-q)
    else:
        require(words[:3] == [(1,0,0),(0,1,0),(0,0,1)], 'nonzero primaries')
        theta = (F(ALLOCATION[d],3),)*3
    require(min(theta) >= 0 and sum(theta) == ALLOCATION[d], 'witness allocation')
    canonical = words if t != 2 else [tuple((-a)%3 for a in u) for u in words]
    require(all(sum(a[j] for a in canonical[:3])%3 == t
                for j in range(width)), 'wrong witness type')

    orders = []
    for p in PERMS:
        def move(a):
            return (a[0],p[a[1]]) if t == 0 else tuple(a[j] for j in p)
        order = tuple(words.index(move(a)) for a in words)
        require(sorted(order) == list(range(len(words))), 'word permutation')
        orders.append(order)
    require({a[:3] for a in orders} == set(PERMS), 'primary action')

    expanded = []
    masses = Counter()
    joint = Counter()
    for cls, weight, table in record['rows']:
        w = F(weight)
        require(cls in FIXED and w > 0, 'row class or weight')
        require(type(table) is list and len(table) == len(words)
                and all(type(c) is int and 0 <= c < 10 for c in table), 'table')
        require(tuple(table[:3]) == FIXED[cls], 'wrong primary values')
        masses[cls] += w
        for order in orders:
            h = tuple(table[i] for i in order)
            # Z=(3,4,...,k-1) in the first four classes.
            # E replaces its initial 3 with 4. Colors >=10 never occur in h.
            collision = cls == 'E'
            expanded.append((w/6,h,collision))
            joint[h[:3],collision] += w/6
    require(sum(masses.values()) == TOTAL[d], 'total mass')
    require(tuple(masses[c] for c in 'ABCDE') == CLASS_MASSES[d], 'class masses')
    require(masses['E'] == ZZ_CAP[d], 'extra-pair agreement')

    word_slack = []
    for i,j in combinations(range(len(words)),2):
        cut = sum(w for w,h,_ in expanded if h[i] != h[j])
        required = sum(q for q,x,y in zip(theta,canonical[i],canonical[j]) if x != y)
        word_slack.append(cut - required)
    require(min(word_slack) >= 0, 'word-pair violation')

    def multiplicity(c, collision):
        return int(c >= 3) + int(collision)*(int(c == 4)-int(c == 3))

    z_slack = []
    for i in range(len(words)):
        num = sum(w*multiplicity(h[i], collision) for w,h,collision in expanded)
        z_slack.append(WORD_Z_CAP[d]-num)
    require(min(z_slack) >= 0, 'word-extra violation')
    print(f'd={d} t={t} rows={len(expanded)} words={len(words)} '
          f'min_pair_slack={min(word_slack)} min_scaled_Z_slack={min(z_slack)}')
    return joint


def main(path):
    raw = json.loads(path.read_text())
    require(raw['format'] == 'ternary-tail-v1', 'format')
    records = {(r['degree'],r['template']):r for r in raw['records']}
    require(len(records) == len(raw['records']) == 6, 'record count')
    # Verify all polynomial identities used in the test, in ascending degree.
    require(TOTAL == (57*100+741*10-720, 2*57*10+741, 57), 'W')
    require(tuple(x-y for x,y in zip(TOTAL,ALLOCATION)) == (114,0,0), 'W - target')
    require(WORD_Z_CAP == (114*7,114,0), '114 L')
    require(ZZ_CAP == (57*7*6,57*(7+6),57), '114 choose(L,2)')
    for d in range(3):
        laws = [test(records[d,int(t != 0)],d,t) for t in range(3)]
        require(laws[0] == laws[1] == laws[2], 'unequal boundary laws')
    print('RESTRICTED_TERNARY_TAIL_PASS  k>=10  B/D >= 1 - 114/(57*k^2 + 741*k - 720)')


if __name__ == '__main__':
    main(Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).with_name('tail_rows.json'))
