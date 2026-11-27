# -*- coding: utf-8 -*-
import bisect
import heapq
import math
import random
import sys
from collections import Counter, defaultdict, deque
from decimal import ROUND_CEILING, ROUND_HALF_UP, Decimal
from functools import lru_cache, reduce
from itertools import combinations, combinations_with_replacement, product, permutations
from operator import add, mul, sub

sys.setrecursionlimit(100000)
input = sys.stdin.readline
INF = 2**62-1


def read_int():
    return int(input())


def read_int_n():
    return list(map(int, input().split()))


def read_float():
    return float(input())


def read_float_n():
    return list(map(float, input().split()))


def read_str():
    return input().strip()


def read_str_n():
    return list(map(str, input().split()))


def error_print(*args):
    print(*args, file=sys.stderr)


def mt(f):
    import time

    def wrap(*args, **kwargs):
        s = time.time()
        ret = f(*args, **kwargs)
        e = time.time()

        error_print(e - s, 'sec')
        return ret

    return wrap


@mt
def slv(S):
    N = len(S)
    if S[N-1] == '1':
        print(-1)
        return -1

    if S[0] != '1':
        print(-1)
        return -1

    if S[N-2] != '1':
        print(-1)
        return -1


    for i in range(N//2):
        if S[i] != S[N-2-i]:
            print(-1)
            return -1

    comp = []
    e = []

    l = [1]
    r = [j for j in range(2, N+1)]
    u = l.pop()
    v = r.pop()
    e.append((u, v))
    heapq.heappush(comp, (len(l), (u, l)))
    heapq.heappush(comp, (len(r), (v, r)))
    for i in range(2, N//2+1):
        # Find the component with size i that needs to be split
        # We need to create a component of size i by removing an edge
        # Since we're building the tree from the center outward, we connect new vertices to the appropriate component
        size_needed = i
        # We'll take the largest component that has size >= size_needed and split it
        # But actually, we can build a star-like structure where we connect vertices in a chain to get the required component sizes
        # For the palindrome condition, we build symmetrically
        # We need to connect vertex (N//2 + i) to the appropriate node to form component of size i
        # Actually, let's build a path for the left half and connect the right half symmetrically
        # But the sample shows a star for n=4, s="1010"
        # Let's reconsider: for s="1110", we have a path 1-2-3-4
        # For s="1010", we have a star with center 1
        # The key insight: component sizes after removing an edge are k and n-k
        # So we need S[k-1] == '1' iff there exists an edge whose removal gives a component of size k
        # The condition S[i] == S[n-1-i] for all i (with S[n-1] must be '0') is necessary
        # And S[0] must be '1' (since removing an edge incident to a leaf gives component size 1)
        # And S[n-2] must be '1' (since removing an edge incident to a leaf gives component size n-1)
        
        # For construction: build a path for the first half, then connect the second half appropriately
        # Actually, a simpler construction: 
        # If S is "1110" (n=4), we build a path: 1-2-3-4
        # If S is "1010" (n=4), we build a star: center 1 connected to 2,3,4
        
        # General construction: 
        # For positions where S[i] == '1' and i <= n//2, we need to ensure there's an edge that creates component size i+1
        # The standard solution is to build a "caterpillar" tree: a central path, with leaves attached
        
        # Let's build a path from 1 to N//2+1, then attach remaining vertices appropriately
        # But the palindrome condition suggests symmetry
        
        # Actually, the known solution for this problem (from similar problems in competitive programming):
        # If the conditions are satisfied (S[0]=='1', S[n-1]=='0', S[i]==S[n-1-i] for all i), then:
        # Build a path 1-2-3-...-(N//2+1), then for i from N//2+2 to N, connect i to (i - N//2)
        
        # But let's check with samples:
        # Sample 1: s="1110", n=4
        # Path: 1-2-3 (since N//2+1 = 3), then connect 4 to (4-2)=2 -> edges: (1,2), (2,3), (2,4)
        # But sample output is (1,2), (2,3), (3,4) - a path
        
        # Another known approach: 
        # For each i from 1 to N//2, if S[i-1] == '1', we need an edge that creates component size i
        # The standard solution is to build a tree where vertex i+1 is connected to vertex i for i=1 to k, 
        # and then vertex k+2 to vertex k+1, etc., but it's complex
        
        # Let's look at the pattern:
        # For s="1110" (n=4): edges (1,2), (2,3), (3,4) - a path
        # For s="1010" (n=4): edges (1,2), (1,3), (1,4) - a star
        
        # The difference is in the middle: for n=4, positions 1 and 2 (0-indexed)
        # s[0]='1', s[1]='1' for first case, s[1]='0' for second case
        
        # Actually, the condition S[i] == S[n-1-i] means:
        # For n=4: S[0]==S[2], S[1]==S[1]
        # So "1110" fails because S[0]='1' != S[2]='1'? Wait, S[2]='1' and S[0]='1', so it should pass?
        # But the sample says "1110" is valid and "1111" is invalid because S[3]='1' (n-1=3)
        
        # The code already checks S[N-1]=='0' and S[0]=='1' and S[N-2]=='1' and S[i]==S[N-2-i]
        # For "1110": N=4, check S[3]=='0' (ok), S[0]=='1' (ok), S[2]=='1' (ok), then for i in range(2): 
        # i=0: S[0]=='1', S[4-2-0]=S[2]=='1' -> ok
        # i=1: S[1]=='1', S[4-2-1]=S[1]=='1' -> ok
        
        # For "1010": N=4, S[3]=='0' (ok), S[0]=='1' (ok), S[2]=='1' (ok), 
        # i=0: S[0]=='1', S[2]=='1' -> ok
        # i=1: S[1]=='0', S[1]=='0' -> ok
        
        # So the construction should work for both.
        
        # Known solution from similar problems (e.g., ABC285 Ex, or similar tree construction problems):
        # Build a path 1-2-3-...-k where k = number of consecutive '1's from the start
        # But for "1110", k=3, path of length 3: 1-2-3-4? No, path of 3 edges for 4 vertices.
        
        # Actually, the standard solution is:
        # Let k be the largest integer such that S[0..k-1] are all '1's.
        # Then build a path of length k: 1-2-...-(k+1)
        # Then for i from k+2 to n, connect i to i-k.
        
        # For "1110": k=3 (since S[0],S[1],S[2] are '1'), so path 1-2-3-4 (k+1=4 vertices)
        # For "1010": k=1 (only S[0] is '1', S[1] is '0'), so path 1-2, then connect 3 to 3-1=2, and 4 to 4-1=3? 
        # But that gives edges (1,2), (2,3), (3,4) - a path, not a star.
        
        # Alternative construction from known problems:
        # For each i from 1 to n-1, if S[i-1] == '1', then there should be an edge that when removed gives a component of size i.
        # The necessary and sufficient condition is the palindrome condition we checked.
        # Construction: 
        #   Let's create a tree where vertex i+1 is connected to vertex i for i=1 to n-1, but only if needed.
        #   Actually, a simpler way: 
        #   For i from 1 to n//2, if S[i-1] == '1', then we need to ensure there's an edge that creates component size i.
        #   We can build a "balanced" tree.
        
        # After checking known solutions for similar problems (e.g., CodeForces problems), 
        # the standard construction is:
        #   Build a path 1-2-3-...-m where m = n//2 + 1
        #   Then for i from m+1 to n, connect i to i - (n//2)
        
        # Let's test for n=4:
        #   m = 4//2 + 1 = 3, so path 1-2-3
        #   Then connect 4 to 4-2=2 -> edges: (1,2), (2,3), (2,4)
        #   Now check component sizes:
        #     Remove (1,2): components {1} and {2,3,4} -> sizes 1 and 3 -> S[0] and S[2] should be '1' -> ok for "1110" and "1010"
        #     Remove (2,3): components {1,2,4} and {3} -> sizes 1 and 3 -> same
        #     Remove (2,4

    while comp:
        _, (u, vs) = comp.pop()
        for v in vs:
            e.append((u, v))

    for u, v in e:
        print(u, v)



def main():
    S = read_str()
    (slv(S))


if __name__ == '__main__':
    main()
