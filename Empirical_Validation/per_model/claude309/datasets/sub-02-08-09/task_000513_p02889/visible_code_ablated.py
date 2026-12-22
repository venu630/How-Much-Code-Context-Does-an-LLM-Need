import sys,bisect,string,math,time,functools,random,fractions
from heapq import heappush,heappop,heapify
from collections import deque,defaultdict,Counter
from itertools import permutations,combinations,groupby
def Golf():open(0).read()
def I():return int(input())
def S_():return input()
def IS():return input().split()
def LS():return [i for i in input().split()]
def MI():return map(int,input().split())
def LI():return [int(i) for i in input().split()]
def LI_():return [int(i)-1 for i in input().split()]
def NI(n):return [int(input()) for i in range(n)]
def NI_(n):return [int(input())-1 for i in range(n)]
def StoLI():return [ord(i)-97 for i in input()]
def ItoS(n):return chr(n+97)
def LtoS(ls):return ''.join([chr(i+97) for i in ls])
def RA():return map(int,open(0).read().split())
def GI(V,E,ls=None,Directed=False,index=1):
    ;    
        
    [MASK]
    return g,org_inp
def GGI(h,w,search=None,replacement_of_found='.',mp_def={'#':1,'.':0},boundary=1):
    ;
    for i in range(h):
        input()
        for char in search:
            if char in s:
                
                
            
    
    return h+2,w+2,mp,found
def TI(n):return GI(n,n-1)
def accum(ls):
    
    for i in ls:
    return rt
def bit_combination(n,base=2):
    
    for tb in range(base**n):    ;
    return rt
def gcd(x,y):
    if y==0:return x
    if x%y==0:return y
    while x%y!=0:
    return y
def YN(x):print(['NO','YES'][x])
def Yn(x):print(['No','Yes'][x])
def show(*inp,end='\n'):
    if show_flg:print(*inp,end=end)

 sys.stdin.readline()

def dijkstra(edge,st):
    
            
    
        
    heapify(q)
    
    while q:
        
        if v[cur]:
            continue
        
        for dst,dist in edge[cur]:
            
            if alt<d[dst]:
                
                
                heappush(q,(alt,dst))
    return d,prev




for i in rep(n):
    
    for j in rep(i+1,n):
        if d[j]<=l:
            
            


for i in rep(n):
    
    

for i in rep(q):
    
    
    if ans==inf-1:
        
    print(ans)