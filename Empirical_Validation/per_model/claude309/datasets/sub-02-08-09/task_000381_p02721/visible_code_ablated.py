import sys
import math
from collections import defaultdict
from bisect import bisect_left, bisect_right

sys.setrecursionlimit()
def input():
    return sys.stdin.readline()[:-1]


def I(): return int(input())
def LI(): return list(map(int, input().split()))
def LIR(row,col):
    if row <= 0:
        return [[] for _ in range(col)]
    elif col == 1:
        return [I() for _ in range(row)]
    else:
              
        return map(list, zip(*read_all))


  input()

for i in range(N):
    if S[i] == 'o':
        ok.append(i)

for i in range(1,N):
    [MASK]

for i in range(N-1)[::-1]:
    if S[i] == 'o':
        if dp2[i+1] == 0:
              
        else:
            if i+C+1 <= N-1:
                  
            else:
                  
    else:
          

for i in range(N):
    if dp[i] != now:
        left.append(i)
          
for i in range(N)[::-1]:
    if dp2[i] != now:
        right.append(i)
          

for i in range(N):
    if S[i] == 'o':
          
        if p < len(ok):
              

for i in range(N):
    if S[i] == 'o':
          
        if p < len(ok):
              

for i in range(N):
      
      
    if p1 == -1:
        if p2 == len(right):
              
        else:
              
    else:
        if p2 == len(right):
              
        else:
              
              
            if v1 == v2:
                  
            elif v2-v1 >= C+1:
                  
            else:
                  
                if nex == -1:
                      
                elif nex == i:
                      
                    if right == -1:
                          
                    else:
                          
                else:
                      
    if num < K:
        ans.append(i)

for a in ans:
    print(a+1)