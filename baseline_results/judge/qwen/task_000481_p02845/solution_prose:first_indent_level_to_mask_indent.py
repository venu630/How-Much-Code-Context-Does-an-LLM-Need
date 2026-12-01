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


def main():

    inf = 10 ** 18
    mod = 10 ** 9 + 7

    n = ir()
    a = lr()
    dp = [[0, 0, 0] for i in range(n+1)]
    for i in range(n):
        now = a[i]
        if now == 0:
            dp[i+1] = [0, 0, 0]
        else:
            # For each color, the count of same color in front must be 'now'
            # So we need to track how many people before have same color
            # dp[i] = [count_red, count_blue, count_green] of people with same color as current person in front
            # But actually, we need to track for each color how many people before have that color
            # However, the dp approach here seems to be tracking the counts for each color position
            # Let's reinterpret: dp[i] = [c1, c2, c3] where c1 is count of red before position i, etc.
            # But the problem is we don't know which color each person has
            
            # Alternative interpretation: 
            # For person i, if they have color X, then exactly A_i people before them have color X.
            # So for each person, the number of people before with the same color is A_i.
            # This means that for color X, if k people have color X, then the A_i values for those people must be 0,1,2,...,k-1 in some order.
            
            # So we can count how many people have each A_i value, and for each count c, if c > 3, it's impossible (since only 3 colors)
            # Actually, for each distinct A_i value, the number of people with that A_i must be at most 3 (one per color).
            # And for a given A_i = x, there must be exactly x people before with same color, so the people with same A_i = x must be consecutive in the queue? Not necessarily.
            
            # Let's think differently:
            # For person i, let c be their color. Then the number of people j < i with color c is exactly A_i.
            # So if we process from front to back, for each color we can track how many people so far have that color.
            # When we see person i with A_i = x, then for their color c, the current count of c must be x.
            # So at position i, the number of people with color c so far (including i) will be x+1.
            
            # So we can maintain counts for each color: cnt_red, cnt_blue, cnt_green.
            # For person i, A_i must equal the count of their color so far (before adding them).
            # So possible colors for person i are those colors whose current count equals A_i.
            # Initially, counts are [0,0,0].
            
            # But the dp in the code is dp[i] = [x,y,z] - probably the counts of each color so far (before person i).
            # Then for person i, A_i must equal one of x,y,z (the count of their color before them).
            # And then we update the count for that color to x+1, y+1, or z+1.
            
            # However, the dp state is [x,y,z] for positions before i, and we need to track all possible states.
            # But N can be up to 100000, so we can't store all possible [x,y,z].
            
            # Let's look at the sample: 
            # Sample 1: [0,1,2,3,4,5]
            # Person 0: A_0=0 -> counts must be [0,0,0] -> any color, so counts become [1,0,0], [0,1,0], or [0,0,1]
            # Person 1: A_1=1 -> only possible if the color has count 1 before, so only the color used for person 0. So counts become [2,0,0] etc.
            # So only monochromatic sequences work -> 3 ways.
            
            # Sample 2: [0,0,0]
            # Person 0: A_0=0 -> any color, counts become [1,0,0], [0,1,0], or [0,0,1]
            # Person 1: A_1=0 -> must be a color with count 0 before, so 2 choices (the other two colors). Counts become [1,1,0], [1,0,1], [0,1,1]
            # Person 2: A_2=0 -> must be the remaining color (count 0), so 1 choice. Counts become [1,1,1]
            # Total: 3 * 2 * 1 = 6.
            
            # So the dp state should be the sorted counts of the three colors so far? Or just the multiset of counts?
            # Actually, since colors are indistinct in terms of labeling (we only care about counts), we can represent the state as a sorted tuple of counts.
            # But the code uses dp[i] = [x,y,z] - probably unsorted, but then in the ans calculation it checks x==y==z etc.
            
            # Looking at the ans calculation:
            # for i in range(n):
            #     x,y,z = dp[i]
            #     now = a[i]
            #     if x == now == y and y == now == z:  # all equal
            #         ans *= 3
            #     elif (x == now == y) or (y == now == z) or (z == now == x):  # two equal
            #         ans *= 2
            # This suggests that dp[i] is the counts of the three colors before person i, and they are stored in some order, but the ans calculation assumes they are sorted or something?
            
            # Actually, the dp[i] is probably the counts for the three colors, but the order matters for the transition.
            # Let's assume dp[i] = [c1, c2, c3] where c1, c2, c3 are the counts of color 1, 2, 3 before person i.
            # Then for person i, if they choose color 1, then c1 must equal a[i], and new state is [c1+1, c2, c3].
            # Similarly for color 2 and 3.
            # But we need to track all possible states, which is too many.
            
            # Alternative insight: 
            # The counts for each color are non-decreasing, and for person i, the count of their color before them is a[i].
            # So the count of that color after them is a[i]+1.
            # Also, the counts for different colors are independent, but constrained by the order.
            
            # Another approach: 
            # Let f[i] be the number of ways for the first i people.
            # But we need more state.
            
            # Known solution for this problem (from similar problems):
            # Count frequency of each A_i. For each value x, let cnt[x] = number of people with A_i = x.
            # Then, for the solution to exist, for each x, cnt[x] must be at most 3 (since only 3 colors).
            # Moreover, for x=0, cnt[0] can be 1,2,3.
            # For x>0, cnt[x] must equal cnt[x-1] (because to have a person with A_i=x, there must be x people before with same color, so the color must have been used x times before, meaning there must be cnt[x-1] people with A_i=x-1 for that color).
            # Actually, no: for a given color, the A_i values for people of that color must be 0,1,2,...,k-1 where k is the number of people of that color.
            # So the multiset of A_i values must be partitionable into up to 3 increasing sequences starting at 0.
            # This is equivalent to: for each x, the number of people with A_i = x is at most 3, and if x>0, then the number of people with A_i = x is at most the number of people with A_i = x-1.
            # But actually, it's: for each x, cnt[x] <= cnt[x-1] for x>0, and cnt[0] <= 3.
            # However, sample 2: [0,0,0] -> cnt[0]=3, which is <=3, and for x>0, cnt[x]=0, so it's ok.
            # Sample 1: [0,1,2,3,4,5] -> cnt[0]=1, cnt[1]=1, cnt[2]=1, ... cnt[5]=1. 
            #   Check: cnt[1]=1 <= cnt[0]=1, cnt[2]=1 <= cnt[1]=1, etc. -> valid.
            # Then the number of ways is: for each x, if cnt[x] > 0, then multiply by (3 - (number of colors that have been used up to x-1))? 
            # Actually, for x=0, we have cnt[0] choices (which colors to assign to the first occurrence of each color).
            # For x>0, for each person with A_i=x, they must be assigned to a color that has been used exactly x times so far. 
            # But the number of such colors is cnt[x] (because for each color,
    ans = 1
    for i in range(n):
        x,y,z = dp[i]
        now = a[i]
        if x == now and y == now and z == now:
            ans *= 3
        elif (x == now == y) or (y == now == z) or (z == now == x):
            ans *= 2
        ans %= mod
    print(ans)




    return

if __name__ == '__main__':
    main()
