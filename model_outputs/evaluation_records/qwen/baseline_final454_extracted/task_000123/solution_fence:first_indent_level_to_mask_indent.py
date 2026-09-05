'''
自宅用PCでの解答
'''
import math
#import numpy as np
import itertools
import queue
import bisect
from collections import deque,defaultdict
import heapq as hpq
from sys import stdin,setrecursionlimit
#from scipy.sparse.csgraph import dijkstra
#from scipy.sparse import csr_matrix
ipt = stdin.readline
setrecursionlimit(10**7)
mod = 10**9+7
dir = [(-1,0),(0,-1),(1,0),(0,1)]
alp = "abcdefghijklmnopqrstuvwxyz"

def main():
    n = int(ipt())
    a = [int(i)-1 for i in ipt().split()]
    dp = [[-10**18]*n for i in range(n)]
    add = 0
    ma = 0
    manm = [-10**18]*n
    manm[a[0]] = 0
    manm[a[1]] = 0

    dp[a[0]][a[1]] = 0
    for k in range(3,3*n,3):
        a0 = a[k-1]
        a1 = a[k]
        a2 = a[k+1]

        if a0 == a1 == a2:
            add += 1

        elif a0 != a1 != a2 != a0:
            pdp0 = dp[0][0]*1
            pdp1 = dp[1][1]*1
            pdp2 = dp[2][2]*1
            dp0 = dp[a0]
            dp1 = dp[a1]
            dp2 = dp[a2]

            for i in range(n):
                dp0[i] = manm[i]
                dp1[i] = manm[i]
                dp2[i] = manm[i]
            if ma < pdp0+1:
                dp1[a2] = pdp0+1
            else:
                dp1[a2] = ma
            if ma < pdp1+1:
                dp0[a2] = pdp1+1
            else:
                dp0[a2] = ma
            if ma < pdp2+1:
                dp0[a1] = pdp2+1
            else:
                dp0[a1] = ma

            if manm[a1] < dp1[a2]:
                manm[a1] = dp1[a2]
            if manm[a2] < dp1[a2]:
                manm[a2] = dp1[a2]
            if manm[a0] < dp0[a2]:
                manm[a0] = dp0[a2]
            if manm[a2] < dp0[a2]:
                manm[a2] = dp0[a2]
            if manm[a1] < dp0[a1]:
                manm[a1] = dp0[a1]
            if manm[a0] < dp0[a1]:
                manm[a0] = dp0[a1]

            ma = max(manm)

        else:
            if a0 == a1:
                p = a0
                q = a2
            elif a1 == a2:
                p = a1
                q = a0
            else:
                p = a2
                q = a1
            pdpp = dp[p][p]*1
            pdpq = dp[q][q]*1
            dpp = dp[p]
            dpq = dp[q]

            do = []
            for i in range(n):
                dpip = dp[i][p]
                f = False

                if dpip > 0:
                    f = True
                    if manm[i] < dpip:
                        dpp[i] = dpip
                        manm[i] = dpip
                        if manm[p] < dpip:
                            do.append((p, dpip))
                if not f:
                    if manm[i] < pdpq+1:
                        dpp[i] = pdpq+1
                        manm[i] = pdpq+1
                        if manm[p] < pdpq+1:
                            do.append((p, pdpq+1))
                    else:
                        dpp[i] = manm[i]
                        if manm[p] < manm[i]:
                            do.append((p, manm[i]))

                if manm[i] < pdpq+1:
                    dpp[i] = pdpq+1
                    manm[i] = pdpq+1
                    if manm[p] < pdpq+1:
                        do.append((p,pdpq+1))
                else:
                    dpp[i] = manm[i]
                    if manm[p] < manm[i]:
                        do.append((p,manm[i]))

            if ma > pdpp+1:
                dpp[q] = ma
            else:
                dpp[q] = pdpp+1

            if ma > pdpq+1:
                dpp[p] = ma
            else:
                dpp[p] = pdpq+1

            if manm[p] < dpp[p]:
                manm[p] = dpp[p]
            if manm[p] < dpp[q]:
                manm[p] = dpp[q]
            if manm[q] < dpp[q]:
                manm[q] = dpp[q]
            for i,j in do:
                if manm[i] < j:
                    manm[i] = j

            ma = max(manm)

    dp[a[-1]][a[-1]] += 1

    ma = 0
    for i in dp:
        for j in i:
            if j > ma:
                ma = j

    print(ma+add)



    return None

if __name__ == '__main__':
    main()
