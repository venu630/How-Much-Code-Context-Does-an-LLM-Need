import sys
import math
import copy
from heapq import heappush, heappop, heapify
from functools import cmp_to_key
from bisect import bisect_left, bisect_right
from collections import defaultdict, deque, Counter
# sys.setrecursionlimit(1000000)

# input aliases
input = sys.stdin.readline
getS=lambda:input().strip()
getN=lambda:int(input())
getList=lambda:list(map(int,input().split()))
getZList=lambda: [int(x)-1for x in input().split()]

INF = float("inf")
MOD = 10**9 + 7
divide = lambda x: pow(x, MOD-2, MOD)

def nck(n, k, kaijyo):
    return (npk(n,k,kaijyo)*divide(kaijyo[k]))%MOD

def npk(n, k, kaijyo):
    if k == 0 or k == n:
        return n%MOD
    return (kaijyo[n]*divide(kaijyo[n-k]))%MOD

def fact_and_inv(SIZE):
     # inv[j] = j^{-1} mod MOD
     # fac[j] = j! mod MOD
     # finv[j] = (j!)^{-1} mod MOD
    
    
    
         
        
        

    return fac,finv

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
        self.init_cost()

    def get_grid(self):
          
            grid.append()

        grid.append( )
        
    def init_cost(self):
         

    def pos(self, x, y):
        # 壁も含めて0-indexed 元々の座標だけ考えると1-indexed
        return y* (self.w+2)+x
    def getgrid(self, x, y):
        return self.grid[y][x]
    def get(self, x, y):
        return self.cost[self.pos(x,y)]
    def set(self, x, y, v):
        
        return
    def show(self):
            print(self.cost[(self.w + 2) * i:(self.w + 2) * (i+1)])
    def showsome(self, tgt):
            print(t)
        return
    def showsomejoin(self, tgt):
            print("".join(t))
        return

    def search(self, start, goal):
        
        
            
         
                if (i, j) not in move and (i != 0 or j != 0):
                    warp.append((i,j))
        # print(warp)
        
        
        self.set(start[1],start[0],0)
        d.append((0,cx,cy))
            # print(len(d), len(wd))
            if d:
                
            else:
                
            # print(cc, cx, cy)
            if self.get(cx, cy) < cc:
                continue

                
                if self.getgrid(nx, ny) == "#":
                    continue
                if self.get(nx, ny) > cc:
                    self.set(nx,ny,cc)
                    d.append((cc,nx,ny))

                
                if nx < 0 or nx > self.w + 1 or ny < 0 or ny > self.h + 1:
                    continue
                if self.getgrid(nx, ny) == "#":
                    continue
                if self.get(nx, ny) > cc + 1:
                    self.set(nx,ny,)
                    wd.append((,nx,ny))
        # print(warp)
        # self.show()
        # self.showsomejoin(self.grid)
        
        if ans == INF:
            print(-1)
            return
        else:
            print(ans)
            return

def solve():
    
    
    

        
         
    
    
    
    
    [MASK]

        if bnums[i] != bnums[i+1]:
            if fixed[i] and ans[i] != bnums[i]:
                print(0)
                return
            if ans[i] < bnums[i]:
                print(0)
                return
            
        

    
        if not fixed[i]:
            
            

    print(a)

def main():
    
        solve()

    return
if __name__ == "__main__":
    # main()
    solve()