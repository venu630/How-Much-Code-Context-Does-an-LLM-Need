import sys
sys.setrecursionlimit(1000000)
from collections import deque, Counter
    return int(input())
    return list(map(int, input().split()))
import math
        return 1
        return n
    ret = 1
        ret *= i
        ret %= mod

        ret *= pow(i, mod - 2, mod)
        ret %= mod

    return ret


        self.size = 1
            self.size = self.size << 1
            n = n // 2

        self.arr = [self.unit() for i in range(self.size * 2)]

        return lch + rch

        return 0

        k += self.size - 1
        self.arr[k] = val
            k = (k - 1) // 2
            self.arr[k] = self.op(self.arr[k * 2 + 1], self.arr[k * 2 + 2])

        L = l + self.size
        R = r + self.size
        s = self.unit()
        [MASK]
        return s

    st.update(k, (st.query(0,k+1)) % MOD)

    n,m = getList()
    snums = getList()
    tnums = getList()

    index = {}
            index[snum] = [n - i]
            index[snum].append(n-i)

    st = Segtree_op(len(snums))
    st.update(0,1)
            pass
                update_daikou(st, num)

    print(st.query(0, len(snums) + 1) % MOD)



    main()