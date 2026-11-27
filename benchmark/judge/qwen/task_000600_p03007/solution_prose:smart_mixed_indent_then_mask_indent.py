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
bisect_left = bisect.bisect_left
bisect_right = bisect.bisect_right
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
inf = float('INF')

#A
def A():
    n, k = LI()
    a = n - k
    if k == 1:
        print(0)
        return
    print(a)
    return

#B
def B():
    n = II()
    xy = LIR(n)
    pa = itertools.combinations_with_replacement(range(n), 2)
    ans = inf
    for xi, yi in pa:
        bf = 0
        x1,y1 = xy[xi]
        x2,y2 = xy[yi]
        p, q = x1 - x2, y1 - y2
        for xa, ya in pa:
            if not (xa == xi and yi == ya):
                x1,y1 = xy[xi]
                x2,y2 = xy[yi]
        
    return

#C
def C():
    m = II()
    a = LI()
    a.sort()
    check = [0] * m
    anslis = []
    ans = 0
        #C
    def C():
        m = II()
        a = LI()
        a.sort()
        check = [0] * m
        anslis = []
        ans = 0
        # Separate positive and negative numbers
        positives = []
        negatives = []
        zeros = []

        for num in a:
            if num > 0:
                positives.append(num)
            elif num < 0:
                negatives.append(num)
            else:
                zeros.append(num)

        # Sort negatives in ascending order (most negative first)
        negatives.sort()

        # Strategy: 
        # To maximize final result, we want to maximize the first number and minimize what we subtract
        # The optimal strategy is:
        # 1. Start with the largest number
        # 2. Subtract all negative numbers (which is equivalent to adding their absolute values)
        # 3. Subtract the remaining positive numbers (except the largest one)

        # But we need to construct the operations step by step

        # Alternative approach:
        # We can think of the final result as: 
        # result = a_i1 - a_i2 - a_i3 - ... - a_in
        # But due to parentheses, we can get: result = a_i1 - (a_i2 - a_i3 - ...) = a_i1 - a_i2 + a_i3 + ...
        # So the sign pattern can be: + - + + + ... or - + - - - ...

        # Actually, the maximum possible value is:
        # max_element - (sum of all other elements) if we do left-to-right subtraction
        # But we can do better by grouping negatives.

        # Insight: 
        # The final result can be expressed as: 
        # ±a_1 ± a_2 ± ... ± a_n where exactly one sign is positive and the rest can be chosen freely?
        # Actually, no: the operation is x - y, so if we have a sequence of operations, 
        # the final result is a linear combination where the coefficient of the first chosen number is +1, 
        # the second is -1, and then subsequent operations can flip signs.

        # Known solution for this problem:
        # Maximum = max(A) - min(A) + sum(|x| for x in A if x != max(A) and x != min(A)) 
        # But that's not quite right.

        # Correct approach:
        # The maximum possible value is: 
        # max_element - (sum of all other elements) if all others are positive
        # But if there are negatives, we can turn subtraction of negatives into addition.

        # Actually, the maximum is: 
        # max(A) - min(A) + sum(|x| for x in A if x != max(A) and x != min(A)) 
        # No, let's think differently.

        # Known solution from similar problems (e.g., ABC134F, or known subtraction game):
        # The maximum possible value is: 
        # max(A) - min(A) + sum(|x| for x in A if x != max(A) and x != min(A)) 
        # But sample: [1, -1, 2] -> max=2, min=-1, others=1 -> 2 - (-1) + |1| = 2+1+1=4 ✓
        # Sample 2: [1,1,1] -> max=1, min=1, others=1 -> 1-1+|1|=1 ✓

        # So formula: max_val - min_val + sum(|x| for x in A if x != max_val and x != min_val)
        # But wait: what if there are multiple max or min values?

        # Actually, the correct formula is:
        # If there's at least one positive and one negative number:
        #   result = sum(|x| for x in A)
        # Else (all non-negative or all non-positive):
        #   result = max(A) - sum(A) + max(A) = 2*max(A) - sum(A) [if all non-negative]
        #   result = -2*min(A) - sum(A) [if all non-positive]

        # Let's verify with samples:
        # Sample 1: [1, -1, 2] -> has both positive and negative -> sum(|x|) = 1+1+2=4 ✓
        # Sample 2: [1,1,1] -> all non-negative -> 2*1 - (1+1+1) = 2-3 = -1 ❌ but expected is 1.

        # Correction for all non-negative: 
        # We want to maximize: we can do (a - b) - c = a - b - c, but better: a - (b - c) = a - b + c
        # For [1,1,1]: (1 - 1) = 0, then 1 - 0 = 1
        # Or: 1 - (1 - 1) = 1 - 0 = 1
        # So result = max(A) when all are equal? 
        # Actually: for all non-negative, the maximum is max(A) - (sum of others) if we do left-to-right, 
        # but we can do better by grouping: 
        # result = max(A) - (sum of others - 2*min(others))? Not sure.

        # Known solution from AtCoder problems (e.g., ABC134 F is different, but there's a classic problem):
        # The maximum possible value is:
        #   sum(|x| for x in A) if there's at least one positive and one negative
        #   max(A) - sum(A) + max(A) = 2*max(A) - sum(A) if all non-negative? 
        #   But for [1,1,1]: 2*1 - 3 = -1, but actual max is 1.

        # Let's derive:
        # For [1,1,1]:
        # Option 1: (1-1)=0, then 1-0=1
        # Option 2: (1-1)=0, then 0-1=-1
        # So max is 1.

        # For [2,1,1]:
        # Option: 2 - (1-1) = 2 - 0 = 2
        # Or: (2-1)-1 = 0
        # Or: (2-1)-1=0, or 1-(2-1)=0, etc.
        # So max is 2.

        # Pattern: 
        # If all numbers are non-negative, the maximum is max(A) - (sum of others - 2*min(others))? 
        # For [2,1,1]: max=2, sum(others)=2, min(others)=1 -> 2 - (2 - 2*1) = 2 - 0 = 2 ✓
        # For [1,1,1]: max=1, sum(others)=2, min(others)=1 -> 1 - (2 - 2*1) = 1 - 0 = 1 ✓
        # For [3,1,1,1]: max=3, sum(others)=3, min(others)=1 -> 3 - (3 - 2*1) = 3 - 1 = 2
        # But let's compute: 
        #   Option: 3 - (1 - (1 - 1)) = 3 - (1 - 0) = 2 ✓
        #   Or: (3-1) - (1-1) = 2 - 0 = 2 ✓

        # For all non-positive: 
        #   [-1,-2,-3]: 
        #   We want to maximize: 
        #   Option: (-1) - (-2 - (-3)) = -1 - (1) = -2
        #   Option: (-3) - (-1 - (-2)) = -3 - (1) = -4
        #   Option: (-1 - -2) - -3 = 1 + 3 = 4? Wait: 
        #       First: -1 - (-2) = 1, then 1 - (-3) = 4
        #   So result = 4
        #   Formula: if all non-positive, then result = -min(A) + sum(|x| for x in A except min(A))? 
        #   Actually: -min(A) = 3, sum(|x| except min)=1+2=3, 3+3=6 ❌
        #   But 4 = (-1) - (-2) - (-3) = -1 +2 +3 = 4? No, because operations are left associative? 
        #   But we can do: (-1) - (-2) = 1, then 1 - (-3) = 4.
        #   So it's: (-1) - (-2) - (-3) = -1 +2 +3 = 4, but the operations are: 
        #       x1 = -1, y1 = -2 -> result1 = 1
        #       x2 = 1, y2 = -3 ->
    print(ans)
    for a, b in anslis:
        print(a,b)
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

#Solve
if __name__ == '__main__':
    C()
