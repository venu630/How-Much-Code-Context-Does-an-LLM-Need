# ... 


def scc(Edge):

    # ... 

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
 

    # ... 

R, Com, _ = scc(Edge)
 

    # ... 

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