#!/usr/bin/env python3
from collections import defaultdict,deque
from heapq import heappush, heappop
from bisect import bisect_left, bisect_right
import sys, random, itertools, math
sys.setrecursionlimit(10**5)
input = sys.stdin.readline
sqrt = math.sqrt
def LI(): return list(map(int, input().split()))
def LF(): return list(map(float, input().split()))
def LI_(): return list(map(lambda x: int(x)-1, input().split()))
def II(): return int(input())
def IF(): return float(input())
def LS(): return list(map(list, input().split()))
def S(): return list(input().rstrip())
def IR(n): return [II() for _ in range(n)]
def LIR(n): return [LI() for _ in range(n)]
def FR(n): return [IF() for _ in range(n)]
def LFR(n): return [LI() for _ in range(n)]
def LIR_(n): return [LI_() for _ in range(n)]
def SR(n): return [S() for _ in range(n)]
def LSR(n): return [LS() for _ in range(n)]
mod = 1000000007
inf = 1e10


def gcd(a, b):
    while b:
        a, b = b, a % b
    return a
#solve
def solve():
    w, h, a, b = LI()
    if a == 0 or b == 0:
        if ((a == 0) ^ (b == 0)):
            if h // 2 == a:
                for y in range(w):
                    for x in range(h):
                        if x & 1:
                            print(1, end="")
                        else:
                            print(0, end="")
                    print()
            if a == 0 or b == 0:
                if ((a == 0) ^ (b == 0)):
                    if h // 2 == a:
                        for y in range(w):
                            for x in range(h):
                                if x & 1:
                                    print(1, end="")
                                else:
                                    print(0, end="")
                            print()
                    [MASK]
                else:
                    for y in range(w):
                        for x in range(h):
                            if x == y:
                                print(1, end="")
                            else:
                                print(0, end="")
                        print()
                return
        else:
            for y in range(w):
                for x in range(h):
                    if x == y:
                        print(1, end="")
                    else:
                        print(0, end="")
                print()
        return
    gcdha = gcd(h, a)
    gcdwb = gcd(w, b)
    h = h // gcdha
    w = w // gcdwb
    a = a // gcdha
    b = b // gcdwb
    ans = []
    if a == 1 and b == 1:
        tmp = []
        for y in range(w):
            ttmp = []
            for x in range(h):
                if y == x:
                    ttmp.append("1")
                else:
                    ttmp.append("0")
            tmp.append(ttmp * gcdwb)
        ans = tmp * gcdha
        for a in ans:
            print("".join(a))
        return
    if (h // 2 == a and b == 1) or (w // 2 == b and a == 1):
        tmp = []
        for y in range(w):
            ttmp = []
            for x in range(h):
                if b == 1:
                    if y != w - 1:
                        if x >= h // 2:
                            ttmp.append("0")
                        else:
                            ttmp.append("1")
                    else:
                        if x >= w // 2:
                            ttmp.append("1")
                        else:
                            ttmp.append("0")
                elif a == 1:
                    if x != h - 1:
                        if y >= w // 2:
                            ttmp.append("0")
                        else:
                            ttmp.append("1")
                    else:
                        if y >= w // 2:
                            ttmp.append("1")
                        else:
                            ttmp.append("0")
            tmp.append(ttmp * gcdwb)
        ans = tmp * gcdha
        for a in ans:
            print("".join(a))
        return
    else:
        print("No")
    return


#main
if __name__ == '__main__':
    solve()
