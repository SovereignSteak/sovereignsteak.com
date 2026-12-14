"""Independent verification using exact agreement matrices on eight fixed labels and all local states."""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, product
from math import lcm
import argparse
import json
from pathlib import Path


def demand(ok):
    if not ok:
        raise ValueError('certificate failed independent agreement check')


def distances(weighted,scale,n):
    masses=[int(w*scale) for _,w in weighted]
    total=sum(masses)
    matrix=[[total]*n for _ in range(n)]
    for (vector,_),weight in zip(weighted,masses):
        classes=[[] for _ in range(5)]
        for i,label in enumerate(vector):
            col=classes[label]
            row=matrix[i]
            for j in col:row[j]-=weight
            col.append(i)
    return matrix


def audit(file,units):
    cert=json.loads(file.read_text())
    demand(Q(cert['target_units'])==units and cert['normalization']==408)
    common=None
    summaries=[]
    for t,record in enumerate(cert['types']):
        demand(record['type']==t)
        rows=record['rows']
        theta=record['theta']
        mu=Counter()
        for b,r,h,x in rows:
            demand(Q(x)>0 and len(b)==8 and all(type(c) is int and 0<=c<5 for c in b+h))
            mu[tuple(b)]+=Q(x)
        demand(sum(mu.values())==408 and len(mu)==75)
        demand(sum(m for b,m in mu.items() if b[-2]==b[-1])==12)
        if common is None:common=mu
        demand(mu==common and sum(Q(x[-1]) for x in theta)>=units)
        tuples=[a for a in product(range(3),repeat=3) if sum(a)%3==t]
        fixed=Counter()
        fixed_to_aux=[Q(0) for _ in range(8)]
        scopes={tuple(x[1]) for x in rows}
        demand(all(tuple(r) in scopes and j in r and Q(x)>=0 for r,j,x in theta))
        pairs=0
        for R in sorted(scopes):
            demand(R==tuple(sorted(set(R))) and 1<=len(R)<=3 and all(0<=j<9 for j in R))
            local=list(product(range(5),repeat=len(R)))
            assignments=[(b+h,Q(x)) for b,r,h,x in rows if tuple(r)==R]
            n=8+len(local)
            demand(all(len(v)==n for v,w in assignments))
            canonical=[]
            for r,j,x in theta:
                if tuple(r)==R:
                    vector=list(tuples[j])+list(range(5))+[state[R.index(j)] for state in local]
                    canonical.append((vector,Q(x)))
            denominator=lcm(*(w.denominator for _,w in assignments+canonical))
            M=distances(assignments,denominator,n)
            C=distances(canonical,denominator,n)
            for i in range(8):
                for j in range(i):
                    fixed[i,j]+=Q(M[i][j]-C[i][j],denominator)
                fixed_to_aux[i]+=Q(min(M[j][i]-C[j][i] for j in range(8,n)),denominator)
            for i in range(8,n):
                for j in range(8,i):
                    demand(M[i][j]>=C[i][j])
                    pairs+=1
        demand(all(x>=0 for x in fixed.values()) and min(fixed_to_aux)>=0)
        summaries.append({'type':t,'scope_count':len(scopes),'column_pairs_checked_locally':pairs})
    demand(len(summaries)==3)
    print(json.dumps({'status':'INDEPENDENT_AGREEMENT_MATRIX_PASS','theta_target':str(units),'types':summaries}))


if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('certificate',type=Path)
    parser.add_argument('--target-units',type=Q,default=Q(396))
    args=parser.parse_args();audit(args.certificate,args.target_units)
