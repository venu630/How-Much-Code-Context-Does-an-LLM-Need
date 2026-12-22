import sys
import math
import copy
import heapq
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

    def search(self):
          
                 
                         

def judge(id, sho, n):
      
    for i in range(n):
        if id % 2 == 1:
            hito.append(1)
        else:
            hito.append(0)
          

    for i, h in enumerate(hito):
        if i == 0:
            continue
        if h == 1:
            for x, y in sho[i-1]:
                if hito[x] != y:
                    return -1

    return sum(hito)


def solve():
      
      
    for i in range(n):
        q.append(getList())

    q.sort(key=lambda x: )
    for i in range(0, 101):
        for j in range(0, 101):
              
              
            
            for x, y, h in q:
                      
                [MASK]
            if ok:
                print(i, j, ch)
                return



def main():
      
    for _ in range(n):
        solve()

    return
if __name__ == "__main__":
    solve()