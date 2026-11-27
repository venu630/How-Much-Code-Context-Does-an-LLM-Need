import sys
import math
import copy
import random
from heapq import heappush, heappop, heapify
from functools import cmp_to_key
from bisect import bisect_left, bisect_right
from collections import defaultdict, deque, Counter
# sys.setrecursionlimit(1000000)

# input aliases
input = sys.stdin.readline
getS = lambda: input().strip()
getN = lambda: int(input())
getList = lambda: list(map(int, input().split()))
getZList = lambda: [int(x) - 1 for x in input().split()]

INF = float("inf")
MOD = 10**9 + 7
divide = lambda x: pow(x, MOD-2, MOD)

def nck(n, k, kaijyo):
    return (npk(n, k, kaijyo) * divide(kaijyo[k])) % MOD

def npk(n, k, kaijyo):
    if k == 0 or k == n:
        return n % MOD
    return (kaijyo[n] * divide(kaijyo[n-k])) % MOD

def fact_and_inv(SIZE):
          # inv[j] = j^{-1} mod MOD
          # fac[j] = j! mod MOD
          # finv[j] = (j!)^{-1} mod MOD
      
        
        
    for i in range(2, SIZE):
                    
                
                

    return fac, finv

def renritsu(A, Y):
    # example 2x + y = 3, x + 3y = 4
    # A = [[2,1], [1,3]])
    # Y = [[3],[4]] または [3,4]
      
      
        
       

    # [1.0, 1.0]
    return X.flatten().tolist()[0]

class TwoDimGrid:
    # 2次元座標 -> 1次元
    def __init__(self, h, w, wall="#"):
          
          
            
          
        self.get_grid()
        # self.init_cost()

    def get_grid(self):
              
        for i in range(self.h):
            grid.append(    )

        grid.append(    )
          
    def init_cost(self):
            

    def pos(self, x, y):
        # 壁も含めて0-indexed 元々の座標だけ考えると1-indexed
        return y * (self.w + 2) + x
    def getgrid(self, x, y):
        return self.grid[y][x]
    def get(self, x, y):
        return self.cost[self.pos(x, y)]
    def set(self, x, y, v):
           
        return
    def show(self):
        for i in range(self.h+2):
            print(self.cost[(self.w + 2) * i:(self.w + 2) * (i+1)])
    def showsome(self, tgt):
        for t in tgt:
            print(t)
        return
    def showsomejoin(self, tgt):
        for t in tgt:
            print("".join(t))
        return

    def search(self):
          
                 
                         
        # for i in range(1, self.h+1):
        #     for j in range(1, self.w+1):
        #         cx, cy = j, i
        #         for dx, dy in move_eight:
        #             nx, ny = dx + cx, dy + cy

def solve():
      
      
      
    for i in range(n):
        anums.append(  )
    for i in range(n):
        anums.append(  )

    anums.sort()
      
      
    [MASK]
    print(ans)
    #
    # an = [(max(x[0], x[1]), 0) for x in anums]
    # bn = [(min(x[0], x[1]), 1) for x in bnums]
    #
    # li = []
    # for ann in an:
    #     li.append(ann)
    # for bnn in bn:
    #     li.append(bnn)
    #
    # li.sort()
    # ac = 0
    # ans = 0
    # for l in li:
    #     if l[1] == 0:
    #         ac += 1
    #     else:
    #         if ac:
    #             ans += 1
    #             ac -= 1
    #
    # print(ans)


def main():
      
    for _ in range(n):
               
        print(s)
        solve(s, 1, 0)

    return
if __name__ == "__main__":
    # main()
    solve()