# instead of AVLTree
class BITbisect():
    def __init__(self, max):
        self.max = max
        self.data = [0]*(self.max+1)
    
    # 0からiまでの区間和
    # 立っているビットを下から処理
    def query_sum(self, i):
        s = 0
        while i > 0:
            s += self.data[i]
            i -= i & -i
        return s

    # i番目の要素にxを足す
    # 覆ってる区間すべてに足す
    def add(self, i, x):
        while i <= self.max:
            self.data[i] += x
            i += i & -i

    def insert(self, x):
        self.add(x, 1)

    def delete(self, x):
        self.add(x, -1)

    def count(self, x):
        return self.query_sum(x) - self.query_sum(x-1)
    
    def length(self):
        return self.query_sum(self.max)
    
    # 下からc番目(0-indexed)の数
    # O(log(N))
    def search(self, c):
        c += 1
        s = 0
        ind = 0
        l = self.max.bit_length()
        for i in reversed(range(l)):
            if ind + (1<<i) <= self.max:
                if s + self.data[ind+(1<<i)] < c:
                    s += self.data[ind+(1<<i)]
                    ind += (1<<i)
        if ind == self.max:
            return False
        return ind + 1
    
    def bisect_right(self, x):
        return self.query_sum(x)

    def bisect_left(self, x):
        if x == 1:
            return 0
        return self.query_sum(x-1)

    # listみたいに表示
    def display(self):
        print('inside BIT:', end=' ')
        for x in range(1, self.max+1):
            if self.count(x):
                c = self.count(x)
                for _ in range(c):
                    print(x, end=' ')
        print()

import sys
input = sys.stdin.readline

base = 10**9

N, M = map(int, input().split())
Pairs = [[] for _ in range(M+1)]
for _ in range(N):
    a, b = map(int, input().split())
    Pairs[b-a+1].append(a*base+b)

ansbit = BITbisect(M+1)
usingbit = BITbisect(M+1)

for n in range(1, M+1):
    # Add all intervals of length n to usingbit
    for a_b in Pairs[n]:
        usingbit.insert(a_b % base)
    
    # Count how many intervals of length n can be formed
    # For each start point s, we need end point = s + n - 1
    # So we need to count how many pairs (s, s+n-1) exist
    # Using the fact that we stored a*base+b for each interval
    # a_b % base gives the start point, a_b // base gives the end point
    # But since length is n, end = start + n - 1, so we need to check if start + n - 1 exists
    
    # Instead, we can use the following approach:
    # For each interval of length n, it contributes 1 to the count for length n
    # But we need to count distinct intervals, so we use the stored representation
    
    # Actually, the problem is asking for intervals that can be formed using the given start points
    # and end points from the input data. So for each start point s, and for each length L in [1,M],
    # we need to check if there exists an end point e such that e >= s and e - s + 1 = L, i.e., e = s + L - 1
    
    # So for length n, we need to count the number of start points s such that s + n - 1 is also an end point
    # in the input data.
    
    # But the current approach with Pairs stores intervals by their length, so Pairs[n] contains all intervals of length n
    # However, the problem says "intervals that can be formed using the given start points" - meaning we can use any start point
    # and any end point from the input, not necessarily pairs that were given.
    
    # Re-reading the problem: "determine the number of intervals that can be formed using the given start points such that the length of the interval is between 1 and M inclusive. The intervals must be formed by selecting a start point and an end point from the input data"
    
    # So we have a set of start points S and end points E (but actually each input line gives a pair (a,b), so we have a set of points that are used as starts and a set of points that are used as ends)
    
    # Actually, the problem says "using the given start points" - but then says "selecting a start point and an end point from the input data". So I think we have two sets: the set of all a's (starts) and the set of all b's (ends).
    
    # But the sample code uses Pairs to group by length, and then uses BITs. Let me think about what the missing code should do.
    
    # Looking at the BITs: ansbit and usingbit, both of size M+1.
    # The final output is ansbit.query_sum(n) for each n from 1 to M.
    
    # The BITs are being used to count something related to lengths.
    
    # Alternative interpretation: We have N intervals given. We want to count, for each length L from 1 to M, how many subintervals of length L can be formed that are "covered" by the given intervals? But the problem says "using the given start points" and "selecting a start point and an end point from the input data".
    
    # Let me re-read: "The intervals must be formed by selecting a start point and an end point from the input data, where the end point is greater than or equal to the start point."
    
    # So we have a set A of all start points (all a_i) and a set B of all end points (all b_i). We want to count, for each L in [1,M], the number of pairs (a,b) with a in A, b in B, b >= a, and b - a + 1 = L.
    
    # That is, for each L, count the number of a in A such that a + L - 1 is in B.
    
    # So we need:
    #   ans[L] = |{ a in A : a + L - 1 in B }|
    
    # How to compute this efficiently?
    # We can precompute:
    #   Let S = set of all a_i (start points)
    #   Let E = set of all b_i (end points)
    #   Then for each L from 1 to M, ans[L] = sum_{a in S} [a + L - 1 in E]
    
    # But the current code uses BITs and groups intervals by length. The Pairs
    
for n in range(1, M+1):
    print(ansbit.query_sum(n))
