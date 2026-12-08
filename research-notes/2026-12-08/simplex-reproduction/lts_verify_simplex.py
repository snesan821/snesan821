"""Independent exact checker: Python standard library only."""
from fractions import Fraction as F
from functools import cache
from pathlib import Path
import argparse, json

def canon(cs):
    return tuple(sorted(cs))

@cache
def extend(t):
    out={canon(t+((),))}
    for j,c in enumerate(t):
        for ct in extend(c):
            out.add(canon(t[:j]+(ct,)+t[j+1:]))
    return out

def all_shapes(n):
    s={()}
    for _ in range(n-1):
        s={u for t in s for u in extend(t)}
    return s

def read_tree(word):
    if not isinstance(word,str): raise ValueError("not a string")
    stk=[]; p=[]; result=None
    for c in word:
        if c=="(":
            if result is not None: raise ValueError("more than one root")
            p.append(stk[-1][0] if stk else -1)
            stk.append((len(p)-1,[]))
        elif c==")":
            if not stk: raise ValueError("premature close")
            _,children=stk.pop()
            node=canon(children)
            if stk: stk[-1][1].append(node)
            else: result=node
        else: raise ValueError("bad character")
    if stk or result is None: raise ValueError("malformed tree")
    return result,p

def verify_dual(p,w):
    d=len(p)-1
    if not isinstance(w,list) or len(w)!=d or not all(type(x) is int and x>=0 for x in w):
        return False
    # Remove the ROOT coordinate, rather than the last vertex.
    rows=[[-1]*d]+[[int(i==j) for j in range(d)] for i in range(d)]
    b=[[F(0) for _ in range(d)] for _ in range(d)]
    for i,j in enumerate(p[1:],1):
        for a in range(d):
            for c in range(d):
                b[a][c]+=w[i-1]*(2*rows[i][a]*rows[i][c]-rows[i][a]*rows[j][c]-rows[j][a]*rows[i][c])
    for k in range(d):
        pivot=b[k][k]
        if pivot<=0: return False
        for i in range(k+1,d):
            for j in range(k+1,d):
                b[i][j]-=b[i][k]*b[k][j]/pivot
    return True

def verify(d,fn):
    data=json.loads(Path(fn).read_text())
    expected=all_shapes(d+1)
    seen=set(); certified=0; unresolved=[]
    for entry in data:
        t,p=read_tree(entry['tree'])
        if len(p)!=d+1 or t in seen: raise ValueError(f"wrong dimension or duplicate {entry}")
        seen.add(t)
        if entry['certificate'] is not None:
            if not verify_dual(p,entry['certificate']): raise ValueError(f"invalid certificate {entry}")
            certified+=1
        else: unresolved.append(entry['tree'])
    if seen!=expected: raise ValueError(f"missing trees: {len(expected-seen)}; extra: {len(seen-expected)}")
    print(f"d={d}; independently enumerated {len(seen)}; exact positive definite certificates {certified}; unresolved {len(unresolved)}",flush=True)
    return unresolved

if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('dimension',type=int)
    p.add_argument('file')
    p.add_argument('--allow-unresolved',action='store_true')
    a=p.parse_args()
    u=verify(a.dimension,a.file)
    if u and not a.allow_unresolved: raise SystemExit(1)
