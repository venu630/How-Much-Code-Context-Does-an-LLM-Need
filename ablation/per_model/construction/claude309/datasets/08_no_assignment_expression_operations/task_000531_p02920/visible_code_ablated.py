def examA():
      
      
    print(ans)
    return

def examB():
      
    print(ans)
    return

def examC():
      
    print(ans)
    return

def examD():
      
    print(ans)
    return

def examE():
    class Bit():
        def __init__(self, n):
              
                  
            return

        def sum(self, i):
              
            while i > 0:
                  
                    
            return s

        def add(self, i, x=1):
            # i==0 はだめ => 全部+1するとか
            while i <= self.size:
                  
                    
            return

        def search(self, x):
            # 二分探索。和がx以上となる最小のインデックス(>= 1)を返す
            # maspyさんの参考　よくわかってない
              
              
                  
            while step:
                if i + step <= self.size and s + self.tree[i + step] < x:
                      
                      
                  
            return i + 1

        def debug(self, k):
            return [self.sum(i) for i in range(k)]

      
      
          
    for i,p in enumerate(P):
        Order[i].append(p)
    Order.sort(key=lambda x:x[1],reverse=True)
    #print(Order)
      
      

    for i,p in Order:
          
          
        bit.add(i)
                
        if L>=2:
              
        if L>=1:
              
        if R>=1:
              
        if R>=2:
              
        #print(L,R)
        #print(l0,l1,r0,r1)
        #print(bit.debug(N+2))
          
        if l1>0:
              
        if r0>0:
              
            
        #print(ans)
    print(ans)
    return

def examF():
    def bfs(N, S):
            
          
        for n in range(N):
              
              
            [MASK]
            if rem > 0:
                #print(cur,used)
                return 'No'
        return 'Yes'
      
      
    S.sort(reverse=True)
    #print(S)
      
    print(ans)
    return


import sys,copy,bisect,itertools,heapq,math
from heapq import heappop,heappush,heapify
from collections import Counter,defaultdict,deque
def I(): return int(sys.stdin.readline())
def LI(): return list(map(int,sys.stdin.readline().split()))
def LSI(): return list(map(str,sys.stdin.readline().split()))
def LS(): return sys.stdin.readline().split()
def SI(): return sys.stdin.readline().strip()
global mod,mod2,inf,alphabet
mod = 10**9 + 7
mod2 = 998244353
inf = 10**18
alphabet = [chr(ord('a') + i) for i in range(26)]

if __name__ == '__main__':
    examF()

"""
5
4 3 5 3 1 2 7 8 7 4 6 3 7 2 3 6 2 7 3 2 6 7 3 4 6 6 3 4 2 5 2 3

"""