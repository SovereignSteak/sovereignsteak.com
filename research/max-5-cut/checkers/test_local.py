"""Check rejection against a real certificate and overlap accounting on every three-bit column pair."""
import argparse
import copy
from fractions import Fraction
from itertools import product
import json
from pathlib import Path
from check_full import check


def rejection(data, message, target):
    try:check(data,0,target)
    except ValueError as e:
        if message in str(e):return
        raise
    raise ValueError('unexpected acceptance for '+message)


def main():
    p=argparse.ArgumentParser();p.add_argument('certificate',type=Path)
    args=p.parse_args()
    cert=json.loads(args.certificate.read_text())
    original=cert['types'][0]
    target=Fraction(cert['target_units'])
    data=copy.deepcopy(original)
    data['rows'].pop()
    rejection(data,'marginal mismatch',target)
    data=copy.deepcopy(original)
    scope=next(r for _,r,_,_ in data['rows'] if 3 in r)
    data['theta']=[[scope,3,'396']]
    rejection(data,'fixed/fixed inequality',target)
    data=copy.deepcopy(original)
    for _,_,h,_ in data['rows']:
        h[:]=[0]*len(h)
    rejection(data,'column/column inequality',target)
    # Two scopes overlap at witness 1. Compare direct and separated slacks, including equal columns.
    scopes=((0,1),(1,2))
    maps=[([0,1,1,0],3,1),([1,0,1,0],2,0),([0,0,1,1],4,0)]
    groups=(maps[:2],maps[2:])
    theta=((1,2),(2,1));fixed_can=(0,1,0)
    cols=list(product(range(2),repeat=3))
    def idx(R,a):return 2*a[R[0]]+a[R[1]]
    local_cc={}
    local_fc={}
    for k,R in enumerate(scopes):
        for i in range(4):
            bits=divmod(i,2)
            local_fc[k,i]=sum(w for h,w,b in groups[k] if h[i]!=b)-sum(theta[k][j] for j,s in enumerate(R) if bits[j]!=fixed_can[s])
            for n in range(4):
                local_cc[k,i,n]=sum(w for h,w,_ in groups[k] if h[i]!=h[n])-sum(w for w,x,y in zip(theta[k],bits,divmod(n,2)) if x!=y)
    global_theta=(1,4,1)
    for a in cols:
        lhs=sum(w for k,R in enumerate(scopes) for h,w,b in groups[k] if h[idx(R,a)]!=b)
        slack=lhs-sum(w for s,w in enumerate(global_theta) if a[s]!=fixed_can[s])
        assert slack==sum(local_fc[k,idx(R,a)] for k,R in enumerate(scopes))
        assert slack>=sum(min(local_fc[k,i] for i in range(4)) for k in range(2))
        for b in cols:
            diff=sum(w for k,R in enumerate(scopes) for h,w,_ in groups[k] if h[idx(R,a)]!=h[idx(R,b)])
            assert diff-sum(w for s,w in enumerate(global_theta) if a[s]!=b[s])==sum(local_cc[k,idx(R,a),idx(R,b)] for k,R in enumerate(scopes))
    print('REGRESSIONS_PASS corrupted marginal, fixed edge, auxiliary pair; all 64 overlapping-scope toy pairs')

if __name__=='__main__':main()
