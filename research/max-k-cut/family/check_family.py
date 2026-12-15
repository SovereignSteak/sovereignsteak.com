#!/usr/bin/env python3
"""Check the two finite cores and symbolic weight identities. Standard library only.

The proof in THEOREM.md explains why the relaxed four-state calculation lower
bounds uncut weight for every number of actual colors and every assignment.
All graph data are below. No solver or search result is needed.
"""
from fractions import Fraction
from itertools import permutations, product
from math import comb
import json


# The complete orbit of each edge or value is taken without multiplicity.
# Triples such as 001 label vertices, not actual colors of the gadget.
PRIMARY = ('001', '010', '100')
T_CORE = (
    ('001','110',36), ('001','112',3), ('001','120',27),
    ('001','122',3), ('001','220',24), ('001','222',4),
    ('011','102',15), ('011','122',6), ('011','202',12),
    ('011','222',12), ('012','120',9), ('012','121',3),
    ('012','220',12), ('012','221',9), ('022','211',3),
)
T_EXTRA = (
    ('222',16), ('011',36), ('022',24),
    ('112',3), ('122',9), ('012',27),
)
# The core E in Ni, Sections 3 and 5. Primaries are 0,1,2.
E_CORE = (
    (0,3),(0,4),(0,5),(0,6),(1,5),(1,6),(1,7),(1,8),
    (2,3),(2,4),(2,7),(2,8),(3,8),(3,6),(4,5),(4,7),(5,8),(6,7)
)
PERMS = tuple(permutations(range(3)))


def require(condition, message):
    if not condition:
        raise ValueError(message)


def permute(v, order):
    return ''.join(v[i] for i in order)


def build_T():
    edges, extra = {}, {}
    for u,v,w in T_CORE:
        orbit = {tuple(sorted((permute(u,p),permute(v,p)))) for p in PERMS}
        for a,b in orbit:
            require(a != b and (a,b) not in edges and w > 0, 'core orbit overlap or bad edge')
            require(all(i != j for i,j in zip(a,b)), 'a coordinate fails completeness')
            edges[a,b] = w
    for u,w in T_EXTRA:
        for a in {permute(u,p) for p in PERMS}:
            require(a not in extra and a not in PRIMARY and w > 0, 'extra orbit overlap or bad edge')
            extra[a] = w
    require({x for pair in edges for x in pair} == set(extra) | set(PRIMARY), 'vertex sets')
    require((len(extra),len(edges),sum(edges.values()),sum(extra.values())) == (19,69,804,394),
            'T counts or weights')
    require({tuple(u[j] for u in PRIMARY) for j in range(3)} == set(permutations('001')), 'primaries')
    require({tuple(permute(u,p) for u in PRIMARY) for p in PERMS} == set(permutations(PRIMARY)),
            'primary symmetry')
    return edges,extra


def check_E_symmetry():
    core = {tuple(sorted(pair)) for pair in E_CORE}
    for p in PERMS:
        for s in permutations(range(3,9)):
            order = p+s
            if {tuple(sorted((order[u],order[v]))) for u,v in core} == core:
                break
        else:
            raise ValueError('E primary permutation has no automorphism')


def relaxed_min(edges, extra, primary, colors, q=4):
    """Exact min-sum elimination. 0,1,2 are ordinary. 3 is a private escape.

    The escape state pays the incident cost to one extra vertex and incurs
    no core conflicts. In q=3 mode no escape state is allowed.
    A factor is (ordered scope, flat base-q table); empty factors are constants.
    """
    pin = dict(zip(primary,colors))
    free = sorted(extra)
    require(set(free).isdisjoint(primary), 'disjoint vertex classes')
    factors = []
    for (u,v),w in edges.items():
        scope = tuple(x for x in (u,v) if x not in pin)
        table = []
        for a in product(range(q),repeat=len(scope)):
            b = {**pin,**dict(zip(scope,a))}
            table.append(w if b[u] == b[v] and b[u] != 3 else 0)
        factors.append((scope,table))
    for u,w in extra.items():
        factors.append(((u,),[w if c==3 else 0 for c in range(q)]))
    width = 0
    while free:
        # Greedy minimum fill. The choice of order affects speed only.
        adjacency = {v:set() for v in free}
        for scope,_ in factors:
            for v in scope:
                adjacency[v].update(set(scope)-{v})
        def score(v):
            nb = adjacency[v]
            return (sum(len(nb-adjacency[u]-{u}) for u in nb),len(nb),v)
        v = min(free,key=score)
        free.remove(v)
        nb = sorted(adjacency[v])
        width = max(width,len(nb))
        active = [(s,t) for s,t in factors if v in s]
        factors = [(s,t) for s,t in factors if v not in s]
        # Project local digit strings onto each active table, keeping the
        # eliminated digit as the fast scan in the inner minimization.
        lookup = []
        for scope,table in active:
            strides = [q**(len(scope)-1-j) for j in range(len(scope))]
            terms = [(nb.index(u),stride) for u,stride in zip(scope,strides) if u!=v]
            lookup.append((table,strides[scope.index(v)],terms))
        out = []
        for a in product(range(q),repeat=len(nb)):
            cost = [0]*q
            for table,stride,terms in lookup:
                pos = sum(a[j]*w for j,w in terms)
                for c in range(q):
                    cost[c] += table[pos]
                    pos += stride
            out.append(min(cost))
        factors.append((tuple(nb),out))
    require(all(len(scope)==0 and len(t)==1 for scope,t in factors), 'elimination incomplete')
    return sum(t[0] for _,t in factors),width


def verify():
    T,extra = build_T()
    check_E_symmetry()
    E = {edge:1 for edge in E_CORE}
    e_extra = {u:1 for u in range(3,9)}
    results = {}
    for label,x,goal in [('A',(0,0,0),(0,114)),('B',(0,0,1),(2,0)),('C',(0,1,2),(0,52))]:
        e4,_ = relaxed_min(E,e_extra,(0,1,2),x)
        t4,width = relaxed_min(T,extra,PRIMARY,x)
        e3,_ = relaxed_min(E,e_extra,(0,1,2),x,3)
        t3,_ = relaxed_min(T,extra,PRIMARY,x,3)
        require((e4,t4)==(e3,t3)==goal, 'unverified loss on '+label)
        results[label] = {'E':e4,'T':t4,'width_T':width}
    # A degree-at-most-two identity follows by agreement at three distinct k.
    for k in (3,4,5,10,11):
        L = k-3
        W = 57*(18+6*L) + 804+394*L + 62*k +114*(3*L+comb(L,2))
        G = 29+18*L+3*comb(L,2)
        require(W == 57*k*k+741*k-720, 'total weight')
        require(2*(57*G-W) == 57*(k-10)**2 + 513*(k-10) + 72, 'improvement identity')
    k = 10
    W = 57*k*k+741*k-720
    ratio = Fraction(W-114,W)
    require(ratio==Fraction(2046,2065) < Fraction(108,109), 'k=10 comparison')
    print(json.dumps({'status':'TERNARY_CORE_FAMILY_PASS','losses':results,
                      'k10_weight':W,'k10_ratio':str(ratio),
                      'k10_improvement':str(Fraction(108,109)-ratio)},indent=2))


if __name__=='__main__':
    verify()
