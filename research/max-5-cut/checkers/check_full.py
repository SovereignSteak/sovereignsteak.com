"""Check an explicit K5 certificate over all finite graphs via local sufficient conditions.

Standard library only. This checker accepts overlapping scopes. It uses no group action,
optimizer, model-building code, saved potentials, or precomputed minima.
"""
from collections import defaultdict
from fractions import Fraction
from itertools import combinations, product
from math import lcm
from pathlib import Path
import argparse
import json


def require(condition, message):
    if not condition:
        raise ValueError(message)


def rational(x):
    require(type(x) in (int,str),'expected exact rational')
    return Fraction(x)


def scope(raw):
    require(type(raw) is list and 1<=len(raw)<=3 and all(type(j) is int and 0<=j<9 for j in raw)
            and raw==sorted(set(raw)),'invalid scope')
    return tuple(raw)


def seed():
    result={}
    for x in product(range(5),repeat=3):
        n=len(set(x))
        m=28 if n==1 and max(x)<3 else 10 if max(x)<3 else 2 if n==3 and sum(c<3 for c in x)==2 else 0
        if m:result[x+(0,1,2,3,4)]=m
        if n==3 and max(x)<3:
            for c in (3,4):result[x+(0,1,2,c,c)]=1
    return result


def check(data,t,target):
    require(type(data['type']) is int and data['type']==t,'wrong type')
    can=[s+tuple(range(5)) for s in product(range(3),repeat=3) if sum(s)%3==t]
    groups=defaultdict(list)
    masses=defaultdict(Fraction)
    allocations=defaultdict(Fraction)
    total_theta=[Fraction(0)]*9
    for b,R,h,m in data['rows']:
        R=scope(R)
        require(type(b) is list and len(b)==8 and all(type(c) is int and 0<=c<5 for c in b),'invalid boundary')
        require(type(h) is list and len(h)==5**len(R) and all(type(c) is int and 0<=c<5 for c in h),'invalid map')
        m=rational(m)
        require(m>0,'nonpositive map mass')
        masses[tuple(b)]+=m
        groups[R].append((b,h,m))
    require(dict(masses)==seed(),'full boundary marginal mismatch')
    require(sum(masses.values())==408,'normalization')
    for R,s,x in data['theta']:
        R=scope(R)
        require(R in groups and type(s) is int and s in R,'theta scope')
        x=rational(x)
        require(x>=0,'negative theta')
        allocations[R,s]+=x
        total_theta[s]+=x
    require(sum(total_theta)>=target,'theta total below target')
    ff=[]
    for u,v in combinations(range(8),2):
        ff.append(sum(m for b,m in masses.items() if b[u]!=b[v])-
                  sum(w for w,b in zip(total_theta,can) if b[u]!=b[v]))
    require(min(ff)>=0,'fixed/fixed inequality')
    potentials=[Fraction(0)]*8
    min_cc=None
    ncc=nfc=0
    for R,rows in sorted(groups.items()):
        weights=[allocations[R,s] for s in R]
        scale=lcm(*(w.denominator for w in weights),*(w.denominator for _,_,w in rows))
        theta=[int(w*scale) for w in weights]
        items=[(b,h,int(w*scale)) for b,h,w in rows]
        states=list(product(range(5),repeat=len(R)))
        for (i,a),(j,b) in combinations(enumerate(states),2):
            expected=sum(w for k,w in enumerate(theta) if a[k]!=b[k])
            actual=sum(w for _,h,w in items if h[i]!=h[j])
            require(actual>=expected,f'column/column inequality {t}, {R}, {a}, {b}')
            slack=Fraction(actual-expected,scale)
            if min_cc is None or slack<min_cc:min_cc=slack
            ncc+=1
        for u in range(8):
            local=[]
            for i,a in enumerate(states):
                actual=sum(w for b,h,w in items if b[u]!=h[i])
                expected=sum(theta[k] for k,s in enumerate(R) if a[k]!=can[s][u])
                local.append(actual-expected)
            potentials[u]+=Fraction(min(local),scale)
            nfc+=len(local)
    require(min(potentials)>=0,f'fixed/column inequality type {t}')
    return {'type':t,'rows':sum(map(len,groups.values())),'scopes':len(groups),
            'theta_units':str(sum(total_theta)),'witness_theta_units':[str(w) for w in total_theta],'boundary_atoms':len(masses),
            'collision_units':str(sum(m for b,m in masses.items() if b[6]==b[7])),
            'fixed_fixed':len(ff),'local_column_column':ncc,'local_fixed_column':nfc,
            'minimum_fixed_fixed_slack':str(min(ff)), 'minimum_local_column_column_slack':str(min_cc),
            'minimum_fixed_column_sum_of_minima':str(min(potentials))}


def verify(path,target):
    cert=json.loads(Path(path).read_text())
    require(cert['format']=='k5-local-map-certificate-v1' and cert['normalization']==408,'format')
    require(rational(cert['target_units'])==target and 0<target<=408,'target mismatch')
    require(len(cert['types'])==3,'type count')
    return {'status':'K5_FULL_CERTIFICATE_EXACT_PASS','beta':str(target/408),
            'types':[check(row,t,target) for t,row in enumerate(cert['types'])]}

if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('certificate',type=Path)
    p.add_argument('--target-units',type=Fraction,default=Fraction(396))
    args=p.parse_args()
    print(json.dumps(verify(args.certificate,args.target_units),indent=2))
