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
    return int(input())
    return map(int,input().split())
    return [int(i) for i in input().split()]
    return [int(i)-1 for i in input().split()]
    return [ord(i)-97 for i in input()]
    return chr(nn+97)
    
        
    for i in range(E):
        
        org_inp.append(inp)
        if index==0:
            
            
        [MASK]
    return g,org_inp
    if show_flg:
        print(*inp,end=end)
YN=['Yes','No']
mo=10**9+7
inf=float('inf')
l_alp=string.ascii_lowercase
u_alp=string.ascii_uppercase
ts=time.time()
input=lambda: sys.stdin.readline().rstrip()

    import random
    
    
        
    return n,a

show_flg=False
show_flg=True

ans=0

n,t,a=LI_()
n+=1
g,c=GI(n,n-1)




v=[-1]*(n)


    
    p.append(x)
    
    while p:
        
        for i in g[c]:
            if v[i]==-1:
                p.append(i)
                
    return

w=[-1]*(n)


    
    
    p.append(x)
    
    while p:
        
        for i in g[c]:
            if w[i]==-1:
                p.append(i)
                if w[c]+1==v[i]:
                    
                if w[c]+1>=v[i]:
                    
                    
                else:
                    
                if (w[c]+1-v[i])%2==0:
                        
                else:
                    
                
    return ans


bfs(a)
ans=t_bfs(t)

print(ans)