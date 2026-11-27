#!usr/bin/env python3
from collections import defaultdict,deque
from heapq import heappush, heappop
import sys
import math
import bisect
import random
def LI(): return [int(x) for x in sys.stdin.readline().split()]
def I(): return int(sys.stdin.readline())
def LS():return [list(x) for x in sys.stdin.readline().split()]
def S(): return list(sys.stdin.readline())[:-1]
def IR(n):
    return [I() for i in range(n)]
def LIR(n):
    return [LI() for i in range(n)]
def SR(n):
    return [S() for i in range(n)]
def LSR(n):
    return [LS() for i in range(n)]

sys.setrecursionlimit(1000000)
mod = 1000000007

#A
def A():
    n = I()
    a = LI()
    ans = 0
    for i in a:
        ans ^= i
    if not ans:
        print("Yes")
    else:
        print("No")
    return

#B
def B():
    n,m = LI()

    return

#C
def C():
    n = I()
    p = [(1<<i) for i in range(100)]
    if n in p:
        print("No")
        quit()
    if n+1 in p:
        print("Yes")
        for i in range(1,2*n):
            print(i,i+1)
        quit()
    ans = []
    for i in range(1,3):
        ans.append((i,i+1))
    ans.append((3,n+1))
    for i in range(1,3):
        ans.append((i+n,i+n+1))
    u = 1
    d = 1
    for i in range(2,n//2+n%2):
        ans.append((u,2*i))
        ans.append((d,2*i+1))
        ans.append((2*i,2*i+n+1))
        ans.append((2*i+1,2*i+n))
        u = 2*i+n+1
        d = 2*i+n

    Looking at this problem, I need to understand the structure being built in function C().

    The condition is: for each i from 1 to N, the XOR of weights on the path from vertex i to vertex N+i equals i. Each vertex i and N+i both have weight i.

    Let me analyze the existing code:
    - If N is a power of 2, print "No"
    - If N+1 is a power of 2, print "Yes" with a simple path 1-2-3-...-2N
    - Otherwise, build a more complex structure

    The code builds edges in `ans` list. After the loop, we need to print "Yes" and all the edges.

    Let me trace through what edges are built:
    - `(1,2), (2,3), (3,n+1)` - first 3 edges
    - `(n+1, n+2), (n+2, n+3)` - next 2 edges
    - Then for i from 2 to n//2+n%2-1:
      - `(u, 2*i), (d, 2*i+1)` - connecting to even/odd vertices
      - `(2*i, 2*i+n+1), (2*i+1, 2*i+n)` - cross connections
      - update u, d

    After the loop, we need to print "Yes" followed by all edges in `ans`.

    The missing code should print "Yes" and then print all edges:

    print("Yes")
    for a,b in ans:
        print(a,b)

    return

#D
def D():
    n = I()

    return

#E
def E():
    n = I()

    return

#F
def F():
    n = I()

    return

#Solve
if __name__ == "__main__":
    C()
