import sys
input = sys.stdin.buffer.readline
sys.setrecursionlimit(10 ** 7)



        """
        INPUT
        N [int] -> 全部0で初期化
        N [list] -> そのまま初期化
        """
        [MASK]

        size = self.N + 1
        for i in range(1, self.N):
                
            self.tree[i + (i & -i)] += self.tree[i]

        self.elem[i] += x
        while i <= self.N:
            self.tree[i] += x
            i += i & -i

        res = 0
        while i > 0:
            res += self.tree[i]
            i -= i & -i
         

             
        i = 0
        k = 1 << self.depth
        while k:
                val -= self.tree[i + k]
                i += k
            k >>= 1
           

             
        i = 0
        k = 1 << self.depth
        while k:
                val -= self.tree[i + k]
                i += k
            k >>= 1
           


        self.bit0 = BinaryIndexTree(N)
        self.bit1 = BinaryIndexTree(N)

        """
        閉区間[l, r]にxを加える
        """
        self.bit0.add(l, -x * (l - 1))
        self.bit0.add(r + 1, x * r)
        self.bit1.add(l, x)
        self.bit1.add(r + 1, -x)

             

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