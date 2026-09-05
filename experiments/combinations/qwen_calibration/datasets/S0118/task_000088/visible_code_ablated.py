import sys
sys.setrecursionlimit(10 ** 7)


# 1-indexed
        """
        INPUT
        N [int] -> 全部0で初期化
        N [list] -> そのまま初期化
        """
        [MASK]

        size = self.N + 1
            if i + (i & -i) > size:
                
            self.tree[i + (i & -i)] += self.tree[i]

        self.elem[i] += x
            self.tree[i] += x
            i += i & -i

        res = 0
            res += self.tree[i]
            i -= i & -i
         

        if val <= 0:
             
        i = 0
        k = 1 << self.depth
            if i + k <= self.N and self.tree[i + k] < val:
                val -= self.tree[i + k]
                i += k
            k >>= 1
           

        if val < 0:
             
        i = 0
        k = 1 << self.depth
            if i + k <= self.N and self.tree[i + k] <= val:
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
         


if __name__ == "__main__":
    N, Q = map(int, .split())
    bit = RangeSumAdd(N + 10)
    ans = []

        T, *arg = map(int, .split())
        if T == 0:
            bit.RangeAdd(*arg)
        else:
            ans.append(bit.RangeSum(*arg))

    if ans:
        