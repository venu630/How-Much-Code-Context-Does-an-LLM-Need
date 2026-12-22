import sys
import math
from collections import defaultdict
from bisect import bisect_left, bisect_right

sys.setrecursionlimit(10**7)
    return sys.stdin.readline()[:-1]


return int(input())
return list(map(int, input().split()))
        return [[] for _ in range(col)]
        return [I() for _ in range(row)]
        read_all = [LI() for _ in range(row)]
        return map(list, zip(*read_all))


  input()

        ok.append(i)

    [MASK]

            dp2[i] = 1
                dp2[i] = max(dp2[i+1],dp2[i+C+1]+1)
                dp2[i] = max(dp2[i+1],1)
        dp2[i] = dp2[i+1]

        left.append(i)
        now += 1
        right.append(i)
        now += 1

        p = bisect_left(ok,i+C+1)
            ne[i] = ok[p]

        p = bisect_left(ok,i+1)
            neo[i] = ok[p]

    p1 = bisect_right(left,i-1)-1
    p2 = bisect_left(right,i+1)
            num = 0
            num = dp2[right[p2]]
            num = dp[left[p1]]
            v1 = left[p1]
            v2 = right[p2]
                num = dp[v1]+dp2[v2]-1
                num = dp[v1]+dp2[v2]
                nex = ne[v1]
                    num = dp[v1]
                    right = neo[nex]
                        num = dp[v1]
                        num = dp[v1]+dp2[right]
                    num = dp[v1]+dp2[nex]
        ans.append(i)

    print(a+1)