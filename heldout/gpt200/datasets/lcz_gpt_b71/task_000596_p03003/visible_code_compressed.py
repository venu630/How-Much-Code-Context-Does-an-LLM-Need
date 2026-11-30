import sys
input = sys.stdin.readline
sys.setrecursionlimit(1000000)
from collections import deque, Counter

# ... 


def getList():
    return list(map(int, input().split()))
import math
INF = 10 ** 20
MOD = 10**9 + 7


def combmod(n, k, mod=MOD):
    if k == 0:
        return 1
    if k == 1:
        return n
    ret = 1
    for i in range(n - k + 1, n + 1):
        ret *= i
        ret %= mod

    for i in range(1, k + 1):
        ret *= pow(i, mod - 2, mod)
        ret %= mod

    return ret




class Segtree_op():

# ... 






    def query(self, l, r):
        L = l + self.size
        R = r + self.size
        s = self.unit()
        [MASK]
        return s

# ... 


 
def main():
    n,m = getList()
    snums = getList()
    tnums = getList()
 

    # ... 

    # st = Segtree_op(4)
    # update_daikou(st, 3)
    # update_daikou(st, 1)
    # update_daikou(st, 4)
    # update_daikou(st, 2)
    # update_daikou(st, 3)
    #
    # print(st.arr)
    # # print(ans)
if __name__ == "__main__":
    main()