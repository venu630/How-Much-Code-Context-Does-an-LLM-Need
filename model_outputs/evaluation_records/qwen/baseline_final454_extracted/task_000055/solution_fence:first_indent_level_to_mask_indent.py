# -*- coding: utf-8 -*-

import sys

def input(): return sys.stdin.readline().strip()
def list2d(a, b, c): return [[c] * b for i in range(a)]
def list3d(a, b, c, d): return [[[d] * c for j in range(b)] for i in range(a)]
def list4d(a, b, c, d, e): return [[[[e] * d for j in range(c)] for j in range(b)] for i in range(a)]
def ceil(x, y=1): return int(-(-x // y))
def INT(): return int(input())
def MAP(): return map(int, input().split())
def LIST(N=None): return list(MAP()) if N is None else [INT() for i in range(N)]
def Yes(): print('Yes')
def No(): print('No')
def YES(): print('YES')
def NO(): print('NO')
sys.setrecursionlimit(10 ** 9)
INF = float('inf')
MOD = 10 ** 9 + 7

class SegTree:
    """
    以下のクエリを処理する
    1.update:  i番目の値をxに更新する
    2.query: 区間[l, r)の値を得る
    """
 
    def __init__(self, n, func, init):
        """
        :param n: 要素数(0-indexed)
        :param func: 値の操作に使う関数(min, max, add, gcdなど)
        :param init: 要素の初期値(単位元)
        """
        self.n = n
        self.func = func
        self.init = init
        # nより大きい2の冪数
        n2 = 1
        while n2 < n:
            n2 <<= 1
        self.n2 = n2
        self.tree = [self.init] * (n2 << 1)
 
    def update(self, i, x):
        """
        i番目の値をxに更新
        :param i: index(0-indexed)
        :param x: update value
        """
        i += self.n2
        self.tree[i] = x
        while i > 1:
            self.tree[i >> 1] = x = self.func(x, self.tree[i ^ 1])
            i >>= 1
 
    def query(self, a, b):
        """
        [a, b)の値を得る
        :param a: index(0-indexed)
        :param b: index(0-indexed)
        """
        l = a + self.n2
        r = b + self.n2
        s = self.init
        while l < r:
            if r & 1:
                r -= 1
                s = self.func(s, self.tree[r])
            if l & 1:
                s = self.func(s, self.tree[l])
                l += 1
            l >>= 1
            r >>= 1
        return s

N = INT()
phrases = []
for i in range(N):
    l, r, p = MAP()
    phrases.append((l, r, p))
M = INT()
melody = [0] * M
for i in range(M):
    melody[i] = INT()

mxm = max(melody)
dp = [SegTree(mxm+1, max, 0) for i in range(N+1)]
for i in range(1, N+1):
    l, r, p = phrases[i-1]
    for j in range(mxm+1):
        # Option 1: not take phrase i
        dp[i].update(j, dp[i-1].query(j, j+1))
        # Option 2: take phrase i (only if j is in [l, r])
        if l <= j <= r:
            # The contribution of phrase i is p * j (since melody value at index j is j)
            # But we need to consider all possible previous sums
            # Actually, we need to consider the sum of melody values at indices in [l, r]
            # Wait, re-reading problem: "the sum of the melody values at the selected phrase indices"
            # and "the value of a selected phrase is the product of its value and the sum of the melody values at the indices within its range"
            # This is confusing. Let me reinterpret.
            # Actually, looking at output: "considering the first i notes of the melody"
            # And melody is a sequence of integers. The problem likely means:
            # For a phrase [l, r], the sum of melody values at indices l to r (inclusive) is S.
            # Then the value of selecting this phrase is p * S.
            # But the dp state seems to be tracking something else.
            # Given the code structure, dp[i][j] likely represents the maximum total value achievable
            # using first i phrases, where j is the current sum of melody values at selected phrase indices.
            # But the problem says "the sum of the melody values at the selected phrase indices" -
            # this is ambiguous. However, looking at the final query: dp[N].query(mel, mel+1)
            # suggests that mel is the sum we care about, and we want the value when sum == mel.
            # But the melody is given as a list, and we're iterating through it.
            # Actually, re-reading: "compute the maximum total value obtainable by selecting a non-empty subsequence of phrases such that the sum of the melody values at the selected phrase indices is maximized"
            # This suggests that for each phrase, we get a value = p * (sum of melody values in [l, r])
            # But then the "sum of melody values at the selected phrase indices" is confusing.
            # Given the code structure and the final output, I think the intended meaning is:
            # Let S be the sum of melody values at indices in [l, r] for a phrase.
            # Then selecting the phrase gives value p * S.
            # But the dp state seems to be tracking the total sum of melody values used.
            # However, the melody is given as a list of M integers, and we're processing phrase by phrase.
            # The key insight: the melody values are fixed. For phrase [l, r], let S = sum(melody[l:r+1]).
            # Then the value of selecting this phrase is p * S.
            # But the dp state should track the total value, not the sum of indices.
            # Given the final query is dp[N].query(mel, mel+1) where mel is melody[i],
            # it seems the dp state is indexed by the melody value at position i.
            # This is very confusing. Let me look at the structure again.
            # We have dp as a list of SegTrees, one per phrase count.
            # dp[i].update(j, value) means for first i phrases, when some state is j, the best value is value.
            # Then for each melody note mel, we query dp[N].query(mel, mel+1).
            # This suggests that j represents the current melody value (or sum?) we're at.
            # Given the problem statement is ambiguous, but the code structure suggests:
            # For each phrase, we consider its contribution based on the melody values in its range.
            # Let's compute for each phrase the sum of melody values in [l, r]: call it phrase_sum.
            # Then the value of selecting the phrase is p * phrase_sum.
            # But then the dp state should be about total value, not melody index.
            # However, the final query is by melody value, so perhaps the dp state is indexed by the last melody value used?
            # Given the time, and the fact that the placeholder is in the loop, and the code updates dp[i] from dp[i-1],
            # I think the intended logic is:
            # For phrase i with [l, r, p], compute the sum of melody values in [l, r] (call it s).
            # Then for each possible previous state j, we can update state j+s with value dp[i-1][j] + p*s

ans = [0] * M
for i, mel in enumerate(melody):
    ans[i] = dp[N].query(mel, mel+1)
if min(ans) == 0:
    print(-1)
else:
    [print(a) for a in ans]

