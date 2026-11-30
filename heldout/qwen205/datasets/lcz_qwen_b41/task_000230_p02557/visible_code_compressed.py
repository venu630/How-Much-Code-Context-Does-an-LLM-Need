#!/usr/bin/env python3
from heapq import heappush, heappop
import sys
sys.setrecursionlimit(10**6)
INF = 10 ** 9 + 1  # sys.maxsize # float("inf")
MOD = 10 ** 9 + 7

# ... 


 

def solve(N, AS, BS):

    acount = [0] * (N + 10)
    bcount = [0] * (N + 10)
    for i in range(N):
        acount[AS[i]] += 1
        bcount[BS[i]] += 1
 

    # ... 

    debug("queue", queue)
    ret = []
    for i in range(N):
        cx, x = heappop(queue)
        [MASK]
 

    # ... 


 

def main():

    # parse input
    N = int(input())
    AS = list(map(int, input().split()))
    BS = list(map(int, input().split()))
    solve(N, AS, BS)
 


# tests

T01 = """
2
1 1
1 1
"""

    # ... 

T02 = """
2
1 1
1 2
"""

    # ... 

T03 = """
2
1 3
2 3
"""

TEST_T03 = """
>>> as_input(T03)
>>> main()
3 2
"""
 

    # ... 

TEST_T1 = """
>>> as_input(T1)
>>> main()
2 2 3 1 1 1
"""

# ... 
