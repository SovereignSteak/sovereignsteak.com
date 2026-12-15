"""Second exact check using evaluations at k = 10,11,12,13.
Checks every pair of word labels. All expressions after scaling are quadratic.
Independent of the discovery LP and check_tail.py.
"""
import itertools as it
from fractions import Fraction as Q
from collections import Counter
import json
from pathlib import Path

def demand(ok):
    if not ok:raise ValueError('identity or inequality failed')

def test(k,t,data):
    s=k-10
    L=k-3
    W=57*k*k+741*k-720
    T=W-114
    m=2 if t==0 else 3
    words=list(it.product(range(3),repeat=m))
    prim=[(0,i) for i in range(3)]
    if t:prim=[(1,0,0),(0,1,0),(0,0,1)]
    rows=[];first=0
    law=Counter()
    for d in data:
        if d['template']!=int(t>0):continue
        scale=s**d['degree']
        if t==0:first+=Q(d['A_coefficient'])*scale
        for tag,w,h in d['rows']:
            wt=scale*Q(w)/6
            demand(wt>=0 and set(h)<=set(range(10)))
            table={tuple(map(int,v)):z for v,z in zip(d['columns'],h)}
            z=list(range(3,k))
            if tag=='E':z[0]=4
            for p in it.permutations(range(3)):
                def read(x):
                    y=(x[0],p.index(x[1])) if t==0 else tuple(x[p.index(i)] for i in range(3))
                    return table[y]
                vec=list(map(read,words))
                rows.append((wt,vec,z))
                law[tuple(map(read,prim))+tuple(z)]+=wt
    demand(sum(law.values())==W)
    q=(first,T-first) if not t else (Q(T,3),)*3
    demand(min(q)>=0 and sum(q)==T)
    out=list(q)
    for i,j in it.combinations(range(len(words)),2):
        cut=sum(w for w,h,z in rows if h[i]!=h[j])
        out.append(cut-sum(a for a,x,y in zip(q,words[i],words[j]) if x!=y))
    for i in range(len(words)):
        out.append(114*L-sum(w*z.count(h[i]) for w,h,z in rows))
    out.append(114*L*(L-1)//2-sum(w*sum(x==y for x,y in it.combinations(z,2)) for w,h,z in rows))
    return law,out

def main():
    data=json.loads(Path(__file__).with_name('tail_rows.json').read_text())['records']
    vals=[[],[],[]]
    for k in range(10,14):
        laws=[]
        for t in range(3):
            law,tests=test(k,t,data)
            vals[t].append(tests)
            laws.append(law)
        demand(laws[0]==laws[1]==laws[2])
    for t,arr in enumerate(vals):
        for a,b,c,d in zip(*arr):
            quad=Q(c-2*b+a,2)
            linear=b-a-quad
            demand(a+3*linear+9*quad==d and min(a,linear,quad)>=0)
        print('type',t,'nonnegative polynomials',len(arr[0]))
    print('PASS exact quadratic interpolation and independent literal boundary comparison')
if __name__=='__main__':main()
