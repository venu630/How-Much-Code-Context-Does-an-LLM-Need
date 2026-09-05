import sys

sys.setrecursionlimit(10 ** 7)
input = sys.stdin.readline
f_inf = float('inf')
mod = 998244353


class SegTree:
    """
    init(init_val, ide_ele): 配列init_valで初期化 O(N)
    update(k, x): k番目の値をxに更新 O(N)
    query(l, r): 区間[l, r)をsegfuncしたものを返す O(logN)
    """

    def __init__(self, init_val, segfunc, ide_ele):
        """
        init_val: 配列の初期値
        segfunc: 区間にしたい操作
        ide_ele: 単位元
        n: 要素数
        num: n以上の最小の2のべき乗
        tree: セグメント木(1-index)
        """
        n = len(init_val)
        self.segfunc = segfunc
        self.ide_ele = ide_ele
        self.num = 1 << (n - 1).bit_length()
        self.tree = [ide_ele] * 2 * self.num
        # 配列の値を葉にセット
        for i in range(n):
            self.tree[self.num + i] = init_val[i]
        # 構築していく
        for i in range(self.num - 1, 0, -1):
            self.tree[i] = self.segfunc(self.tree[2 * i], self.tree[2 * i + 1])

    def update(self, k, x):
        """
        k番目の値をxに更新
        k: index(0-index)
        x: update value
        """
        k += self.num
        self.tree[k] = x
        while k > 1:
            self.tree[k >> 1] = self.segfunc(self.tree[k], self.tree[k ^ 1])
            k >>= 1

    def query(self, left, right):
        """
        [left, right)のsegfuncしたものを得る
        left: index(0-index)
        right: index(0-index)
        """
        res = self.ide_ele
        left += self.num
        right += self.num
        while left < right:
            if left & 1:
                res = self.segfunc(res, self.tree[left])
                left += 1
            if right & 1:
                res = self.segfunc(res, self.tree[right - 1])
            left >>= 1
            right >>= 1
        return res


def resolve():
    """ 愚直解 """
    dp = [[0] * (s + 1) for _ in range(n + 1)]
    dp[0][0] = 1
    for i in range(1, n + 1):
        a = A[i - 1]
        for prev in range(i):
            for j in range(s + 1):
                dp[i][j] += dp[prev][j]
                if a + j > s:
                    continue
                dp[i][a + j] += dp[prev][j]
                dp[i][a + j] %= mod
    print(dp)
    res = 0
    for i in range(1, n + 1):
        res += dp[i][-1]
        res %= mod
    print(res)


def resolve2():
    """ DP + セグ木 """
    dp = [[0] * (s + 1) for _ in range(n + 1)]
    dp[0][0] = 1
    cnt_num = [SegTree([0] * n, lambda x, y: x + y, 0) for _ in range(s + 1)]
    cnt_num[0].update(0, 1)
    for i in range(1, n + 1):
        a = A[i - 1]
        # dp[i][j] = number of ways to get sum j using first i elements
        # We can either skip the current element or take it
        # Using segment tree to optimize the transition
        for j in range(s + 1):
            # dp[i][j] = dp[i-1][j] + (sum of dp[k][j-a] for k < i where we can append a)
            # But the current implementation uses cnt_num which stores dp values per sum
            # cnt_num[sum].query(0, i) gives sum of dp[k][sum] for k in [0, i)
            # So dp[i][j] = cnt_num[j].query(0, i) + (cnt_num[j-a].query(0, i) if j >= a else 0)
            # Actually, looking at the pattern, it seems cnt_num[sum] stores dp values for each position
            # Let's reinterpret: cnt_num[sum].update(i-1, dp[i][sum]) after computing dp[i][sum]
            # So for position i, we compute dp[i][j] using cnt_num[j] and cnt_num[j-a]
            dp[i][j] = cnt_num[j].query(0, i)
            if j >= a:
                dp[i][j] = (dp[i][j] + cnt_num[j - a].query(0, i)) % mod
            # Update cnt_num[j] at position i with dp[i][j]
            cnt_num[j].update(i, dp[i][j])

    res = 0
    for i in range(1, n + 1):
        res += dp[i][-1]
        res %= mod
    print(res)


if __name__ == '__main__':
    n, s = map(int, input().split())
    A = list(map(int, input().split()))
    resolve2()
