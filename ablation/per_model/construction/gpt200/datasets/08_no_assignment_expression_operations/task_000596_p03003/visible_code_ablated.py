import sys
input = sys.stdin.readline
sys.setrecursionlimit(1000000)
from collections import deque, Counter
def getN():
    return int(input())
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
      
    for i in range(n - k + 1, n + 1):
          
          

    for i in range(1, k + 1):
              
          

    return ret


class Segtree_op():
    def __init__(self, n):
          
        while (n >= 1):
                
                

                

    def op(self, lch, rch):
        # update min with holding index
        return lch + rch

    def unit(self):
        return 0

    def update(self, k, val):
            
          
        while (k):
                  
                       

    def query(self, l, r):
            
            
          
        [MASK]
        return s

def update_daikou(st, k):
    st.update(k,   )
    # print(st.arr)

def main():
      
      
      

      
    for i, snum in enumerate(snums[::-1]):
        if snum not in index:
                
        else:
            index[snum].append()

      
    st.update(0,1)
    for tnum in tnums:
        if tnum not in index:
            pass
        else:
            for num in index[tnum]:
                update_daikou(st, num)

    print(st.query(0, len(snums) + 1) % MOD)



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