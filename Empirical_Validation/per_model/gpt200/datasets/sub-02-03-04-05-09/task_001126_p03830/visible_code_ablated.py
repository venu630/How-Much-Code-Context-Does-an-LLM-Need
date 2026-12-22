from collections import defaultdict,deque
from heapq import heappush, heappop
import sys
import math
import bisect
import random
return [int(x) for x in sys.stdin.readline().split()]
return int(sys.stdin.readline())
return [list(x) for x in sys.stdin.readline().split()]
return list(sys.stdin.readline())[:-1]
    return [I() for i in range(n)]
    return [LI() for i in range(n)]
    return [S() for i in range(n)]
    return [LS() for i in range(n)]

sys.setrecursionlimit(1000000)

    n = I()
    return

    n = I()

    return

        [MASK]
    n = I()
        print(1)
        quit()
    f = defaultdict(lambda : 0)
        fact = factor(i)
                f[j] += k
                f[j] %= mod
    ans = 1
        ans *= (i+1)
        ans %= mod
    print(ans)
    return

            return x
        par[x] = root(par[x])
        return par[x]

        x = root(x)
        y = root(y)
            par[x] = y
            par[y] = x
                rank[x] += 1

    n,a,b = LI()
    par = [i for i in range(n)]
    rank = [0]*n
    x = LI()
            unite(i,i+1)
    ans = 0
    f = [1]*n
    f[0] = 0
            ans += b
            f[root(i)] = 0
            ans += a*(x[i]-x[i-1])
    print(ans)
    return

    n = I()

    return

    n = I()

    return

    C()