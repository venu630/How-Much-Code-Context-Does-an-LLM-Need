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
    for i in range(N):
        a = A[i]
        # Find the number of elements in B that are greater than a
        # Since B is sorted, we can use bisect to find the first element >= a
        # Then the count of elements > a is total elements - index
        # But note: B is [K+N, K+N+1, ..., K+2*N-1]
        # We want b such that a + b = some value, but the problem is different.
        # The original problem is: count pairs (a, b) with a in A, b in B, a != b, and a+b = some value.
        # This code seems to be solving a different problem. Let's re-read the problem.

        # The problem is: How many ways are there to choose two distinct positive integers totaling N?
        # This is a simple combinatorial problem.
        # Let the two numbers be x and y, with x < y.
        # Then x + y = N, and x < y implies x < N/2.
        # x can be any integer from 1 to floor((N-1)/2).
        # So the answer is floor((N-1)/2).

        # The provided code is for a different problem, likely a complex one involving Fenwick trees.
        # The placeholder is in a loop that processes A, B, and C.
        # The problem statement at the top is a red herring for the code below.
        # The code below is for a problem like: given three arrays A, B, C of size N,
        # find all triples (a, b, c) such that a + b = c, with a from A, b from B, c from C.
        # The placeholder is where the main logic for this problem would go.

        # Let's analyze the variables:
        # A = [K, K+1, ..., K+N-1]
        # B = [K+N, K+N+1, ..., K+2*N-1]
        # C = [K+2*N, K+2*N+1, ..., K+3*N-1]
        # We need to find a in A, b in B, c in C such that a + b = c.
        # This implies K + i + (K + N + j) = K + 2*N + k
        # => 2K + N + i + j = K + 2*N + k
        # => K + i + j = N + k
        # => i + j = N + k - K
        # This seems too complex. Let's look at the sample inputs.
        # The sample input is just N. The code reads N and K.
        # The problem statement says "Input is given from Standard Input in the following format: N".
        # The code reads "N, K = map(int, readline().split())". This is a mismatch.
        # The problem is likely misstated. The code is for a different problem.

        # Let's assume the problem is the one the code is trying to solve.
        # Problem: Given A, B, C, find all (a, b, c) such that a + b = c.
        # A, B, C are sorted lists of integers.
        # We can use a Fenwick tree (Binary Indexed Tree) to count frequencies.
        # The idea is to iterate through C, and for each c, count the number of pairs (a, b) such that a + b = c.
        # We can iterate through A, and for each a, the required b is c - a.
        # We need to count how many times (c - a) appears in B.
        # The PMS class is a Fenwick tree for frequency counting and prefix sums.

        # The placeholder is inside a loop for i in range(N).
        # It seems to be processing elements of A.
        # Let's look at the BB object. It's a PMS instance for array B.
        # The goal is to find, for a given a in A, how many b in B satisfy b = c - a for some c in C.
        # But c is not defined here. The loop is over A.

        # Let's reconsider the structure.
        # The code initializes A, B, C.
        # It initializes a Fenwick tree BB for B.
        # It then loops through A.
        # The placeholder is inside this loop.
        # The goal is to find pairs (a, b) such that a + b is in C.
        # For a given a, we need to count the number of b in B such that (a + b) is in C.
        # This is equivalent to counting the number of b in B such that b is in (C - a).
        # (C - a) is the set {c - a | c in C}.

        # The PMS class has methods like `less(v)` which counts elements < v.
        # We can use this to count elements in a range.
        # For a given a, let L = min(C) - a and R = max(C) - a.
        # The number of valid b's is the count of b in B such that L <= b <= R.
        # This can be computed as `BB.leq(R) - BB.less(L)`.

        # However, C is a list of consecutive integers: [K+2*N, ..., K+3*N-1].
        # So C - a is [K+2*N - a, ..., K+3*N-1 - a].
        # The number of elements in B that fall in this range is what we need.

        # Let's try to implement this.
        # For a given a = A[i] = K + i.
        # The range for b is [K+2*N - (K+i), K+3*N-1 - (K+i)] = [2*N - i, 2*N + N - 1 - i] = [2*N - i, 3*N - i - 1].
        # We need to count the number of elements in B that are in this range.
        # B is [K+N, K+N+1, ..., K+2*N-1].
        # So we need to count b in B such that 2*N - i <= b <= 3*N - i - 1.

        # Let's check the bounds.
        # Lower bound: 2*N - i. Since i is in [0, N-1], the lower bound is in [N+1, 2*N].
        # Upper bound: 3*N - i - 1. This is in [2*N, 3*N-1].
        # B is [K+N, ..., K+2*N-1]. The values of K are not specified, but the problem constraints are not on K.
        # This approach seems flawed because it depends on K.

        # Let's go back to the original problem statement at the top.
        # "How many ways are there to choose two distinct positive integers totaling N"
        # The answer is floor((N-1)/2).
        # The code below is completely unrelated to this problem.
        # The placeholder is in a piece of code that is solving a different problem.
        # The problem statement is likely a copy-paste error.

        # The task is to complete the missing code in the Python program.
        # The program is as given, with the placeholder.
        # We must assume the problem the code is trying to solve is the intended one.
        # The problem is: given A, B, C, find all (a, b, c) such that a + b = c.
        # The placeholder is where the logic to count these pairs goes.

        # Let's re-examine the PMS class. It's a Fenwick tree for frequency and sum queries.
        # The `less(v)` method returns the count of elements < v.
        # The `leq(v)` method returns the count of elements <= v.
        # We can use these to count elements in a range [L, R] as `leq(R) - less(L)`.

        # The loop iterates through `A`. For each `a` in `A`, we need to find `b` in `B` such that `a + b` is in `C`.
        # This is equivalent to `b` being in `C - a`.
        # `C` is a sorted list of consecutive integers. `C - a` is also a sorted list of consecutive integers.
        # Let `target_sum_min = C[0]` and `target_sum_max = C[-1]`.
        # For a given `a`, `b` must be in `[target_sum_min - a, target_sum_max - a]`.
        # The number of valid `b`s is `BB.leq(target_sum_max - a) - BB.less(target_sum_min - a)`.

        # Let's plug in the values for A, B, C.
        # `A = list(range(K, K+N))`
        # `B = list(range(K+N, K+2*N))`
        # `C = list(range(K+2*N, K+3*N))`
        # `target_sum_min = K + 2*N`
        # `target_sum_max = K + 3*N - 1`
        # For `a = A[i] = K + i`:
        # `b_min = (K + 2*N) - (K + i) = 2*N - i`
        # `b

if ans != -1:
    print('\n'.join('{} {} {}'.format(*an) for an in Ans))
else:
    print(ans)
