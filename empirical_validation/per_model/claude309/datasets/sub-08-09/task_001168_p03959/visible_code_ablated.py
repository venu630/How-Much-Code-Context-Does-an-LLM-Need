import sys
import math
import copy
from heapq import heappush, heappop, heapify
from functools import cmp_to_key
from bisect import bisect_left, bisect_right
from collections import defaultdict, deque, Counter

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
          
          
          
      
        
        
    for i in range(2, SIZE):
                    
                
                

    return fac, finv

def renritsu(A, Y):
      
      
        
       

    return X.flatten().tolist()[0]

class TwoDimGrid:
    def __init__(self, h, w, wall="#"):
          
          
            
          
        self.get_grid()
        self.init_cost()

    def get_grid(self):
              
        for i in range(self.h):
            grid.append(    )

        grid.append(    )
          
    def init_cost(self):
            

    def pos(self, x, y):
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

    def search(self, start, goal):
          
           
                 
          
        for i in range(-2, 3):
            for j in range(-2, 3):
                if (i, j) not in move and (i != 0 or j != 0):
                    warp.append((i, j))
          
          
        self.set(start[1], start[0], 0)
        d.append((0, cx, cy))
        while (d or wd):
            if d:
                    
            else:
                    
            if self.get(cx, cy) < cc:
                continue
            for dx, dy in move:

                        
                if self.getgrid(nx, ny) == "#":
                    continue
                if self.get(nx, ny) > cc:
                    self.set(nx, ny, cc)
                    d.append((cc, nx, ny))

            for dx, dy in warp:
                        
                if nx < 0 or nx > self.w + 1 or ny < 0 or ny > self.h + 1:
                    continue
                if self.getgrid(nx, ny) == "#":
                    continue
                if self.get(nx, ny) > cc + 1:
                    self.set(nx, ny,   )
                    wd.append((  , nx, ny))
           
        if ans == INF:
            print(-1)
            return
        else:
            print(ans)
            return

def solve():
      
      
      

          
          
      
      
      
      
    [MASK]

    for i in range(n-1):
        if bnums[i] != bnums[i+1]:
            if fixed[i] and ans[i] != bnums[i]:
                print(0)
                return
            if ans[i] < bnums[i]:
                print(0)
                return
              
           

      
    for i in range(n):
        if not fixed[i]:
              
              

    print(a)

def main():
      
    for _ in range(n):
        solve()

    return
if __name__ == "__main__":
    solve()