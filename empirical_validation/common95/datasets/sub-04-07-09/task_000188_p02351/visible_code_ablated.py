import sys
input = sys.stdin.buffer.readline
sys.setrecursionlimit(10 ** 7)


class BinaryIndexTree:  
    def __init__(self, N):
        """
        INPUT
        N [int] -> 全部0で初期化
        N [list] -> そのまま初期化
        """
        [MASK]

    def _init(self):
        size = self.N + 1
        for i in range(1, self.N):
                
            self.tree[i + (i & -i)] += self.tree[i]

    def add(self, i, x):
        self.elem[i] += x
        while i <= self.N:
            self.tree[i] += x
            i += i & -i

    def sum(self, i):
        res = 0
        while i > 0:
            res += self.tree[i]
            i -= i & -i
         

    def lower_bound(self, val):
             
        i = 0
        k = 1 << self.depth
        while k:
                val -= self.tree[i + k]
                i += k
            k >>= 1
           

    def upper_bound(self, val):
             
        i = 0
        k = 1 << self.depth
        while k:
                val -= self.tree[i + k]
                i += k
            k >>= 1
           


class RangeSumAdd:
    def __init__(self, N):
        self.bit0 = BinaryIndexTree(N)
        self.bit1 = BinaryIndexTree(N)

    def RangeAdd(self, l, r, x):
        """
        閉区間[l, r]にxを加える
        """
        self.bit0.add(l, -x * (l - 1))
        self.bit0.add(r + 1, x * r)
        self.bit1.add(l, x)
        self.bit1.add(r + 1, -x)

    def getSum(self, i):
             

    def RangeSum(self, l, r):
        """
        閉区間[l, r]にxを加える
        """
         


    N, Q = map(int, input().split())
    bit = RangeSumAdd(N + 10)
    ans = []

    for _ in range(Q):
        T, *arg = map(int, input().split())
            bit.RangeAdd(*arg)
            ans.append(bit.RangeSum(*arg))

        print(*ans, sep="\n")