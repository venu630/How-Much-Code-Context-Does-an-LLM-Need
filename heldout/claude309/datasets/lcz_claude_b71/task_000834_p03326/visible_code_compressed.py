# ... 





def examD():
    N, K = LI()
    X = LI()
    L = []; R = [0]
    for x in X:
        if x<0:
            L.append(-x)
        else:
            R.append(x)
    L.append(0)
    L = L[::-1]
    ans = inf
    for i in range(len(L)):
        if len(R)<=K-i:
            continue
        cur = min(L[i] * 2 + R[K - i], L[i] + R[K - i] * 2)
        # print(cur)
        if ans > cur:
            ans = cur
    print(ans)
    return



def examE():
    N, M = LI()
    X = [LI()for _ in range(N)]
    ans = 0
    [MASK]
    print(ans)
    return

# ... 






def SI(): return sys.stdin.readline().strip()
global mod,mod2,inf,alphabet,_ep

# ... 

"""