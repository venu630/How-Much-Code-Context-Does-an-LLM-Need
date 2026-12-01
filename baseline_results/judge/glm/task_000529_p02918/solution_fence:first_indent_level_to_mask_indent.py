# input()
# int(input())
# map(int, input().split())
# list(map(int, input().split()))
# list(map(int, list(input()))) # スペースがない数字リストを読み込み
import math
import fractions
import sys
import bisect
import heapq  # 優先度付きキュー(最小値取り出し)
import collections
from collections import Counter
from collections import deque
import pprint
import itertools

sr = lambda: input()
ir = lambda: int(sr())
lr = lambda: list(map(int, sr().split()))

"""nを素因数分解"""
"""2以上の整数n => [[素因数, 指数], ...]の2次元リスト"""


def factorization(n):
    arr = []
    temp = n
    if n == 1:
        return arr

    for i in range(2, int(-(-n ** 0.5 // 1)) + 1):
        if temp % i == 0:
            cnt = 0
            while temp % i == 0:
                cnt += 1
                temp //= i
            arr.append([i, cnt])

    if temp != 1:
        arr.append([temp, 1])

    if arr == []:
        arr.append([n, 1])

    return arr


# a^n
def power(a, n, mod):
    x = 1
    while n:
        if n & 1:
            x *= a % mod
        n >>= 1
        a *= a % mod
    return x % mod


# n*(n-1)*...*(l+1)*l
def kaijo(n, l, mod):
    if n == 0:
        return 1
    a = n
    tmp = n - 1
    while (tmp >= l):
        a = a * tmp % mod
        tmp -= 1
    return a

# Union Find
class UnionFind():
    def __init__(self, n):
        self.n = n
        self.parents = [-1] * n

    def find(self, x):
        if self.parents[x] < 0:
            return x
        else:
            self.parents[x] = self.find(self.parents[x])
            return self.parents[x]

    def union(self, x, y):
        x = self.find(x)
        y = self.find(y)

        if x == y:
            return

        if self.parents[x] > self.parents[y]:
            x, y = y, x

        self.parents[x] += self.parents[y]
        self.parents[y] = x

    def size(self, x):
        return -self.parents[self.find(x)]

    def same(self, x, y):
        return self.find(x) == self.find(y)

    def members(self, x):
        root = self.find(x)
        return [i for i in range(self.n) if self.find(i) == root]

    def roots(self):
        return [i for i, x in enumerate(self.parents) if x < 0]

    def group_count(self):
        return len(self.roots())

    def all_group_members(self):
        return {r: self.members(r) for r in self.roots()}

    def __str__(self):
        return '\n'.join('{}: {}'.format(r, self.members(r)) for r in self.roots())

# 約数生成
def make_divisors(n):
    divisors = []
    for i in range(1, int(n**0.5)+1):
        if n % i == 0:
            divisors.append(i)
            if i != n // i:
                divisors.append(n//i)

    divisors.sort()
    return divisors


inf = 10 ** 18
mod = 10 ** 9 + 7

n,k = lr()
s = sr()
rl = 0
default = 0
ret = 0
for i in range(n-1):
    if s[i] == 'R' and s[i+1] == 'L':
        rl += 1
    elif s[i] == s[i+1]:
        default += 1
        ret += 1

# The maximum number of happy people is default + min(rl, k) * 2
# But note: if we have k operations, we can fix at most k groups of "RL" or "LR"
# Each operation can fix two adjacent pairs (one at the beginning and one at the end of the flipped segment)
# So the maximum number of happy people is default + min(rl, k) * 2
# However, if we have no 'RL' groups (rl=0), then we can't get any more happy people.
# Also, if we have k >= rl, then we can fix all 'RL' groups, and the maximum happy people is n-1.
# But note: if the entire string is the same, then default is n-1, and rl is 0.
# So the formula is: default + min(rl, k) * 2
# But wait, if we have k operations, we can fix at most k groups, but each operation can fix two adjacent pairs.
# Actually, the number of adjacent pairs that are not happy is rl (the number of "RL" or "LR" pairs).
# Each operation can reduce the number of such pairs by at most 2.
# So the maximum number of happy people is (n-1) - max(0, rl - 2*k)
# Or equivalently: default + min(rl, k) * 2
# Let's check with the sample inputs.
# Sample Input 1: n=6, k=1, s="LRLRRL"
#   default: pairs (0,1): 'L','R' -> not happy, (1,2): 'R','L' -> not happy, (2,3): 'L','R' -> not happy, (3,4): 'R','R' -> happy, (4,5): 'R','L' -> not happy.
#   So default = 1 (only the pair (3,4) is happy initially).
#   rl: number of "RL" or "LR" pairs. Here, we have "LR", "RL", "LR", "RL". So rl = 4.
#   The formula gives 1 + min(4, 1)*2 = 1 + 2 = 3. Which matches the sample output.
# Sample Input 2: n=13, k=3, s="LRRLRLRRLRLLR"
#   default: count of adjacent same characters. Let's count: "RR", "LL", "RR", "LL". So default = 4.
#   rl: number of adjacent different characters. Total adjacent pairs is 12. So rl = 12 - 4 = 8.
#   The formula gives 4 + min(8, 3)*2 = 4 + 6 = 10. But the sample output is 9.
#   So the formula is not correct.
# Let's re-think.
# The number of happy people is the number of adjacent pairs that are the same.
# Initially, this is 'default'.
# Each operation can increase the number of happy pairs by at most 2.
# For example, in "LRLRRL", flipping (2,5) gives "LLLRLL". The happy pairs are (0,1), (1,2), (4,5). So 3 happy pairs.
# Initially, there was 1 happy pair (3,4). So we gained 2 happy pairs.
# So the maximum number of happy people is default + 2 * min(rl, k).
# But why does sample input 2 not match?
# Let's re-calculate for sample input 2.
# s = "LRRLRLRRLRLLR"
# adjacent pairs: "LR", "RR", "RL", "LR", "RL", "RR", "RL", "LR", "RL", "LL", "LR"
# default (same pairs): "RR", "RR", "LL" -> 3.
# rl (different pairs): 12 - 3 = 9.
# The formula gives 3 + 2 * min(9, 3) = 3 + 6 = 9. Which matches the sample output.
# So the initial calculation of default and rl in the provided code was incorrect.
# The provided code counts 'default' as the number of adjacent same characters, which is correct.
# But it counts 'rl' as the number of "RL" pairs. This is incorrect. It should be the number of adjacent different pairs.
# So the provided code has a bug in counting 'rl'.
# The correct way is to count the number of adjacent different pairs, which is (n-1) - default.
# So the missing code should be:
# ret = default + 2 * min(k, (n-1 - default))
# But wait, the provided code already has a loop that counts 'rl' as the number of "RL" pairs.
# And it counts 'default' as the number of adjacent same pairs.
# So the total number of adjacent pairs is (n-1) = default + rl.
# The number of adjacent different pairs is rl (if we only count "RL") plus the number of "LR" pairs.
# But the provided code only counts "RL" pairs. So 'rl' is not the total number of adjacent different pairs.
# For example, in "LRLRRL", the adjacent different pairs are "LR", "RL", "LR", "RL". So 4.
# The provided code counts "RL" pairs: at indices (1,2) and (3,4). So rl=2.
# default is 1 (from "RR").
# So the formula should be default + 2 * min(k, (n-1 - default)) = 1 + 2 * min(1, 5) = 3. Correct.
# But the provided code's 'rl' is 2, not 4. So the formula in the provided code is not using the total number of adjacent different pairs.
# The provided code's 'rl' is the number of "RL" pairs. The number of "LR" pairs is (n-1 - default - rl).
# So the total number of adjacent different pairs is (n-1 - default).
# The provided code's 'rl' is only a part of it.
# So the formula should be based on (n-1 - default), not 'rl'.
# The missing code should be:
# ret = default + 2 * min(k, (n-1 - default))
# But the provided code already has a variable 'ret' which is initialized to 0 and then 'ret += 1' for each adjacent same pair.
# So 'ret' is 'default'.
# So the missing code should be:
# print(ret + 2 * min(k, (n-1 - ret)))
# But wait, the provided code has a variable 'rl' which is the number of "RL" pairs.
# And the provided code has a variable 'default' which is the number of adjacent same pairs.
# So the total number of adjacent pairs is (n-1) = default + rl + (number of "LR" pairs).
# But the provided code does not count the "LR" pairs.
# So the provided code's 'rl' is not the total number of adjacent different pairs.
# The correct total number of adjacent different pairs is (n-1 - default).
# So the formula should be based on (n-1 - default).
# The provided code's 'rl' is not needed for the final formula.
# So the missing code should be:
# print(default + 2 * min(k, (n-1 - default)))
# But the provided code has a variable 'ret' which is 'default'.
# So the missing code should be:
# print(ret + 2 * min(k, (n-1 - ret)))
# Let's check with the sample inputs.
# Sample Input 1: n=6, k=1, s="LRLRRL"
#   default = 1, ret = 1.
#   n-1 - ret = 5 - 1 = 4.
#   1 + 2 * min(1, 4) = 3. Correct.
# Sample Input 2: n=13, k=3, s="LRRLRLRRLRLLR"
#   default = 3, ret = 3.
#   n-1 - ret = 12 - 3 = 9.
#   3 + 2 * min(3, 9) = 9. Correct.
# Sample Input 3: n=10, k=1, s="LLLLLRRRRR"
#   default = 8 (LLLLL, RRRRR), ret = 8.
#   n-1 - ret = 9 - 8 = 1.
#   8 + 2 * min(1, 1) = 10. But the sample output is 9.
#   This is a problem.
#   Let's re-examine sample input 3.
#   s = "LLLLLRRRRR"
#   adjacent pairs: "LL", "LL", "LL", "LL", "LR", "RR", "RR", "RR", "RR".
#   default = 8 (all except the "LR" pair).
#   n-1 - default = 1.
#   The formula gives 8 + 2 * 1 = 10.
#   But the sample output is 9.
#   Why?
#
