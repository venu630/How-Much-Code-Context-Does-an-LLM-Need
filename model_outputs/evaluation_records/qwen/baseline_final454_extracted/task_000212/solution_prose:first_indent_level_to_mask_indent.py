import sys
readline = sys.stdin.readline
from itertools import accumulate
from collections import Counter
from bisect import bisect as br, bisect_left as bl
class PMS:
    #1-indexed
    def __init__(self, A, B, issum = False):
        #Aに初期状態の要素をすべて入れる,Bは値域のリスト
        self.X, self.comp = self.compress(B)
        self.size = len(self.X)
        self.tree = [0] * (self.size + 1)
        self.p = 2**(self.size.bit_length() - 1)
        self.dep = self.size.bit_length()
        
        CA = Counter(A)
        S = [0] + list(accumulate([CA[self.X[i]] for i in range(self.size)]))
        for i in range(1, 1+self.size):
            self.tree[i] = S[i] - S[i - (i&-i)]
        if issum:
            self.sumtree = [0] * (self.size + 1)
            Ssum = [0] + list(accumulate([CA[self.X[i]]*self.X[i] for i in range(self.size)]))
            for i in range(1, 1+self.size):
                self.sumtree[i] = Ssum[i] - Ssum[i - (i&-i)]
    
    def compress(self, L):
        #座圧
        L2 = list(set(L))
        L2.sort()
        C = {v : k for k, v in enumerate(L2, 1)}
        # 1-indexed
        return L2, C
    
    def leng(self):
        #今入っている個数を取得
        return self.count(self.X[-1])
    
    def count(self, v):
        #v(Bの元)以下の個数を取得
        i = self.comp[v]
        s = 0
        while i > 0:
            s += self.tree[i]
            i -= i & -i
        return s
    
    def less(self, v):
        #v(Bの元である必要はない)未満の個数を取得
        i = bl(self.X, v)
        s = 0
        while i > 0:
            s += self.tree[i]
            i -= i & -i
        return s
    
    def leq(self, v):
        #v(Bの元である必要はない)以下の個数を取得
        i = br(self.X, v)
        s = 0
        while i > 0:
            s += self.tree[i]
            i -= i & -i
        return s
 
    def add(self, v, x):
        #vをx個入れる,負のxで取り出す,iの個数以上取り出すとエラーを出さずにバグる
        i = self.comp[v]
        while i <= self.size:
            self.tree[i] += x
            i += i & -i

    def get(self, i):
        # i番目の値を取得
        if i <= 0:
            return -1
        s = 0
        k = self.p
        for _ in range(self.dep):
            if s + k <= self.size and self.tree[s+k] < i:
                s += k
                i -= self.tree[s]
            k //= 2
        return self.X[s]
    
    def gets(self, v):
        #累積和がv以下となる最大のindexを返す
        v1 = v
        s = 0
        k = self.p
        for _ in range(self.dep):
            if s + k <= self.size and self.sumtree[s+k] < v:
                s += k
                v -= self.sumtree[s]
            k //= 2
        if s == self.size:
            return self.leng()
        return self.count(self.X[s]) + (v1 - self.countsum(self.X[s]))//self.X[s]
    
    def addsum(self, i, x):
        #sumを扱いたいときにaddの代わりに使う
        self.add(i, x)
        x *= i
        i = self.comp[i]
        while i <= self.size:
            self.sumtree[i] += x
            i += i & -i
    
    def countsum(self, v):
        #v(Bの元)以下のsumを取得
        i = self.comp[v]
        s = 0
        while i > 0:
            s += self.sumtree[i]
            i -= i & -i
        return s
    
    def getsum(self, i):
        #i番目までのsumを取得
        x = self.get(i)
        return self.countsum(x) - x*(self.count(x) - i)


N, K = map(int, readline().split())
C = list(range(K+2*N, K+3*N))
Ans = []

abl = list(range(K, K+2*N))
AB = PMS(abl, abl)

ans = -1
if N == 1:
    if K >= 1:
        print(-1)
    else:
        print(1, K+1)
else:
    # Check if it's possible
    # We need to pick N numbers from [1, 2N] and N numbers from [K+1, K+2N]
    # such that the combined sequence is strictly increasing.
    # The smallest possible sequence would be: [1, 2, ..., N] + [K+N+1, K+N+2, ..., K+2N]
    # But we need to ensure that the largest from first part < smallest from second part
    # So: N < K+N+1 => K > -1, which is always true since K is integer (but we need strict inequality)
    # Actually: max(first part) < min(second part) => N < K+N+1 => K > -1
    # But we also need to be able to interleave optimally for lexicographically smallest
    
    # More precise condition: We need at least N numbers in [1, 2N] and N numbers in [K+1, K+2N]
    # The critical constraint is that the i-th smallest number from first set must be < (i+1)-th smallest from second set
    # Actually, the necessary and sufficient condition is: for all i from 1 to N, i <= 2N and K+i+N >= i+N (trivial)
    # The real constraint is that the largest possible N numbers from [1,2N] must be < the smallest possible N numbers from [K+1,K+2N] when interleaved optimally
    
    # Better approach: We need to select N numbers a1 < a2 < ... < aN from [1,2N] and N numbers b1 < b2 < ... < bN from [K+1,K+2N]
    # such that a1 < b1 < a2 < b2 < ... < aN < bN (or some interleaving, but for lex smallest we want smallest possible first element, etc.)
    
    # Actually, the necessary condition is: for each i, the i-th smallest element from first set must be < the i-th smallest element from second set
    # So: a_i < b_i for all i
    # Since a_i >= i and b_i <= K+2N - (N-i) = K+N+i
    # We need i <= a_i < b_i <= K+N+i
    # So we need i < K+N+i => K > 0, but that's not sufficient
    
    # More precisely: the minimal possible a_i is i, and the maximal possible b_i is K+2N - (N-i) = K+N+i
    # So we need i < K+N+i => K > 0, but actually we need a_i < b_i, and the tightest constraint is when a_i is as large as possible and b_i as small as possible
    
    # The minimal b_i is K+i, and the maximal a_i is 2N - (N-i) = N+i
    # So we need N+i < K+i => N < K
    # Therefore, necessary condition is K > N
    
    # Let's verify with small cases:
    # N=2, K=3: first set [1,2,3,4], second set [4,5,6,7] -> need 2 numbers from each, strictly increasing
    # Possible: [1,4,2,5] no, must be strictly increasing overall: [1,2,4,5] but 4 is in both sets? No, sets are disjoint if K>=1
    # Actually sets: {1,2,3,4} and {4,5,6,7} overlap at 4 when K=3, N=2 -> K=3, N=2, K>=N but not K>N
    # So if K <= N, the sets overlap, but we need distinct integers overall, so we need the two sets to be disjoint? 
    # The problem says "exactly N distinct integers from the set {1,2,...,2N} and N distinct integers from the set {K+1,...,K+2N}"
    # So the entire sequence must have 2N distinct integers, meaning the two sets must be disjoint, so {1,...,2N} ∩ {K+1,...,K+2N} = ∅
    # This happens when K+1 > 2N => K >= 2N
    
    # Wait, let's re-read: "consist of exactly N distinct integers from the set {1,2,...,2N} and N distinct integers from the set {
if ans == -1:
    print(ans)
