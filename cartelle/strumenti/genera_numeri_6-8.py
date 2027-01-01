import random,json
random.seed(20270101)
R=[range(1,10)]+[range(i*10,i*10+10) for i in range(1,8)]+[range(80,91)]
def counts():
    # 6x9 count matrix: cards sum 15, col sums, each 1..3
    while 1:
        m=[[1]*9 for _ in range(6)]; ok=True
        rem=[len(r)-6 for r in R]
        for c in random.sample(range(9),9):
            for _ in range(rem[c]):
                o=[k for k in range(6) if sum(m[k])<15 and m[k][c]<3]
                if not o: ok=False;break
                lo=min(sum(m[k]) for k in o); m[random.choice([k for k in o if sum(m[k])<=lo+1])][c]+=1
            if not ok:break
        if ok and all(sum(x)==15 for x in m): return m
def layout(cs):
    t=0
    while 1:
        t+=1;L=4 if t<800 else 5
        g=[[0]*9 for _ in range(3)]
        for c in range(9):
            for r in random.sample(range(3),cs[c]): g[r][c]=1
        if all(sum(r)==5 for r in g) and not any(all(r[i:i+L]) for r in g for i in range(10-L)): return g
import sys
sheets=[]
for s in range(3):
    m=counts(); pools=[random.sample(list(r),len(r)) for r in R]; S=[]
    for k in range(6):
        g=layout(m[k])
        for c in range(9):
            n=sorted(pools[c].pop() for _ in range(m[k][c]))
            for r in range(3): g[r][c]=n.pop(0) if g[r][c] else 0
        S.append(g)
    sheets.append(S)
seen={str(sorted(n for r in g for n in r if n)) for S in json.load(open('numeri_1-5.json')) for g in S}
assert len(seen)==30
for S in sheets:
    assert sorted(n for g in S for r in g for n in r if n)==list(range(1,91))
    for g in S:
        assert all(sum(map(bool,r))==5 for r in g)
        for c in range(9):
            col=[r[c] for r in g if r[c]]; assert col and col==sorted(col) and all(n in R[c] for n in col)
        seen.add(str(sorted(n for r in g for n in r if n)))
assert len(seen)==48
json.dump(sheets,open('numeri_6-8.json','w'))

for S in sheets: print("["+",\n".join("'"+'|'.join(' '.join(str(n) for n in r) for r in g)+"'" for g in S)+"]\n")
