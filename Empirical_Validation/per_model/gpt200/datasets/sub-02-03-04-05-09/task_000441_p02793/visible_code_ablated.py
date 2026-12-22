import sys
import math
import copy
from heapq import heappush, heappop, heapify
from functools import cmp_to_key
from bisect import bisect_left, bisect_right
from collections import defaultdict, deque, Counter

   input()
   input()
    input()
         input()



    a, b = b, a % b
    return a


    d = n - 1
    d = d // (d & -d)
    L = [2]
        t = d
        y = pow(a, t, n)
        continue
            y = (y * y) % n
            return 0
            t <<= 1
    return 1


    m = 1 << n.bit_length() // 8
        f = lambda x: (x * x + c) % n
        y, r, q, g = 2, 1, 1, 1
            x = y
                y = f(y)
            k = 0
                ys = y
                    y = f(y)
                    q = q * abs(x - y) % n
                g = gcd(q, n)
                k += m
            r <<= 1
            g = 1
                ys = f(ys)
                g = gcd(abs(x - ys), n)
                return g
                return n // g
            return findFactorRho(g)


    i = 2
    ret = {}
    rhoFlg = 0
    [MASK]

    ret[n] = 1
    ret = {x: ret[x] for x in sorted(ret)}
    return ret

    n = getN()
    nums = getList()
    d = dict()
        res = primeFactor(num)
                d[k] = v
                d[k] = v


    big = 1
        big *= pow(k, v, MOD)
        big %= MOD
    ans = 0
        ans += big * divide(num)
        ans %= MOD

    print(ans)

    n = getN()
        solve()

    return
    solve()