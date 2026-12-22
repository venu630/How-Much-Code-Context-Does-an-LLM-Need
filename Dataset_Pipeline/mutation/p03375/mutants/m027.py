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


for l in range(1, n + 1):
    ret = 0
    for k in range(0, l + 1):
        cumsum = (sterling_number[l][k] + (k + 1) * sterling_number[l][k + 1] % mod) % mod
        cumsum = (cumsum + pow(pow(2, n - l, mod), k, mod)) % mod
        cumsum = cumsum * pow(2, pow(2, n - l, mod), mod) % mod
        ret = (ret + cumsum) % mod
    ret = ret * n_combination_list[l] % mod
    if l % 2:
        ret *= -1
    ans = (ans + ret) % mod



print(ans)