"""Exact one-sided Kummer sieve; positive cases require numerator factorization."""
from math import isqrt
from collections import Counter
import sys

def primes(a,b):
    return [p for p in range(a,b+1) if p>=2 and all(p%d for d in range(2,isqrt(p)+1))]

def witness(n, ps, cap=100_000_000):
    for p in ps:
        count=0; d=p
        while d<=cap:
            # For odd p the residue of 2**n is nonzero.
            if n%d>pow(2,n,d)-1:
                count+=1
                if count==2: return p
            d*=p
    return None

def squarefree_term_small(n):
    # Exact factor counts of each numerator term and of n!.
    from sympy import factorint
    mult=Counter()
    M=(1<<n)-1
    for i in range(n):
        mult.update(factorint(M-i))
        mult.subtract(factorint(i+1))
    assert all(v>=0 for v in mult.values())
    return all(v<=1 for v in mult.values())

if __name__=='__main__':
    N=int(sys.argv[1]) if len(sys.argv)>1 else 1_000_000
    ps=primes(3,127)+[181]
    kept=[n for n in range(N+1) if witness(n,ps) is None]
    known=[0,1,2,3,4,6,11,12,21,28,29,31,51,54,55,57]
    assert kept==[n for n in known if n<=N], kept
    assert witness(15,[181])==181
    assert all(squarefree_term_small(n) for n in kept)
    print(f"Exactly {len(kept)} squarefree terms for 0<=n<={N}: {kept}")
