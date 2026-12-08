"""Exact coefficient proof for every two-terminal-pair theta-block placement."""
from itertools import combinations, combinations_with_replacement
from collections import Counter

def theta(lens):
    k=2; edges=[]
    for L in lens:
        path=[0,*range(k,k+L-1),1]
        k+=L-1
        edges.extend(zip(path,path[1:]))
    return k,edges

def components(n,edges,s):
    p=list(range(n))
    def find(a):
        while p[a]!=a:a=p[a]
        return a
    es=0
    for k,(a,b) in enumerate(edges):
        if s>>k&1:
            es+=1;p[find(a)]=find(b)
    comp=tuple(find(a) for a in range(n))
    return es-n+len(set(comp)),comp

lens_count=0; placements=0; touched=0; nonzero=0; checked=0
for lens in combinations_with_replacement(range(1,6),3):
    if sum(lens)>7: continue
    lens_count+=1
    n,edges=theta(lens); m=len(edges)
    components_all=[components(n,edges,s) for s in range(1<<m)]
    for e,f in combinations(combinations(range(n),2),2):
        if not set(range(2,n)) <= set(e+f): continue
        placements+=1
        cells=[[] for _ in range(4)]
        for s,(rank,cs) in enumerate(components_all):
            cells[2*(cs[e[0]]==cs[e[1]])+(cs[f[0]]==cs[f[1]])].append((s,rank))
        # For arc odds x_i, exponents are 1 on OR-minus-AND, 2 on AND.
        poly=Counter()
        for weight,c0,c1 in [(1,3,0),(-1,2,1)]:
            for s,a in cells[c0]:
                for t,b in cells[c1]:
                    poly[s|t,s&t,a+b]+=weight
        if min(poly.values(),default=0)<0:
            raise AssertionError((lens,e,f,min(poly.values())))
        touched+=len({(a,b) for a,b,_ in poly});nonzero+=len({(a,b) for (a,b,_),v in poly.items() if v});checked+=sum(poly.values())
assert (lens_count,placements,touched,nonzero)==(11,60,14088,10200),(lens_count,placements,touched,nonzero)
print(f'{lens_count} theta branch length triples; {placements} terminal placements; {touched} coefficient buckets ({nonzero} nonzero), every coefficient nonnegative.')

# Negative control: on a triangle under q^(cycle rank) at unit base odds,
# distinct EDGE indicators have determinant -2+2q, not all nonnegative.
edge_test=[(0,1),(1,2),(0,2)]
ce=[[] for _ in range(4)]
for s in range(8):
    rank,_=components(3,edge_test,s)
    ce[2*bool(s&1)+bool(s&2)].append(rank)
d=Counter(a+b for a in ce[3] for b in ce[0])
d.subtract(a+b for a in ce[2] for b in ce[1])
assert dict(d)=={0:-2,1:2},d
print("Triangle edge-indicator negative control: -2+2q.")
