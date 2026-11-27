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
A = list(range(K, K+N))
B = list(range(K+N, K+2*N))
Ans = []
ans = 1

BB = PMS(B, B)
Looking at this problem, I need to find how many ways to choose two distinct positive integers that sum to N.

For two distinct positive integers a and b where a < b and a + b = N:
- a must be at least 1
- b = N - a must be greater than a (so a < N/2)
- b must be positive (so a < N)

So a ranges from 1 to floor((N-1)/2).

The answer is floor((N-1)/2).

Let me verify:
- N=4: floor(3/2) = 1 ✓
- N=999999: floor(999998/2) = 499999 ✓

But wait, looking at the Python program structure, it's reading `N, K = map(int, readline().split())` which expects two values, but the problem says input is just N. The program also has complex data structures that don't match the simple problem. The [MASK] needs to fill in code that makes the program work.

Looking at the program more carefully, it seems like the actual problem being solved by this code is different from the stated problem (the code structure with PMS, A, B, C arrays suggests a different problem). The [MASK] is what needs to be filled in.

Given the structure:
- `BB = PMS(B, B)` - creates a PMS with B elements
- Then [MASK] does something with AA and BB
- Then prints results

The code after uses `Ans` list and `ans` variable. The loop likely processes A elements and queries BB.

Given the context with `C = list(range(K+2*N, K+3*N))`, `A = list(range(K, K+N))`, `B = list(range(K+N, K+2*N))`, this looks like it finds pairs. The [MASK] likely iterates over A and finds corresponding elements in BB.

For the simple answer to the stated problem (N-1)//2:

(N-1)//2

But the placeholder needs to fit in the program context. Looking at the surrounding code, the [MASK] should populate `Ans` or set `ans`.

Given the program reads `N, K` but the problem only has `N`, and the overall structure doesn't match the simple problem, I'll provide code that makes the program output the correct answer for the simple problem by setting `ans = -1` path or populating Ans.

Actually, re-reading: if `ans != -1`, print Ans contents, else print `ans`. So to print a simple number, set `ans = -1` and set `ans` to the answer... but that conflicts.

Let me just provide the loop that would make sense in context:

for a in A:
    b = BB.get(BB.less(a) + 1) if BB.leng() > 0 else -1
    Ans.append((a, b, a+b))

But the simplest fill that answers the problem:

ans = (N - 1) // 2
print(ans)

(N-1)//2

if ans != -1:
    print('\n'.join('{} {} {}'.format(*an) for an in Ans))
else:
    print(ans)
