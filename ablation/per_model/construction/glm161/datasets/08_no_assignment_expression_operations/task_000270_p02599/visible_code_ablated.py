import sys
from collections import defaultdict, deque, Counter
import math

# import copy
from bisect import bisect_left, bisect_right
# import heapq

sys.setrecursionlimit(1000000)

# input aliases
input = sys.stdin.readline

getS = lambda: input().strip()
getN = lambda: int(input())
getList = lambda: list(map(int, input().split()))
getZList = lambda: [int(x) - 1 for x in input().split()]

INF = 10 ** 20
MOD = 10**9 + 7
divide = lambda x: pow(x, MOD-2, MOD)


def nck(n, k, kaijyo):
    return (npk(n, k, kaijyo) * divide(kaijyo[k])) % MOD


def npk(n, k, kaijyo):
    if k == 0 or k == n:
        return n % MOD
    return (kaijyo[n] * divide(kaijyo[n-k])) % MOD


def kaijyo(n):
      
    for i in range(1, n + 1):
        ret.append(   )
    return ret


class Segtree_op():
    # 単位元及び操作を設定して使うこと
    # queryでは、区間の(l, r)を指定する ex: (0, 5) => [0, 1, 2, 3, 4]
    # 特定の1点は (i, i+1)
    def __init__(self, n):
          
        while (n >= 1):
                
                

                

    def op(self, lch, rch):
        return lch + rch
    def unit(self):
        return 0

    def update(self, k, val):
            
          
        while (k):
                  
                       

    def query(self, l, r):
            
            
          
        [MASK]
        return s

    def show(self):
          
        while (idx <= self.size):
            print(self.arr[idx - 1:idx * 2 - 1])
              


def solve():
       
      
      
          
          
      
    for i in range(q):
           
        qs_append((ql, qr, i))

    qs.sort(key=lambda x: x[1])

    # print(qs)
      
      
    for qq in qs:
            
        # print(r, tmpr)
        if r > tmpr:
            for i in range(tmpr+1, r+1):

                  
                st.update(i, 1)
                if las[cur] != -1:
                    st.update(las[cur], 0)
                  
              

        # print(las)
        # st.show()
              
        # print(st.query(0, r+1) - st.query(0, l), l, r)





    # ans.sort(key=lambda x: x[1])
    for an in ans:
        print(an)
def main():
      
    for _ in range(n):
        solve()


if __name__ == "__main__":
    # main()
    solve()