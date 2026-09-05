#!usr/bin/env python3
from collections import defaultdict
from collections import deque
from heapq import heappush, heappop
import sys
import math
import bisect
import random
import itertools
sys.setrecursionlimit(10**5)
stdin = sys.stdin
def LI(): return list(map(int, stdin.readline().split()))
def LF(): return list(map(float, stdin.readline().split()))
def LI_(): return list(map(lambda x: int(x)-1, stdin.readline().split()))
def II(): return int(stdin.readline())
def IF(): return float(stdin.readline())
def LS(): return list(map(list, stdin.readline().split()))
def S(): return list(stdin.readline().rstrip())
def IR(n): return [II() for _ in range(n)]
def LIR(n): return [LI() for _ in range(n)]
def FR(n): return [IF() for _ in range(n)]
def LFR(n): return [LI() for _ in range(n)]
def LIR_(n): return [LI_() for _ in range(n)]
def SR(n): return [S() for _ in range(n)]
def LSR(n): return [LS() for _ in range(n)]
mod = 1000000007

#A
def A():
    n, m = LI()
    print((n-1)*(m-1))
    return

#B
def B():
    s = S()
    print(s[0]+str(len(s)-2)+s[-1])
    return

#C
def C():
    II()
    a = LI()
    a1 = 0
    a2 = 0
    a3 = 0
    for ai in a:
        if not ai % 4:
            a3 += 1
            continue
        if not ai % 2:
            a2 += 1
            continue
        a1 += 1
    if a2:
        print(["No", "Yes"][a3 >= a1])
        return
    print(["No", "Yes"][a3 >= a1 - 1])
    return
"""
    n, m = LI()
    x = -1
    y = -1
    z = -1
    for i in range(n + 1):
        a = m - 9000 * i - 1000 * n
        if a % 4000 == 0 and a >= 0 and n - i - a / 4000 >= 0:
            y = a / 4000
            z = n - i - y
            x = i
            break
    print(int(x),int(y),int(z))
"""

#D
def D():
    move = [[1, 0], [0, 1], [-1, 0], [0, -1]]
    h, w = LI()
    II()
    a = LI()
    ans = [[None] * w for i in range(h)]
    x = 0
    y = 0
    diarect = 0
    for step, count in enumerate(a, 1):
        for _ in range(count):
            ans[y][x] = step
            next_found = False
            for dx, dy in move:
                nx, ny = x + dx, y + dy
                if 0 <= nx < w and 0 <= ny < h and ans[ny][nx] is None:

                    left_ok = (nx == 0) or (ans[ny][nx-1] is not None)
                    up_ok = (ny == 0) or (ans[ny-1][nx] is not None)

                    if left_ok and up_ok:
                        x, y = nx, ny
                        next_found = True
                        break
            if not next_found:
                for dx, dy in move:
                    nx, ny = x + dx, y + dy
                    if 0 <= nx < w and 0 <= ny < h and ans[ny][nx] is None:


                        row_ok = True
                        if ny > 0:
                            filled_above = sum(1 for j in range(w) if ans[ny-1][j] is not None)
                            if filled_above < nx + 1:
                                row_ok = False

                        col_ok = True
                        if nx > 0:
                            filled_left = sum(1 for i in range(h) if ans[i][nx-1] is not None)
                            if filled_left < ny + 1:
                                col_ok = False

                        if row_ok and col_ok:
                            x, y = nx, ny
                            next_found = True
                            break
                if not next_found:
                    for dx, dy in move:
                        nx, ny = x + dx, y + dy
                        if 0 <= nx < w and 0 <= ny < h and ans[ny][nx] is None:
                            x, y = nx, ny
                            next_found = True
                            break
            
    for a in ans:
        print(" ".join(map(str, a)))
    return

#Solve
if __name__ == '__main__':
    D()
