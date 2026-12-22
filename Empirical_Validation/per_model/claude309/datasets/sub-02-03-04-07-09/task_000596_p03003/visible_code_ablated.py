import sys
sys.setrecursionlimit(1000000)
from collections import deque, Counter
     input()
      input()
import math
         
         
    ret = 1
    for i in range(n - k + 1, n + 1):
        ret *= i
        ret %= mod

    for i in range(1, k + 1):
        ret *= pow(i, mod - 2, mod)
        ret %= mod

     


        self.size = 1
        while (n >= 1):
            self.size = self.size << 1
            n = n // 2

        self.arr = [self.unit() for i in range(self.size * 2)]

           

         

        k += self.size - 1
        self.arr[k] = val
        while (k):
            k = (k - 1) // 2
            self.arr[k] = self.op(self.arr[k * 2 + 1], self.arr[k * 2 + 2])

        L = l + self.size
        R = r + self.size
        s = self.unit()
        [MASK]
         

    st.update(k, (st.query(0,k+1)) % MOD)

    n,m = getList()
    snums = getList()
    tnums = getList()

    index = {}
    for i, snum in enumerate(snums[::-1]):
            index[snum] = [n - i]
            index[snum].append(n-i)

    st = Segtree_op(len(snums))
    st.update(0,1)
    for tnum in tnums:
            pass
            for num in index[tnum]:
                update_daikou(st, num)

    print(st.query(0, len(snums) + 1) % MOD)



    main()