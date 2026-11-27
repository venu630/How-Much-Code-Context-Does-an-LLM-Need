import sys,bisect,string,math,time,functools,random,fractions
from heapq import heappush,heappop,heapify
from collections import deque,defaultdict,Counter
from itertools import permutations,combinations,groupby
rep=range
open(0).read()
return int(input())
return input()
return input().split()
return [i for i in input().split()]
return map(int,input().split())
return [int(i) for i in input().split()]
return [int(i)-1 for i in input().split()]
return [int(input()) for i in range(n)]
return [int(input())-1 for i in range(n)]
return [ord(i)-97 for i in input()]
return chr(n+97)
return ''.join([chr(i+97) for i in ls])
return map(int,open(0).read().split())
    ;    
        
    [MASK]
    return g,org_inp
    ;
    for i in range(h):
        input()
        for char in search:
            if char in s:
                
                
            
    
    return h+2,w+2,mp,found
return GI(n,n-1)
    
    for i in ls:
    return rt
    
    for tb in range(base**n):    ;
    return rt
    if y==0:return x
    if x%y==0:return y
    while x%y!=0:
    return y
print(['NO','YES'][x])
print(['No','Yes'][x])
    if show_flg:print(*inp,end=end)

mo=10**9+7
inf=float('inf')
FourNb=[(-1,0),(1,0),(0,1),(0,-1)];EightNb=[(-1,0),(1,0),(0,1),(0,-1),(1,1),(-1,-1),(1,-1),(-1,1)];compas=dict(zip('WENS',FourNb));cursol=dict(zip('LRUD',FourNb))
l_alp=string.ascii_lowercase
read=sys.stdin.buffer.read
readline=sys.stdin.buffer.readline
input=lambda: sys.stdin.readline().rstrip()

    
            
    
        
    heapify(q)
    
    while q:
        
        if v[cur]:
            continue
        
        for dst,dist in edge[cur]:
            
            if alt<d[dst]:
                
                
                heappush(q,(alt,dst))
    return d,prev


show_flg=False
show_flg=True
ans=0

n,m,l=LI()
e_gas,_=GI(n,m)

d_gas=[]
g=[[]for i in rep(n)]
for i in rep(n):
    
    for j in rep(i+1,n):
        if d[j]<=l:
            
            


dist=[]
for i in rep(n):
    
    

q=I()
for i in rep(q):
    
    
    if ans==inf-1:
        
    print(ans)