from collections import defaultdict,deque
from heapq import heappush, heappop
from bisect import bisect_left, bisect_right
import sys, random, itertools, math
sys.setrecursionlimit(10**5)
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

    [MASK]

    return

    return

    return

    return

    R, C, K = LI()
    n = II()
    rc = LIR_(n)
    fldr = [0 for _ in range(R)]
    fldc = [0 for _ in range(C)]
        fldr[r] += 1
        fldc[c] += 1
    fldcs = fldc[::1]
    fldcs.sort()
    fldrs = fldr[::1]
    fldrs.sort()
    ans = 0
    dr = defaultdict(int)
    dc = defaultdict(int)
        dr[fldr[k]] += 1
        dc[fldc[k]] += 1
        ans += dr[K - k] * dc[k]
        a = fldr[r] + fldc[c]
            ans -= 1
            ans += 1
    print(ans)
    return

    n, m = LI()
    uvl = LIR_(m)
    dist = [[inf] * n for _ in range(n)]
    dist0 = defaultdict(int)
    full = []
    d = 0
            dist0[v] = l + 1
            full.append(v)
            d += 1
            dist0[u] = l + 1
            d += 1
            full.append(u)
            l += 1
            dist[u][v] = l
            dist[v][u] = l
        dist[i][i] = 0
                dist[i][j] = min(dist[i][j], dist[i][k] + dist[k][j])
    
    fulls = itertools.combinations(range(d), 2)
    ans = inf
        a, b = full[a], full[b]
        tmp = dist0[a] + dist0[b] + dist[a][b]
        ans = min(ans, tmp)
    print(-1 if ans == inf else ans)
    return

    s = S()
    s = s[::-1]
    M_count = s.count("M")
    M_lis = [0] * M_count
    M_count //= 2
    tmp = 0
    k = 0
            tmp += 1
            tmp -= 1
            M_lis[k] = tmp
            k += 1
    M_lis.sort()
    print(-sum(M_lis[:M_count]) + sum(M_lis[M_count:]))


    return

        return a * t + b * math.sin(c * t * math.pi)
    a, b, c = LI()
    ok = 99 // a + 1
    ng = 0
        t = (ok + ng) / 2
        ft = f(t)
            print(t)
            return
            ok = t
            ng = t
    return

    A()