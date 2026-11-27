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

    # Initialize the answer BIT for each d
    # We will use a sweep-line approach: for each d from 1 to M, we consider intervals [l, r] that have length >= d (i.e., r-l+1 >= d)
    # and then count how many of these intervals contain at least one multiple of d.

    # The key idea is to use an offline approach. We will process intervals by their length.
    # For a given d, an interval [l, r] is covered if there exists a k such that k*d is in [l, r].
    # This is equivalent to: floor(r/d) - floor((l-1)/d) >= 1.

    # We can rephrase the problem: for each d, count the number of intervals [l, r] such that
    # there exists an integer k with l <= k*d <= r.

    # Let's consider the multiples of d: d, 2d, 3d, ..., up to M.
    # An interval [l, r] is covered if it contains at least one of these multiples.

    # We can use a line sweep. For each interval [l, r], it will contribute to the answer for all d
    # such that d <= (r-l+1) and there exists a multiple of d in [l, r].
    # This is complex to compute directly for each d.

    # Alternate approach (using inclusion-exclusion and BITs):
    # Let F(d) be the number of intervals [l, r] that contain at least one multiple of d.
    # Let G(d) be the number of intervals [l, r] such that r-l+1 >= d.
    # Let H(d) be the number of intervals [l, r] with r-l+1 >= d that do NOT contain any multiple of d.
    # Then F(d) = G(d) - H(d).

    # G(d) is easy: it's the number of intervals with length >= d.
    # We can precompute this by sorting intervals by length and using a prefix sum.

    # H(d) is harder. An interval [l, r] with length L = r-l+1 >= d does not contain a multiple of d
    # if and only if it lies strictly between two consecutive multiples of d.
    # Let k be an integer. The interval [l, r] must lie in (k*d, (k+1)*d).
    # This means k*d < l and r < (k+1)*d.
    # Since r = l + L - 1, we have k*d < l and l + L - 1 < (k+1)*d.
    # Combining these: k*d < l <= (k+1)*d - L.
    # For this to be possible, we need k*d < (k+1)*d - L, which simplifies to L < d.
    # But we are only considering intervals with L >= d. So H(d) = 0.
    # This means F(d) = G(d). This is not true, as seen in the sample input.
    # For d=2, G(2)=3 (all intervals have length >=2), but F(2)=2.
    # The interval [3,3] has length 1 < 2, so it's not in G(2). The other two intervals [1,2] and [2,3] are in G(2).
    # Both [1,2] and [2,3] contain a multiple of 2 (station 2). So F(2)=2=G(2). The sample output is 2.
    # Let's re-check the sample.
    # d=1: G(1)=3. All intervals contain a multiple of 1. F(1)=3. Correct.
    # d=2: G(2)=2 (intervals [1,2] and [2,3]). Both contain 2. F(2)=2. Correct.
    # d=3: G(3)=2 (intervals [1,2] and [2,3] have length 2<3, so only [3,3] has length 1<3. Wait, G(3)=0? No.
    # G(d) is the number of intervals with r-l+1 >= d.
    # [1,2]: len=2. [2,3]: len=2. [3,3]: len=1.
    # G(1)=3, G(2)=2, G(3)=0.
    # F(1)=3, F(2)=2, F(3)=1 (only [3,3] contains 3). But sample output for d=3 is 2.
    # My reasoning is flawed.

    # Let's try another approach. The problem is to count, for each d, the number of intervals [l_i, r_i]
    # that contain at least one multiple of d.

    # We can use a sweep-line over d from 1 to M.
    # For each d, the multiples are d, 2d, ..., kd <= M.
    # An interval [l, r] is "active" for d if r-l+1 >= d.
    # We need to count how many active intervals contain at least one multiple of d.

    # Let's process d from M down to 1.
    # When we decrease d by 1, new multiples appear: M, M-1, ..., d+1.
    # For each new multiple x, we can find all intervals [l, r] that contain x.
    # We can use an event-based approach: for each interval [l, r], it becomes active at d = r-l+1.
    # We can store intervals in a list `events` where events[L] contains all intervals of length L.

    # Initialize an array `ans` of size M+1 with zeros.
    # We'll use a BIT to keep track of active intervals.
    # The BIT will store 1 for each station that is covered by at least one active interval.
    # The answer for d will be the number of stations in the BIT that are multiples of d.

    # Let's try to implement this.
    # 1. Precompute `events`: events[L] = list of (l, r) for each interval.
    # 2. Initialize a BIT `station_bit` of size M+1.
    # 3. Initialize a list `active_intervals` to keep track of intervals currently in the BIT.
    # 4. For d from M down to 1:
    #    a. Add all intervals of length L = d to the `active_intervals` and `station_bit`.
    #       For an interval [l, r], we add 1 to `station_bit` at positions l and r+1, and -1 at r+1.
    #       Or, more simply, we can use a difference array and update the BIT with range updates.
    #       A BIT for range updates and point queries is needed. The current `BITbisect` is for point updates and range queries.
    #    b. The number of active intervals is `len(active_intervals)`.
    #    c. The number of stations covered by at least one active interval is `station_bit.query_sum(M)`.
    #    d. The number of souvenirs for d is the number of multiples of d in the covered stations.
    #       This is `station_bit.query_sum(M // d)`.
    #    e. Store this as `ans[d]`.

    # This approach seems plausible. Let's refine the BIT usage.
    # We need to support:
    # - Range add (l, r, val): add val to all elements in [l, r].
    # - Point query (i): get the value at i.
    # The `BITbisect` class doesn't support range updates. We need a different BIT structure.

    # Let's create a Fenwick tree for range updates and point queries.
    # It uses two BITs.
    # def range_add(l, r, val):
    #     bit1.add(l, val)
    #     bit1.add(r+1, -val)
    #     bit2.add(l, val*(l-1))
    #     bit2.add(r+1, -val*r)
    # def point_query(i):
    #     return bit1.query_sum(i) * i - bit2.query_sum(i)

    # However, the problem asks for the number of distinct stations covered.
    # A simple BIT with 0/1 values and range updates is not enough.
    # We need to know if a station is covered by *at least one* interval.
    # This is a classic "union of intervals" problem. We can use a sweep-line and a segment tree with lazy propagation.
    # But M is 1e5, and N is 3e5. A segment tree might be too slow.

    # Let's reconsider the initial approach.
    # The problem is to count, for each d, the number of intervals [l_i, r_i] that contain at least one multiple of d.
    # This is equivalent to: for each d, count the number of intervals [l_i, r_i] such that
    # there exists an integer k with l_i <= k*d <= r_i.

    # Let's fix an interval [l, r]. For which d is this interval counted?
    # It is counted if d is a divisor of some integer x in [l, r
    
for n in range(1, M+1):
    print(ansbit.query_sum(n))
