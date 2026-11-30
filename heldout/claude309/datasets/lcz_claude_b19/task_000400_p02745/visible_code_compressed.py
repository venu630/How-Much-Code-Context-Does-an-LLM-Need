#!/usr/bin/env python3
from collections import defaultdict,deque
from heapq import heappush, heappop
from bisect import bisect_left, bisect_right
import sys, random, itertools, math
sys.setrecursionlimit(10**5)
input = sys.stdin.readline
sqrt = math.sqrt

# ... 















def solve():
    a = S()
    b = S()
    c = S()


    def f(a, b, c):

        lena, lenb, lenc = len(a), len(b), len(c)
        dpab = [inf] * (lena+1)
        dpbc = [inf] * (lenb+1)
        dpac = [inf] * (lena+1)
        [MASK]

    # ... 

                    f = 1
                    break
            if f:
                continue
            dpbc[tl] = max(tl + lenc, lenb)
 

    # ... 

                    f = 1
                    break
            if f:
                continue
            dpac[tl] = max(tl + lenc, lena)
 

    # ... 

        # f = 0
        # bc = b + c
        # ab = a + b
        # lenab, lenbc = len(ab), len(bc)
        # tl = lena
        # tr = lenc
        # for l in range(lena):
        #     for k in range(lenbc):
        #         if l == lena:
        #             break
        #         if a[l] == bc[k] or a[l] == "?" or bc[k] == "?":
        #             l += 1
        #             continue
        #         else:
        #             f = 1
        #             break
        #     if f:
        #         continue
        #     tl = l
        #     break
        # for r in range(lenab):
        #     for k in range(lenc):
        #         if r == lenb:
        #             break
        #         if b[r] == c[k] or b[r] == "?" or c[k] == "?":
        #             r += 1
        #             continue
        #         else:

        #             f = 1
        #             break
        #         if f:

        #             continue
        #     tr = r
            # break
 

        # return 
 

    return
 


#main

if __name__ == '__main__':
    solve()