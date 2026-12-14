"""Rebuild the paper's baseline, independently enumerate it, and verify attainment and symmetry."""
import argparse
from fractions import Fraction as F
from itertools import permutations, product
import json
from pathlib import Path
import verify_ni_family as ni


def pattern(b):
    names={}
    return tuple(names.setdefault(c,len(names)) for c in b)


def main():
    p=argparse.ArgumentParser();p.add_argument('e_graph',type=Path);p.add_argument('raw',type=Path)
    a=p.parse_args()
    rebuilt=ni.verify_k(5,ni.read_E(a.e_graph),False)
    provided=next(g for g in json.loads(a.raw.read_text())['results'] if g['k']==5)
    assert provided['graphs']==json.loads(json.dumps(rebuilt['graphs']))
    pay={tuple(row['boundary']):tuple(row['values'][f'I{t}'] for t in range(3)) for row in rebuilt['boundary_rows']}
    assert len(pay)==52
    for b,v in pay.items():
        for perm in permutations(b[:3]):
            assert pay[pattern(perm+b[3:])]==v
    # Canonical-only global rows give unavoidable slack on the weight-six edge.
    I0=rebuilt['graphs']['I0']
    assert sum(w for u,v,w in I0['edges'] if {u,v}=={6,7})==6
    assert F(132-6,136-6)==F(63,65)<F(33,34)
    canonical={x:pay[pattern(x+(3,4))] for x in product(range(5),repeat=3)}
    assert max(map(sum,canonical.values()))==132
    for t in range(3):
        assert {v[t] for x,v in canonical.items() if max(x)<3 and sum(x)%3==t}=={rebuilt['C'][t]}
    # Deleting the extra-global edge subtracts six from every canonical evaluation.
    old_weights=(13,33,10,12)
    reps=((0,0,0),(0,0,1),(0,1,2),(0,1,3))
    expectation=sum(F(m,68)*(canonical[x][0]-6) for m,x in zip(old_weights,reps))
    assert F(expectation,60)==F(329,340)
    assert max(sum(v)-6 for v in canonical.values())==126
    print(json.dumps({'status':'BASELINE_REBUILT_AND_SYMMETRY_PASS',
                      'canonical_primary_tuples':len(canonical),'old_fixed_seed_ceiling':'329/340',
                      'C':rebuilt['C'],'D':rebuilt['D'],'B':rebuilt['B'],'W':rebuilt['W'],
                      'ratio':rebuilt['ratio'],'boundary_patterns':len(pay),'canonical_only_ceiling':'63/65'}))

if __name__=='__main__':main()
