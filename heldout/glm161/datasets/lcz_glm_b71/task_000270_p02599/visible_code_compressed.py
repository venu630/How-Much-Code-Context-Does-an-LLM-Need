import sys
from collections import defaultdict, deque, Counter
import math
 

# import copy
from bisect import bisect_left, bisect_right
# import heapq
 

# ... 

input = sys.stdin.readline
 

# ... 




def nck(n, k, kaijyo):
    return (npk(n, k, kaijyo) * divide(kaijyo[k])) % MOD




def npk(n, k, kaijyo):
    if k == 0 or k == n:
        return n % MOD
    return (kaijyo[n] * divide(kaijyo[n-k])) % MOD




def kaijyo(n):
    ret = [1]
    for i in range(1, n + 1):
        ret.append((ret[-1] * i)% MOD)
    return ret




class Segtree_op():
    # 単位元及び操作を設定して使うこと
    # queryでは、区間の(l, r)を指定する ex: (0, 5) => [0, 1, 2, 3, 4]
    # 特定の1点は (i, i+1)

# ... 






    def query(self, l, r):
        L = l + self.size
        R = r + self.size
        s = self.unit()
        [MASK]
        return s

# ... 


 

def solve():

    # ... 

    # print(qs)
    st = Segtree_op(n)

    # ... 

                cur = nums[i-1]
                st.update(i, 1)
                if las[cur] != -1:
                    st.update(las[cur], 0)
                las[cur] = i
            tmpr = r
 

        # print(las)
        # st.show()
        ans[id] = st.query(0, r+1) - st.query(0, l)
        # print(st.query(0, r+1) - st.query(0, l), l, r)
 

    # ... 

    # ans.sort(key=lambda x: x[1])
    for an in ans:
        print(an)

# ... 