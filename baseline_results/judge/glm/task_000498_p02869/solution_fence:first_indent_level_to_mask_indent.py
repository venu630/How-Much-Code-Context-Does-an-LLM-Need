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
# Check if the total sum of the first 2N numbers (K to K+2N-1) is less than the sum of the last N numbers (K+2N to K+3N-1)
# This is a necessary condition for the partition to be possible.
if sum(range(K, K+2*N)) < sum(range(K+2*N, K+3*N)):
    # If the condition is met, we can construct the triples.
    # The strategy is to pair the smallest available 'a' and 'b' with the smallest available 'c' that satisfies a + b <= c.
    # We use two pointers: one for the 'a' and 'b' numbers (from the start) and one for the 'c' numbers (from the end).
    # This greedy approach ensures that we use the smallest possible 'c' for each pair, leaving larger 'c's for pairs
    # with larger 'a' and 'b' sums, which is necessary to satisfy the condition.
    a_ptr = 0
    b_ptr = 2*N - 1
    c_ptr = N - 1
    ans = []
    # We need to form N triples.
    for _ in range(N):
        # Select the smallest available 'a' (K + a_ptr) and the largest available 'b' (K + 2*N - 1 - b_ptr).
        # This combination (a + b) is the smallest possible sum for a pair from the first 2N numbers.
        a = K + a_ptr
        b = K + 2*N - 1 - b_ptr
        # Select the smallest available 'c' (K + 2*N + c_ptr) that is large enough.
        # Since the numbers are sorted, the smallest available 'c' is at the beginning of the last N numbers.
        c = K + 2*N + c_ptr
        # The condition a + b <= c must hold.
        # Given our selection of a and b, and the initial sum check, this condition will be satisfied.
        ans.append(f"{a} {b} {c}")
        # Move the pointers to the next available numbers.
        a_ptr += 1
        b_ptr -= 1
        c_ptr -= 1
    # Join the list of formatted strings into a single string with newlines.
    ans = "\n".join(ans)
else:
    # If the initial condition is not met, it's impossible to form the triples.
    ans = -1
if ans == -1:
    print(ans)
