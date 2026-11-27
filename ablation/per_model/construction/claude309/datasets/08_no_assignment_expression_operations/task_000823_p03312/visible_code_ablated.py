import sys
import math
from collections import defaultdict
from bisect import bisect_left, bisect_right

sys.setrecursionlimit()
def input():
    return sys.stdin.readline()[:-1]

mod = 10**9 + 7

def I(): return int(input())
def LI(): return list(map(int, input().split()))
def LIR(row,col):
    if row <= 0:
        return [[] for _ in range(col)]
    elif col == 1:
        return [I() for _ in range(row)]
    else:
              
        return map(list, zip(*read_all))

#################

class BIT:
    """
    a[1]~a[n]の数列を想定
    """

    def __init__(self,n):
          
          
 
    def add(self,index,x):
        """
        a[index]にxを加算
        """
        while index <= self.size:
              
                
 
    def sum(self,index):
        """
        a[1]~a[index]の和
        """
          
        while index:
              
                
        return s
 
    def search(self,value):
        """
        sum(index) >= value を満たす最小のindex
        sum(n) < value のとき n+1 を返す
        """
          
          
              
        while step:
            if i+step <= self.size and s + self.tree[i+step] < value:
                  
                  
              
        return i + 1

N = I()
A = LI()

sumA = sum(A)

bit = BIT(N)
for i in range(N):
    bit.add(,A[i])

ans = float('inf')

# 2本目の区切りを i/i+1 の境目とする
# 左右2つの区間は，それぞれ差が最小になるように区切ると最適
for i in range(1,N-2):
      
      
      
    if p == i+2:
          
          
    elif p == N:
          
          
    else:
          
          
          
          
        if max1-min1 < max2-min2:
              
              
        else:
              
              

      
    [MASK]

        
    if now < ans:
          

print(ans)