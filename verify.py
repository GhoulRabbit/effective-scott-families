"""Finite checks for Effective Scott sentences at level three.
Standard library only, Python 3.10+. See the paper for the infinite arguments.
"""
from itertools import product
from collections import deque

if not __debug__:
    raise SystemExit("Please run with assertions enabled.")

def graph(profiles, copies=1):
    # Vertex 0 is the hub. Each profile is a bit mask, bit i gives a wheel
    # with a rim of length i+4. We use a finite sample of copies.
    n = len(profiles)
    G = {i:set() for i in range(n+1)}
    def join(x,y):
        assert x != y
        G[x].add(y)
        G[y].add(x)
    for i,p in enumerate(profiles,1):
        join(i,0)
        for b in range(p.bit_length()):
            if (p>>b)&1:
                for _ in range(copies):
                    a = len(G)
                    rim = list(range(a,a+b+4))
                    for x in rim:
                        G[x] = set()
                        join(i,x)
                    for x,y in zip(rim,rim[1:]+rim[:1]):
                        join(x,y)
    return G

def read_graph(G):
    # Use just adjacency, not the construction names.
    big = {v for v in G if len(G[v])>=4}
    h, = [v for v in G if len(G[v]&big)>=2]
    centers = big & G[h]
    assert len(centers)>=2 and centers==G[h]
    ans = {}
    vertices = set()
    for c in centers:
        S = G[c]-{h}
        assert not (vertices & S)
        vertices |= S
        ans[c] = 0
        while S:
            a = S.pop()
            todo = [a]
            n = 0
            while todo:
                v = todo.pop()
                assert len(G[v])==3 and G[v]&big=={c}
                n += 1
                for x in list(S&G[v]):
                    S.remove(x)
                    todo.append(x)
            assert n>=4
            ans[c] |= 1<<(n-4)
    assert set(G)=={h}|vertices|centers
    # Diameter upper bound via hub distances, attained by a pair of rims.
    def distances(v):
        d = {v:0}
        q = deque([v])
        while q:
            v = q.popleft()
            for w in G[v]:
                if w not in d:
                    q.append(w)
                    d[w] = d[v]+1
        assert len(d)==len(G)
        return d
    assert max(distances(h).values())==2
    assert max(distances(next(iter(vertices))).values())==4
    return [ans[x] for x in sorted(centers)]

def check_graphs():
    count = 0
    for p in product(range(1,8),repeat=3):
        for k in (1,2):
            assert read_graph(graph(p,k))==list(p)
            count+=1
    print("finite hub graphs, labels recovered and diameter checked:",count)

def check_trials():
    # Enumerate histories of length <=4. At each step split any idle
    # occurrence (arity 0,1,2) or cancel a running trial, even an ancestor
    # of other trials. A surviving split is interpreted as permanent, and
    # an idle pool as a terminal common stem.
    histories = tests = canceled = 0
    def visit(names, classes, fresh, depth):
        nonlocal histories,tests,canceled
        # names[d] = (stem, terminal or 0, child labels); entrances are bits.
        histories += 1
        for d,(stem,term,children) in names.items():
            pool = [x for x in classes if d&x]
            assert pool and all(x&stem==stem for x in pool)
            if term:
                pieces = (term,)+children
                assert all(any(x&b for x in pool) for b in pieces)
                assert all(any(x&b for b in pieces) <= bool(x&d) for x in classes)
                assert all(sum(bool(b&x) for b in pieces)==1 for x in pool)
            else:
                assert set(pool)=={stem}
        # Test every profile, including an extra foreign label. This is
        # evaluated from the local rules, without following the route.
        def legal(x):
            if not x&1:
                return False
            for d,(stem,term,children) in names.items():
                if not term:
                    if x&d and x!=stem:
                        return False
                    continue
                n = sum(bool(x&b) for b in (term,)+children)
                if n!=int(bool(x&d)):
                    return False
                if x&d and x&stem!=stem:
                    return False
                if x&term and x!=stem|term:
                    return False
            return True
        assert {x for x in range(1,2*fresh,2) if legal(x)}==set(classes)
        tests+=fresh
        for p in set(classes):
            assert any({q for q in classes if q&(1<<i)}=={p}
                       for i in range(fresh.bit_length()) if (p>>i)&1)
        if not depth:
            return
        for d,(stem,term,children) in names.items():
            if not term:
                for a in range(3):
                    child = tuple(fresh<<(1+i) for i in range(a))
                    nxt = dict(names)
                    nxt[d] = (stem,fresh,child)
                    nxt.update({x:(stem|x,0,()) for x in child})
                    C = [p|fresh if p&d else p for p in classes]+[stem|x for x in child]
                    visit(nxt,C,fresh<<(a+1),depth-1)
            else:
                canceled+=1
                U = 0
                for p in classes:
                    if d&p:
                        U |= p
                C = [U if p&d else p for p in classes]
                # Every old induced pattern and the maximal probe embed
                # after the merge (one more unused center copy for the probe).
                assert all(p&q==p for p,q in zip(classes+[U],C+[U]))
                nxt = {k:v for k,v in names.items() if not (v[0]&d)}
                nxt[d] = (U,0,())
                visit(nxt,C,fresh,depth-1)
    visit({1:(1,0,())},[1],2,4)
    print("trial histories:",histories,"cancellations:",canceled,
          "candidate center profiles:",tests)

def check_test_graphs():
    # A universal witness can be refuted by a finite positive diagram.
    # In this toy language a bad pattern specifies one required set of
    # labels on c. The universal matrix forbids all listed bad patterns.
    # Exhaust patterns for every pair of potential continuations.
    n = 0
    for X,Y in product(range(8),repeat=2):
        U = X|Y
        for bad in range(256):
            def holds(mask):
                return not any(((bad>>p)&1) and p&mask==p for p in range(8))
            if holds(U):
                assert holds(X) and holds(Y)
            else:
                assert any((bad>>p)&1 and p&U==p for p in range(8))
            n+=1
    print("universal toy tests on the union of two continuations:",n)

def check_rows():
    r = 0
    for bits in product(range(2), repeat=12):
        rows = [bits[4*j:4*j+4] for j in range(3)]
        # Recoding by running disjunctions and adding the finite-switch stock.
        stock = {(0,)*j+(1,)*(4-j) for j in range(4)}
        encoded = stock|{tuple(int(any(row[:i+1])) for i in range(4)) for row in rows}
        holds = any(not any(row) for row in rows)
        assert ((0,)*4 in encoded)==holds
        assert len(encoded)==len(stock)+int(holds)
        r+=1
    print("finite arrays checked against the all-zero-row condition:",r)

def check_pairs():
    # The unordered pair must be determined by the local rules.
    # Enumerate every membership table for two points and four coordinates.
    r = valid = 0
    signatures = {}
    for table in product(range(4),repeat=8):
        r+=1
        a,b = table[:4],table[4:]
        if not all(pair in {(1,2),(2,1),(3,3)} for pair in zip(a,b)):
            continue
        if len(set(a)-{3})>1 or len(set(b)-{3})>1:
            continue
        valid+=1
        values = tuple(x==3 for x in a)
        assert (a==b)==all(values)
        signatures.setdefault(values,set()).add(tuple(sorted([a,b])))
    assert len(signatures)==16 and all(len(D)==1 for D in signatures.values())
    assert valid==31
    print("two-point tables:",r,"valid:",valid,"unordered types:",len(signatures))

if __name__ == "__main__":
    check_graphs()
    check_trials()
    check_test_graphs()
    check_rows()
    check_pairs()
    print("Passed finite checks. No machine verification of the infinitary arguments.")
