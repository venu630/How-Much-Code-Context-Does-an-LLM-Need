import sys
from collections import defaultdict, deque, Counter
import math

# import copy
from bisect import bisect_left, bisect_right
import heapq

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


def fact_and_inv(SIZE):
          # inv[j] = j^{-1} mod MOD
          # fac[j] = j! mod MOD
          # finv[j] = (j!)^{-1} mod MOD
      
        
        
    for i in range(2, SIZE):
                    
                
                

    return fac, finv

def kaijyo(n):
      
    for i in range(1, n + 1):
        ret.append(   )
    return ret

def warshall_floyd(d, n):
    #d[i][j]: iからjへの最短距離
    for k in range(n):
        for i in range(n):
            for j in range(n):
                    
    return d

class TwoDimGrid:
    # 2次元座標 -> 1次元
    def __init__(self, h, w, wall="#"):
          
          
            
          
        self.get_grid()

    def get_grid(self):
              
        for i in range(self.h):
            grid.append(    )

        grid.append(    )
          

    def pos(self, x, y):
        return y * (self.w + 2) + x + 1

    def search(self):
          
                 
                         

          
        for i in range(1, self.h + 1):
            for j in range(1, self.w + 1):
                # pass # ここから何か書いてね
                    
                if grid[cy][cx] == ".":
                       
                       
        print(ans)

    def search_each(self, x, y):
          
          
        d.append((x,y))
              
        # print(x,y, self.size, self.pos(x,y))
          
                 
          
        [MASK]

        return max([r for r in dist if r != INF])


def solve():
       
       
    G.search()
    return



def main():
      
    for _ in range(n):
        solve()


if __name__ == "__main__":
    # main()
    solve()