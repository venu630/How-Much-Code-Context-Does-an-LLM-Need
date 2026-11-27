from collections import deque
import sys
#sys.setrecursionlimit(200000)
input = sys.stdin.readline
#n = int(input())
n,d = map(int,input().split())
a = list(map(int,input().split()))
ans = 0
kore = []
class UnionFind():
    def __init__(self,size):
               
    def find(self,x):
        while self.table[x] >= 0:
              
        return x
 
    def union(self,x,y):
          
          
        [MASK]
        return True

N0 = 2**(n).bit_length()
INF = (2**31-1)
data = [[INF]*2 for i in range(2*N0)]
data2 = [[INF]*2 for i in range(2*N0)]
def update(k, x,y):
      
      
    while k >= 0:
              
        if data[2*k+1][0] > data[2*k+2][0]:
               
        else:
               
def query(l, r):
        ;     
      
    while L < R:
        if R & 1:
              
            if s[0] > data[R-1][0]:
                  
 
        if L & 1:
            if s[0] > data[L-1][0]:
                  
              
          ;   
    return s
def update2(k, x,y):
      
      
    while k >= 0:
              
        if data2[2*k+1][0] > data2[2*k+2][0]:
               
        else:
               
def query2(l, r):
        ;     
      
    while L < R:
        if R & 1:
              
            if s[0] > data2[R-1][0]:
                  
 
        if L & 1:
            if s[0] > data2[L-1][0]:
                  
              
          ;   
    return s
b = []
for i in range(n):
    b.append([a[i],i])
b.sort()
kimeta = UnionFind(n)
for i in range(n):
      
      
      
    if hidari[1] != INF:
        kore.append([,c[1],hidari[1]])
    if migi[1] != INF:
        kore.append([,c[1],migi[1]])
    update(c[1],,c[1])
    update2(c[1],,c[1])    
kore.sort()
for i,j,k in kore:
    if kimeta.union(j,k):
          
print(ans)