from collections import defaultdict, deque
from heapq import heappush, heappop
from bisect import bisect_left, bisect_right
import sys
import random
import itertools
import math
sys.setrecursionlimit(10**5)
input = sys.stdin.readline
sqrt = math.sqrt


return list(map(int, input().split()))


return list(map(float, input().split()))


return list(map(lambda x: int(x)-1, input().split()))


return int(input())


return float(input())


return list(map(list, input().split()))


return list(input().rstrip())


return [II() for _ in range(n)]


return [LI() for _ in range(n)]


return [IF() for _ in range(n)]


return [LI() for _ in range(n)]


return [LI_() for _ in range(n)]


return [S() for _ in range(n)]


return [LS() for _ in range(n)]


        return x
    return gcd(y, x % y)


    return [i for i, _x in enumerate(l) if _x == x]


    for i in range(2, int(sqrt(x)+1)):
            return False
    return True


mod = 1000000007
inf = float('INF')


    K, X= LI()

        print('Yes')
        print('No')


    return



    N=II()
    S=input().rstrip()
    ans=0
    [MASK]
    print(ans)



    return



    S = input()
    S = S[:-1]

    tmp = 0
    for x in range(1 << (len(S)-1)):
        func = S[-1]
        for i in range(len(S)-1):
                tmp += int(func)
                func = S[-2-i]
                func = S[-2-i]+func
        tmp += int(func)
    print(tmp)

    return


        return 0
    return flagcounter(x >> 1)+(x & 1)


    X = II()
        print(2)
        return
    while(1):
            print(X)
            return
        X += 1

    return


    N, K = LI()
    R, S, P = LI()
    T=list(input().rstrip())
    ans = 0
    for j in range(K):
            ans += P
            ans += S
            ans += R
    j = 0
    rps=['r','p','s']

    for i in range(K, N):
                j += 1
                continue
            T[i]=rps[rps.index(T[i+K])-1]
            j += 1
            continue
            ans += P
            ans += S
            ans += R
        j += 1
    print(ans)
    return



    N, K = LI()
    A = LI()
    MAX = sum(A)
        print(0)
        return
    Temp = MAX
    ans = 1
    for i in range(N):
        Temp = Temp-A[i]
            ans += 1
            T = Temp+A[i]
            break
    Temp = T
    ckeep = N
    for k in range(N):
        c = N-1
        i -= 1
        Temp = T

        for j in range(N):
            Temp = Temp-A[c]
                ans += 1

                ans += i
                ckeep = c
                break
                ckeep = c
                break
            c -= 1
            break
        T = T+A[i]
    print(ans)

    return



    N, M= LI()
    A = LI()
    A.sort(reverse=True)
    B=[0]*(N+1)
    for i in range(1,N+1):
        B[i]=B[i-1]+A[i-1]
    D=[0]*(2*10**5+1)
    for i in range(N):
        D[A[i]]+=1
    for i in range(len(D)-1,0,-1):
        D[i-1]+=D[i]
    l=-1
    r=2*10**5+1
    while r-l>1:
        m=(l+r)//2
        s=0
        for i in range(N):
            s+=D[max(1,m-A[i])]
            l=m
            r=m
    ans=0
    s=0
    for i in range(N):
        v=max(0,r-A[i])
        t=max(0,min(D[v],M-s))
        ans+=B[t]+t*A[i]
        s+=t
    ans+=l*(M-s)
    print(ans)

    
    return



    N, M = LI()

    value = [0] * M
    power = [0] * M
    for i in range(M):
        a, b = LI()
        value[i] = a
        c = LI()
        L = ['0'] * N
        for k in c:
            L[k - 1] = '1'
        bint = ''.join(L)
        power[i] = int(bint, 2)
    bint = ''.join(list(['1'] * N))
    dp = [inf] * (int(bint, 2)+1)
    t = 0
    cost = 0

    dp[0] = 0
    for s in range(int(bint, 2) + 1):
        for i in range(M):
            t = s | power[i]
            cost = dp[s] + value[i]
            dp[t] = min(dp[t], cost)
    print(-1) if(dp[-1] == inf) else print(dp[-1])

    return



    N = len(S)

    pass



    B()