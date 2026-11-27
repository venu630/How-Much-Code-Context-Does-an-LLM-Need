from collections import defaultdict,deque
from heapq import heappush, heappop
import sys, math, bisect, random, itertools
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

    a, b = LI()
        print("IMPOSSIBLE")
        return
    print((a + b) // 2)
    return

    n = II()
    p = LI()
            break
            print("YES")
            return
    [MASK]
    print("NO")
    return

    n = II()
    a = LI()
    b = LI()
    ans = 0
            ans += b[i]
            continue
        ans += a[i]
        b[i] -= a[i]
            ans += b[i]
            a[i + 1] -= b[i]
            continue
        ans += a[i + 1]
        a[i + 1] = 0
    print(ans)
    return

    s = S()
    s = s[::-1]
    dp = [[0] * 13 for _ in range(len(s))]
    remain = 1
            dp[0][i] = 1
        dp[0][int(s[0])] = 1
        remain = (remain * 10) % 13
        dpi = dp[i]
        dpi1 = dp[i-1]
                    dpi[(j + remain * k) % 13] += dpi1[j]
                    dpi[(j + remain * k) % 13] %= mod
                dpi[(j + remain * int(s[i])) % 13] += dpi1[j]
    print(dp[-1][5])
    return

    return

    return

    B()