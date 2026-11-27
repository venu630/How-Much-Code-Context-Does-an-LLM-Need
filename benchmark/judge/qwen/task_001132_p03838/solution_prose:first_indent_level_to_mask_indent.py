# -*- coding: utf-8 -*-
import sys
import math
import os
import itertools
import string
import heapq
import _collections
from collections import Counter
from collections import defaultdict
from functools import lru_cache
import bisect
import re
import queue


class Scanner():
    @staticmethod
    def int():
        return int(sys.stdin.readline().rstrip())

    @staticmethod
    def string():
        return sys.stdin.readline().rstrip()

    @staticmethod
    def map_int():
        return [int(x) for x in Scanner.string().split()]

    @staticmethod
    def string_list(n):
        return [input() for i in range(n)]

    @staticmethod
    def int_list_list(n):
        return [Scanner.map_int() for i in range(n)]

    @staticmethod
    def int_cols_list(n):
        return [int(input()) for i in range(n)]


class Math():
    @staticmethod
    def gcd(a, b):
        if b == 0:
            return a
        return Math.gcd(b, a % b)

    @staticmethod
    def lcm(a, b):
        return (a * b) // Math.gcd(a, b)

    @staticmethod
    def roundUp(a, b):
        return -(-a // b)

    @staticmethod
    def toUpperMultiple(a, x):
        return Math.roundUp(a, x) * x

    @staticmethod
    def toLowerMultiple(a, x):
        return (a // x) * x

    @staticmethod
    def nearPow2(n):
        if n <= 0:
            return 0
        if n & (n - 1) == 0:
            return n
        ret = 1
        while(n > 0):
            ret <<= 1
            n >>= 1
        return ret

    @staticmethod
    def sign(n):
        if n == 0:
            return 0
        if n < 0:
            return -1
        return 1

    @staticmethod
    def isPrime(n):
        if n < 2:
            return False
        if n == 2:
            return True
        if n % 2 == 0:
            return False
        d = int(n ** 0.5) + 1
        for i in range(3, d + 1, 2):
            if n % i == 0:
                return False
        return True


class PriorityQueue:
    def __init__(self, l=[]):
        self.__q = l
        heapq.heapify(self.__q)
        return

    def push(self, n):
        heapq.heappush(self.__q, n)
        return

    def pop(self):
        return heapq.heappop(self.__q)


MOD = int(1e09) + 7
INF = int(1e15)


def make_divisors(n):
    divisors = []
    for i in range(1, int(n**0.5)+1):
        if n % i == 0:
            divisors.append(i)
            if i != n // i:
                divisors.append(n//i)

    divisors.sort()
    return divisors


def prime_factorize(n):
    a = []
    while n % 2 == 0:
        a.append(2)
        n //= 2
    f = 3
    while f * f <= n:
        if n % f == 0:
            a.append(f)
            n //= f
        else:
            f += 2
    if n != 1:
        a.append(n)
    return a


def main():
    # sys.stdin = open("sample.txt")
    x, y = Scanner.map_int()
    ans = 0
    if y >= x:
        ans = y - x
    else:
        # Consider cases: direct, flip once, flip twice
        # Case 1: direct increment: y - x (but y < x so this is negative, not valid)
        # Case 2: flip once: x -> -x, then need to go from -x to y
        #   If -x <= y: cost = 1 + (y - (-x)) = 1 + y + x
        #   If -x > y: cost = 1 + (-x - y) + 1 = 2 + (-x - y) [flip back after incrementing]
        # Case 3: flip twice: x -> -x -> x, not helpful
        # Better approach: consider all reasonable strategies
        
        # Strategy 1: go directly (only possible if y >= x, already handled above)
        # Strategy 2: flip once then increment to y
        #   After flip: -x, need to reach y
        #   If y >= -x: cost = 1 + (y - (-x)) = 1 + x + y
        #   If y < -x: need to flip again: cost = 1 + (-x - y) + 1 = 2 - x - y
        # Strategy 3: increment to -y then flip: cost = (-y - x) + 1 = -y - x + 1 (if -y >= x)
        # Strategy 4: flip, increment to some value, flip again to get y
        
        # Actually, let's enumerate the possible optimal strategies:
        # 1. Direct: y - x (only if y >= x)
        # 2. Flip once: 1 + abs(y - (-x)) = 1 + abs(y + x)
        # 3. Flip, increment to some point, flip back: 
        #    x -> -x (1 press), then increment to -y (abs(-y - (-x)) = abs(x - y) presses), then flip to y (1 press)
        #    Total: 2 + abs(x - y)
        # But wait, strategy 3 is only useful when y < 0 and x > 0 or vice versa
        
        # Let's consider all cases:
        # Case A: x <= y: already handled (ans = y - x)
        # Case B: x > y:
        #   Option 1: flip once then increment: 1 + (y - (-x)) = 1 + x + y (if y >= -x, i.e., x + y >= 0)
        #   Option 2: flip once, increment past y, flip again: 2 + (-x - y) (if y < -x, i.e., x + y < 0)
        #   Option 3: increment to -y then flip: (-y - x) + 1 = -x - y + 1 (if -y >= x, i.e., x + y <= 0)
        #   Option 4: flip, increment to y directly: 1 + abs(y + x)
        
        # Actually, the optimal solution is the minimum of:
        # 1. abs(y - x)  [only valid if y >= x, but abs handles it]
        # 2. abs(y + x) + 1  [flip once, then go to y]
        # 3. abs(y + x) + 1  [go to -y then flip: same as above]
        # 4. For the case where we flip twice: 2 + abs(y - x) [worse than direct]
        
        # But sample: x=10, y=-10: 
        #   abs(y-x) = 20, abs(y+x)+1 = abs(0)+1 = 1 -> correct
        #   x=-10, y=-20:
        #   abs(y-x) = 10, abs(y+x)+1 = abs(-30)+1 = 31, but answer is 12
        
        # Let's analyze x=-10, y=-20:
        #   Current: -10, want: -20
        #   Option: flip to 10 (1 press), then decrement to -20? No, can only increment.
        #   So: flip to 10 (1), increment to 20 (10 presses), flip to -20 (1) -> total 12
        #   This is: 2 + (20 - 10) = 2 + 10 = 12
        #   In formula: 2 + abs(abs(x) - abs(y)) when x and y have same sign but we need to flip both ends
        
        # Better approach: consider all possible sequences of flips (0, 1, or 2 flips)
        # 0 flips: y - x (only if y >= x)
        # 1 flip: 
        #   Flip at beginning: cost = 1 + abs(y - (-x)) = 1 + abs(y + x)
        #   Flip at end: cost = abs(-y - x) + 1 = abs(x + y) + 1 (same as above)
        # 2 flips:
        #   Flip, increment, flip: 
        #     x -> -x (1), then -x -> -y (abs(-y - (-x)) = abs(x - y)), then -y -> y (1)
        #     Total: 2 + abs(x - y)
        #   But wait, this only works if we can go from -x to -y by incrementing, i.e., -y >= -x -> y <= x
        #   Which is true in our case (x > y)
        
        # So for x > y:
        #   Option 1: 2 + abs(x - y) = 2 + (x - y) [since x > y]
        #   Option 2: 1 + abs(x + y)
        #   Option 3: Also consider going to y directly by flipping twice in the middle?
        
        # Let's test with x=-10, y=-20:
        #   Option 1: 2 + (x - y) = 2 + (-10 - (-20)) = 2 + 10 = 12
        #   Option 2: 1 + abs(-10 + (-20)) = 1 + 30 = 31
        #   So min is 12 -> correct
        
        # Test x=10, y=-10:
        #   Option 1: 2 + (10 - (-10)) = 2 + 20 = 22
        #   Option 2: 1 + abs(10 + (-10)) = 1 + 0 = 1 -> correct
        
        # Test x=10, y=20: handled by first case (y >= x) -> 10
        
        # Test x=-10, y=20:
        #   y >= x is true (20 >= -10), so direct: 30
        #   But better: flip to 10 (1), increment to 20 (10) -> total 11
        #   Or: increment to 20 directly: 30
        #   Or: flip at end: go to -20 then flip: 30 + 1 = 31
        #   So need to consider 1 flip even when y >= x if x is negative
        
        # Revised approach: consider all cases regardless of sign
        # Option 1: 0 flips: abs(y - x)
        # Option 2: 1 flip: 1 + abs(y + x)
        # Option 3: 2 flips: 2 + abs(y - x) [but this is always worse than option 1]
        # Wait, option 3 is not just 2 + abs(y-x). For two flips:
        #   x -> -x -> y: cost = 1 + abs(y - (-x)) + 1 = 2 + abs(y + x)
        #   x -> -x -> -y -> y: cost = 1 + abs(-y - (-x)) + 1 = 2 + abs(x - y)
        # So two flips can be either 2 + abs(y + x) or 2 + abs(x - y)
        
        # Actually, the possible strategies are:
        # 1. No flip: abs(y - x)
        # 2. One flip: 1 + abs(y + x)
        # 3. Two flips: 
        #    a. Flip, increment to y: 1 + abs(y - (-x)) = 1 + abs(y + x) [same as 2]
        #    b. Increment to -y then flip: abs(-y - x) + 1 = abs(x + y) + 1 [same as 2]
        #    c. Flip, increment to some z, flip to y: 
        #        x -> -x (1), -x -> -y (abs(-y - (-x)) = abs(x - y)), -y -> y (1)
        #        Total: 2 + abs(x - y)
        
        #
    print(ans)
    return


if __name__ == "__main__":
    main()
