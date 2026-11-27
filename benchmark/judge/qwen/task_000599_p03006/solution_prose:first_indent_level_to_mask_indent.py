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
    n,k = LI()
    print(n%k)
    return

#B
def B():
    n = I()
    po = LIR(n)
    ans = float("inf")
    for i in range(n):
        for j in range(n):
            if i != j:
                dx = po[j][0] - po[i][0]
                dy = po[j][1] - po[i][1]
                # Normalize the direction vector (dx, dy)
                g = math.gcd(abs(dx), abs(dy))
                if g != 0:
                    dx //= g
                    dy //= g
                # Use a canonical representation for the direction vector
                if dx < 0 or (dx == 0 and dy < 0):
                    dx, dy = -dx, -dy
                # Count how many points form an arithmetic progression with step (dx, dy)
                # We'll use a dictionary to count chains
                chain_count = defaultdict(int)
                for k in range(n):
                    # Find the "base" point in the chain: the one with smallest index in the progression
                    # We can compute how many steps back we can go from point k
                    # For point k, compute (x_k - i*dx, y_k - i*dy) for i >= 0 until we find a point not in the set
                    # Instead, we'll use a different approach: for each starting point, count the chain length
                    pass
                # Alternative approach: for each direction (dx, dy), build a graph where edges connect points that are (dx, dy) apart
                # Then the minimum cost for this direction is n - (max number of points in a single chain)
                # But we need to consider all possible directions
                # Simpler: for each direction (dx, dy), we can group points into chains
                # A chain is a sequence of points where each consecutive pair differs by (dx, dy)
                # The minimum cost for this direction is the number of chains (since each chain costs 1)
                # So we want min over all directions of (number of chains)
                # But we also need to consider the direction (0,0) which is invalid, but we skip i==j so dx,dy not both zero
                
                # Let's collect all possible directions from pairs of points
                # For each direction (dx, dy), count the number of chains
                pass
    
    # Instead, let's do this properly:
    # For each possible direction vector (dx, dy) that comes from two distinct points
    # Normalize the direction vector to a canonical form
    # Then for each point, we can find its "root" in the chain by going backwards as far as possible
    # The number of chains is the number of distinct roots
    
    # But we also need to consider that the optimal direction might not come from two points?
    # Actually, since we're collecting points that are in arithmetic progression with step (p,q),
    # the optimal (p,q) must be such that many points lie on a line with that step
    # So it's sufficient to consider directions from pairs of points
    
    # Let's collect all unique normalized direction vectors
    directions = set()
    for i in range(n):
        for j in range(n):
            if i != j:
                dx = po[j][0] - po[i][0]
                dy = po[j][1] - po[i][1]
                g = math.gcd(abs(dx), abs(dy))
                if g != 0:
                    dx //= g
                    dy //= g
                if dx < 0 or (dx == 0 and dy < 0):
                    dx, dy = -dx, -dy
                directions.add((dx, dy))
    
    # Also consider the possibility of collecting each point individually (cost n)
    ans = n
    
    # For each direction, compute the number of chains
    for dx, dy in directions:
        # Build a graph: for each point, find if there's a predecessor (point - (dx, dy))
        # Then the number of chains is the number of points with no predecessor
        points_set = set((x, y) for x, y in po)
        chains = 0
        for x, y in po:
            # Check if (x - dx, y - dy) exists
            if (x - dx, y - dy) not in points_set:
                chains += 1
        ans = min(ans, chains)
    
    print(ans)
    print(ans)
    return

#C
def C():
    n = I()
    a = LI()
    a.sort()
    if a[0] >= 0:
        print(sum(a)-2*a[0])
        for i in range(1,n-1):
            print(a[0],a[i])
            a[0] -= a[i]
        print(a[n-1],a[0])
    else:
        if a[-1] < 0:
            print(2*a[-1]-sum(a))
            for i in range(n-1):
                print(a[-1],a[i])
                a[-1] -= a[i]
        else:
            m = bisect.bisect_left(a,0)
            p = n-m
            ans = -sum(a[:m])+sum(a[m:])
            print(ans)
            if p > m:
                l = a[-1]
                a = a[:-1]
                a = a[::-1]
                p -= 1
                p,m = m,p
                k = a[m]-a[m-1]
                print(a[m],a[m-1])
                for i in range(p-1):
                    print(a[m-i-2],k)
                    k = a[m-i-2]-k
                    print(a[m+i+1],k)
                    k = a[m+i+1]-k
                for i in range(m-p):
                    print(k,a[i])
                    k -= a[i]
                print(l,k)
            else:
                k = a[m]-a[m-1]
                print(a[m],a[m-1])
                for i in range(p-1):
                    print(a[m-i-2],k)
                    k = a[m-i-2]-k
                    print(a[m+i+1],k)
                    k = a[m+i+1]-k
                for i in range(m-p):
                    print(k,a[i])
                    k -= a[i]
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

#G
def G():
    n = I()

    return

#H
def H():
    n = I()

    return

#I
def I_():
    n = I()

    return

#J
def J():
    n = I()

    return

#Solve
if __name__ == "__main__":
    B()
