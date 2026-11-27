from collections import defaultdict, deque, Counter
from heapq import heappush, heappop, heapify
import math
import bisect
import random
from itertools import permutations, accumulate, combinations, product
import sys
import string
from bisect import bisect_left, bisect_right
from math import factorial, ceil, floor
from operator import mul
from functools import reduce
from pprint import pprint
sys.setrecursionlimit(2147483647)


INF = float('inf')
def LI(): return list(map(int, sys.stdin.readline().split()))
def I(): return int(sys.stdin.readline())
def LS(): return sys.stdin.readline().split()
def S(): return sys.stdin.readline().strip()
def IR(n): return [I() for i in range(n)]
def LIR(n): return [LI() for i in range(n)]
def SR(n): return [S() for i in range(n)]
def LSR(n): return [LS() for i in range(n)]
def SRL(n): return [list(S()) for i in range(n)]
def MSRL(n): return [[int(j) for j in list(S())] for i in range(n)]
mod = 1000000007



from collections import defaultdict, deque, Counter
from heapq import heappush, heappop, heapify
import math
import bisect
import random
from itertools import permutations, accumulate, combinations, product
import sys
import string
from bisect import bisect_left, bisect_right
from math import factorial, ceil, floor
from operator import mul
from functools import reduce


INF = float('inf')
def LI(): return list(map(int, sys.stdin.readline().split()))
def I(): return int(sys.stdin.readline())
def LS(): return sys.stdin.readline().split()
def S(): return sys.stdin.readline().strip()
def IR(n): return [I() for i in range(n)]
def LIR(n): return [LI() for i in range(n)]
def SR(n): return [S() for i in range(n)]
def LSR(n): return [LS() for i in range(n)]
def SRL(n): return [list(S()) for i in range(n)]
def MSRL(n): return [[int(j) for j in list(S())] for i in range(n)]
mod = 1000000007


n, mod = LI()

def mod_combination(n, r, mod=mod):
    if r > n:
        return 0
    fact = 1
    for i in range(n - r + 1, n + 1):
        fact = fact * i % mod
    divisor = 1
    for j in range(1, r + 1):
        divisor = divisor * j % mod
    return fact * pow(divisor, mod - 2, mod) % mod



sterling_number = [[0] * (n + 2) for _ in range(n + 2)]
for i in range(1, n + 2):
    sterling_number[i][1] = 1
# n個の区別できるものをk個の(n個以下)の区別不可能なグループに分けることに(i, j)が対応
# n >= k
for i in range(1, n + 2):
    for j in range(2, i + 1):
        sterling_number[i][j] = (j * sterling_number[i - 1][j] % mod + sterling_number[i - 1][j - 1]) % mod




factorial_list = [1] * (n + 1)
fact = 1
for i in range(1, n + 1):
    fact = fact * i % mod
    factorial_list[i] = fact




n_combination_list = [1] * (n + 1)
for i in range(1, n + 1):
    n_combination_list[i] = factorial_list[n] * pow(factorial_list[n - i], mod - 2, mod) % mod * pow(factorial_list[i], mod - 2, mod) % mod



ans = pow(2, pow(2, n, mod), mod)


n, mod = LI()

def mod_combination(n, r, mod=mod):
    if r < 0 or r > n:
        return 0
    numerator = 1
    for i in range(n - r + 1, n + 1):
        numerator = numerator * i % mod
    denominator = 1
    for j in range(1, r + 1):
        denominator = denominator * j % mod
    return numerator * pow(denominator, mod - 2, mod) % mod

# Precompute factorial, inverse factorial up to n
fact = [1] * (n + 1)
inv_fact = [1] * (n + 1)
for i in range(1, n + 1):
    fact[i] = fact[i-1] * i % mod
inv_fact[n] = pow(fact[n], mod - 2, mod)
for i in range(n - 1, -1, -1):
    inv_fact[i] = inv_fact[i + 1] * (i + 1) % mod

def stirling_second(n, k):
    res = 0
    for i in range(k + 1):
        term = mod_combination(k, i) * pow(i, n, mod) % mod
        if (k - i) % 2 == 0:
            res = (res + term) % mod
        else:
            res = (res - term) % mod
    res = res * inv_fact[k] % mod
    return res

ans = 0
for k in range(2, n + 1):
    term = mod_combination(n, k) * stirling_second(n, k) % mod
    term = term * pow(2, pow(2, n - k, mod), mod) % mod
    ans = (ans + term) % mod

print(ans)



print(ans)
