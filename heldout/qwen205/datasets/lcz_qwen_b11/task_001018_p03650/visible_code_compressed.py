# ... 


def scc(Edge):

    N = len(Edge)
    Edgeinv = [[] for _ in range(N)]
    for vn in range(N):
        for vf in Edge[vn]:
            Edgeinv[vf].append(vn)
    

    used = [False]*N
    dim = [len(Edge[i]) for i in range(N)]
    order = []
    for st in range(N):
        if not used[st]:
            stack = [st, 0]
            [MASK]

    res = [None]*N
    used = [False]*N
    cnt = -1
    for st in order[::-1]:
        if not used[st]:
            cnt += 1
            stack = [st]
            res[st] = cnt
            used[st] = True
            while stack:
                vn = stack.pop()
                for vf in Edgeinv[vn]:
                    if not used[vf]:
                        used[vf] = True
                        res[vf] = cnt
                        stack.append(vf)
    M = cnt+1
    components = [[] for _ in range(M)]
    for i in range(N):
        components[res[i]].append(i)
    tEdge = [[] for _ in range(M)]
    teset = set()

    # ... 

N = int(readline())
P = list(map(lambda x: int(x)-1, readline().split()))
 

Edge = [[] for _ in range(N)]
for i in range(N):
    Edge[P[i]].append(i)
 

R, Com, _ = scc(Edge)
 

assert len(Com[0]) > 1 ,''
Lord = list(chain(*Com[::-1]))
val = [None]*N
for vn in Lord:
    if not R[vn]:
        break
    lvn = len(Edge[vn]) + 1
    res = [0]*lvn
    for vf in Edge[vn]:
        if val[vf] < lvn:
            res[val[vf]] += 1
    

    for k in range(lvn):
        if not res[k]:
            val[vn] = k
            break
 

    # ... 

for k in range(lst):
    if not res[k]:
        mc.append(k)
 

    # ... 

ans = False
for idx in range(2):
    vc = val[:]
    vc[st] = mc[idx]
    for vn in Ls:
        lvn = len(Edge[vn])+1
        res = [0]*lvn
        for vf in Edge[vn]:
            if vc[vf] < lvn:
                res[vc[vf]] += 1
        

        for k in range(lvn):
            if not res[k]:
                vc[vn] = k
                break
    

    for vn in range(N):
        for vf in Edge[vn]:
            if vc[vn] == vc[vf]:
                break
        else:
            continue
        break
    else:
        ans = True
        break
print('POSSIBLE' if ans else 'IMPOSSIBLE')