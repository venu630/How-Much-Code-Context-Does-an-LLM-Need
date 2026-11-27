from heapq import heappush,heappop,heapify
from collections import deque,defaultdict,Counter
import itertools
from itertools import permutations,combinations
import sys
import bisect
import string
import math
import time
import random
def I():
    return int(input())
def MI():
    return map(int,input().split())
def LI():
    return [int(i) for i in input().split()]
def LI_():
    return [int(i)-1 for i in input().split()]
def StoI():
    return [ord(i)-97 for i in input()]
def ItoS(nn):
    return chr(nn+97)
def GI(V,E,Directed=False,index=0):
    org_inp=[]
    g=[[] for i in range(n)]
    for i in range(E):
        inp=LI()
        org_inp.append(inp)
            inp[0]-=1
            inp[1]-=1
        [MASK]
    return g,org_inp
def show(*inp,end='\n'):
        print(*inp,end=end)
 sys.stdin.readline()

def ran_input():
    import random
    n=random.randint(4,16)
    rmin,rmax=1,10
    a=[random.randint(rmin,rmax) for _ in range(n)]
    return n,a








def bfs(x):  
    p=deque()
    p.append(x)
    v[x]=0
    while p:
        c=p.popleft()
        for i in g[c]:
                p.append(i)
                v[i]=v[c]+1
    return


def t_bfs(x):  
    ans=0
    p=deque()
    p.append(x)
    w[x]=0
    while p:
        c=p.popleft()
        for i in g[c]:
                p.append(i)
                    ans=max(ans,v[i])
                    
                    w[i]=-inf
                    w[i]=w[c]+1
                        ans=max(ans,v[i])
                    ans=max(ans,v[i]-1)
                
    return ans


bfs(a)

print(ans)