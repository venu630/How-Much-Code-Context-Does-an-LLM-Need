#!usr/bin/env python3
from collections import defaultdict
from collections import deque
from heapq import heappush, heappop
import sys
import math
import bisect
import random
def LI(): return list(map(int, sys.stdin.readline().split()))
def I(): return int(sys.stdin.readline())
def LS():return list(map(list, sys.stdin.readline().split()))
def S(): return list(sys.stdin.readline())[:-1]
def IR(n):
    l = [None for i in range(n)]
    for i in range(n):l[i] = I()
    return l
def LIR(n):
    l = [None for i in range(n)]
    for i in range(n):l[i] = LI()
    return l
def SR(n):
    l = [None for i in range(n)]
    for i in range(n):l[i] = S()
    return l
def LSR(n):
    l = [None for i in range(n)]
    for i in range(n):l[i] = LS()
    return l
sys.setrecursionlimit(1000000)
mod = 1000000007

#A
def A():
    n = I()
    s = 0
    ans = "YES"
    for i in range(n):
        k = input()
        if k == "Un":
            s -= 1
        else:
            s += 1
        if s < 0:
            ans = "NO"
    if s:
        print("NO")
    else:
        print(ans)
    return

#B
def B():
    return

#C
def C():
    n,q = LI()
    p = LIR(n)
    for _ in range(q):
        x0,y0,z0,s,t,u = LI()
        a,b,c = (s-x0,t-y0,u-z0)
        ans = 0
        su = a**2+b**2+c**2
        Looking at the problem, I need to find the maximum value on a line segment within a 3D grid.

        The line segment is defined by starting point (x0, y0, z0) and direction vector (s, t, u). For integer k ≥ 0, points on the line are (x0 + s*k, y0 + t*k, z0 + u*k), constrained to 0 ≤ x,y,z < N.

        The code currently has:
        - Reading the grid into `p` (but it's reading n lines, each with n integers, but for a 3D grid of size N×N×N, we need N² lines with N integers each)
        - For each query, it reads x0,y0,z0,s,t,u
        - It calculates a,b,c = (s-x0, t-y0, u-z0) - this seems wrong, should be the direction vector itself
        - It calculates su = a²+b²+c² - this is unnecessary
        - Then there's a [MASK] placeholder

        Let me analyze what should happen:
        1. Start from (x0, y0, z0)
        2. Move in direction (s, t, u) for k = 0, 1, 2, ... until we go out of bounds
        3. For each valid point, check if it's within [0, N-1] for all coordinates
        4. Find the maximum grid value among these points

        The current code has issues:
        - It reads only n lines for the grid, but should read n*n lines (each with n integers) for a 3D grid
        - The calculation of a,b,c is wrong - should be s,t,u directly
        - Need to iterate through valid k values

        For finding valid k values:
        - x = x0 + s*k must satisfy 0 ≤ x < N
        - y = y0 + t*k must satisfy 0 ≤ y < N
        - z = z0 + u*k must satisfy 0 ≤ z < N
        - k ≥ 0

        So k must satisfy:
        - If s > 0: k ≤ (N-1-x0)/s, k ≥ 0
        - If s < 0: k ≤ -x0/s, k ≥ 0 (but since k≥0 and s<0, x decreases, so k ≤ -x0/s)
        - If s = 0: x0 must be in [0, N-1], otherwise no points

        Actually, simpler approach: iterate k from 0 upwards until any coordinate goes out of bounds.

        But since the grid is finite, we can calculate the maximum k:
        - If s > 0: max_k_x = (N-1 - x0) // s
        - If s < 0: max_k_x = (-x0) // (-s) = (-x0) // abs(s) but need to be careful with integer division
        - If s = 0: if x0 not in [0, N-1], no valid points; else k can be any value for x constraint

        Better approach: find the maximum k such that all coordinates stay in bounds.

        For each direction component:
        - If s > 0: k ≤ (N-1-x0)/s
        - If s < 0: k ≤ (-x0)/s (since s is negative, this gives positive bound)
        - If s = 0: no constraint from x (if x0 is in bounds)

        So max_k = min of the individual max_k values for each dimension, and k ≥ 0.

        But we also need to ensure we start in bounds: if (x0,y0,z0) is not in [0,N-1]^3, then no points.

        Actually, the problem says "within the grid", so we should only consider points that are in bounds.

        Let me write the logic for the mask:


                ans = 0
                # Check if starting point is in bounds
                if not (0 <= x0 < n and 0 <= y0 < n and 0 <= z0 < n):
                    print(ans)
                    continue

                # Find maximum k such that all coordinates stay in [0, n-1]
                max_k = float('inf')
                if s > 0:
                    max_k = min(max_k, (n-1 - x0) // s)
                elif s < 0:
                    max_k = min(max_k, (-x0) // (-s))  # since s<0, -s>0
                # if s == 0, no constraint from x (assuming x0 in bounds)

                if t > 0:
                    max_k = min(max_k, (n-1 - y0) // t)
                elif t < 0:
                    max_k = min(max_k, (-y0) // (-t))
        print(ans)
    return

#D
def D():
    return

#E
def E():
    return

#F
def F():
    return

#G
def G():
    return

#H
def H():
    return

#I
def I_():
    return

#J
def J():
    return

#Solve
if __name__ == "__main__":
    C()

