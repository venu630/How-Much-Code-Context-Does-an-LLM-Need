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
for i in range(N):
    # Find the smallest available a
    a = AB.get(1)
    # Remove a from AB
    AB.add(a, -1)
    
    # Find the smallest available b such that a + b <= some c
    # We need to find b such that there exists c in C with a + b <= c
    # Since C is sorted, we can find the smallest c that is >= a + b
    # But we want to maximize flexibility, so we try to pair smallest a with largest possible c
    # Strategy: for each triple, take the largest c available, then find smallest a and b such that a + b <= c
    
    # Actually, let's use a greedy approach:
    # Sort the entire range: [K, K+3N-1]
    # For each triple, we want to pick two small numbers and one large number such that sum of two small <= large
    # Optimal strategy: 
    #   - Take the largest available number as c
    #   - Then take the smallest available number as a
    #   - Then take the next smallest available number as b
    #   - Check if a + b <= c
    
    # But the code structure suggests using the PMS structure for the first 2N numbers (a and b candidates)
    # and C is the last N numbers (c candidates)
    
    # Let's try: for triple i, use c = C[-1] (largest available c)
    # Then we need two numbers from abl (which are K to K+2N-1) such that a + b <= c
    # To maximize chance of success, we want a and b as small as possible, but we need to be careful
    # Actually, the known solution for this problem is:
    #   - If K > N, impossible (because the smallest 2N numbers are K to K+2N-1, largest N are K+2N to K+3N-1)
    #     For the triple with largest c = K+3N-1, we need a+b <= K+3N-1
    #     But the two largest possible a,b from the first 2N numbers are K+2N-2 and K+2N-1, sum = 2K+4N-3
    #     We need 2K+4N-3 <= K+3N-1 => K <= -N+2, which fails for K>=1, N>=1
    #   - Actually, the known condition is: possible iff K <= N
    
    # Let me check the samples:
    # Sample 1: N=1, K=1 -> possible (1,2,3)
    # Sample 2: N=3, K=3 -> impossible (output -1)
    # Indeed, for N=3, K=3: numbers are 3,4,5,6,7,8,9,10,11
    #   c candidates: 9,10,11
    #   For c=11, need a+b<=11 from {3,4,5,6,7,8}
    #     smallest two: 3+4=7<=11 -> ok
    #   For c=10, need a+b<=10 from remaining {5,6,7,8}: 5+6=11>10 -> fail
    #   Try different pairing: 
    #     c=11: 3+5=8<=11 -> ok, remaining {4,6,7,8}
    #     c=10: 4+6=10<=10 -> ok, remaining {7,8}
    #     c=9: 7+8=15>9 -> fail
    #   Try: c=11: 3+8=11<=11 -> ok, remaining {4,5,6,7}
    #     c=10: 4+6=10<=10 -> ok, remaining {5,7}
    #     c=9: 5+7=12>9 -> fail
    #   Try: c=11: 4+7=11<=11 -> ok, remaining {3,5,6,8}
    #     c=10: 3+7? 7 is used. 3+6=9<=10 -> ok, remaining {5,8}
    #     c=9: 5+8=13>9 -> fail
    #   So indeed impossible.
    
    # Known solution: possible iff K <= N
    # Construction: 
    #   For i in 0..N-1:
    #       a_i = K + i
    #       b_i = K + N - 1 - i
    #       c_i = K + 2*N + i
    #   Check: a_i + b_i = (K+i) + (K+N-1-i) = 2K + N - 1
    #          c_i = K + 2N + i
    #   Need 2K + N - 1 <= K + 2N + i  => K <= N + 1 + i
    #   Since i >= 0, need K <= N+1, but sample N=3,K=3: 3<=4, but it's impossible.
    #   Actually, for i=0: need 2K+N-1 <= K+2N => K <= N+1
    #   For i=N-1: need 2K+N-1 <= K+3N-1 => K <= 2N
    #   But sample N=3,K=3: 2*3+3-1=8, c_0=3+6+0=9 -> 8<=9 ok, but c_1=10, a1+b1= (3+1)+(3+2-1-1)=4+3=7<=10 ok, 
    #   c_2=11, a2+b2=(3+2)+(3+2-1-2)=5+2=7<=11 ok -> but wait, let's list:
    #       i=0: a=3, b=3+3-1-0=5, c=3+6+0=9 -> 3+5=8<=9
    #       i=1: a=4, b=3+3-1-1=4, c=10 -> 4+4=8<=10
    #       i=2: a=5, b=3+3-1-2=3, c=11 -> 5+3=8<=11
    #   But numbers: a:3,4,5; b:5,4,3 -> duplicates! Not allowed.
    
    # Correct construction (from known problems like this):
    #   We need to pair the smallest N numbers with the largest N numbers in a way that a_i + b_i <= c_i
    #   Standard approach: 
    #       c_i = K + 2*N + i  for i in 0..N-1 (largest N numbers)
    #       a_i = K + i
    #       b_i = K + 2*N - 1 - i
    #   Check: a_i + b_i = (K+i) + (K+2N-1-i) = 2K + 2N - 1
    #          c_i = K + 2N + i
    #   Need 2K + 2N - 1 <= K + 2N + i  => K <= i + 1
    #   For i=0: K<=1, for i=1: K<=2, ..., for i=N-1: K<=N
    #   So the condition is K <= N (since the strictest is i=0: K<=1? But sample N=1,K=1 works, N=2,K=2 should work)
    #   Let's test N=2, K=2:
    #       Numbers: 2,3,4,5,6,7
    #       c0=6, a0=2, b0=2+4-1-0=5 -> 2+5=7>6 -> fail.
    #
    # Another known construction (from ABC problems):
    #   Sort the list: [K, K+1, ..., K+3N-1]
    #   For i in 0..N-1:
    #       a_i = K + i
    #       b_i = K + N + i
    #       c_i = K + 2*N + i
    #   Then a_i + b_i = 2K + 2N + 2i - 1? Wait: 
    #       a_i = K+i, b_i = K+N+i, so sum = 2K + N + 2i
    #       c_i = K+2N+i
    #   Need 2K + N + 2i <= K + 2N + i  => K + i <= N
    #   For i=0: K<=N, for i=N-1: K+N-1<=N => K
if ans == -1:
    print(ans)
