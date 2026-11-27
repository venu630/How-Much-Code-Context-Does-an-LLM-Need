import sys,bisect,string,math,time,functools,random,fractions
from heapq import heappush,heappop,heapify
from collections import deque,defaultdict,Counter
from itertools import permutations,combinations,groupby
open(0).read()
return int(input())
return input()
return input().split()
return [i for i in input().split()]
return [int(i) for i in input().split()]
return [int(i)-1 for i in input().split()]
return [int(input()) for i in range(n)]
return [int(input())-1 for i in range(n)]
return [ord(i)-97 for i in input()]
return chr(n+97)
return ''.join([chr(i+97) for i in ls])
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
    
    for tb in range(base**n):    ;
    return rt
    if y==0:return x
    if x%y==0:return y
    while x%y!=0:
    return y
    if show_flg:print(*inp,end=end)
 
YN=['YES','NO'];Yn=['Yes','No']
mo=10**9+7
inf=float('inf')
FourNb=[(-1,0),(1,0),(0,1),(0,-1)];EightNb=[(-1,0),(1,0),(0,1),(0,-1),(1,1),(-1,-1),(1,-1),(-1,1)];compas=dict(zip('WENS',FourNb));cursol=dict(zip('LRUD',FourNb))
l_alp=string.ascii_lowercase
read=sys.stdin.buffer.read
readline=sys.stdin.buffer.readline
input=lambda: sys.stdin.readline().rstrip()

        
        
        if init:
            if ls==None:
                self.stdin(inp_size,index=index)
            else:
                
                
        return
 
        if inp_size==None:
            input()
        else:
            
        
        return
    
        
        
        return
 
        return  str(self.edges)
 
        
        q.append(x)
        
        
        while q:
            
            for nb,d in self.edges[c]:
                if v[nb]==-1:
                    q.append(nb)
                    
        return v
 
        
        q.append(x)
        
        
        
        
        
        
        
        while q:
            
            if c<0:
                
            else:
                
                for nb,d in self.edges[ce]:
                    if self.depth[nb]==None:
                        q.append()
                        q.append(nb)
                        
            self.ETtable.append(ce)
            self.ETdepth.append(self.depth[ce])
            if self.ETin[ce]==-1:
                
            else:
                
            
        return
    
        self.EulerTour(root)
        
        
        return
    
        if self.LCA_init_stat==False:
            self.LCA_init(root)
        
        
        
        
        
        return self.ETtable[id_of_min_dep_in_et]
 

        
        
        
        
        
        
        
        
        for i in range(2,self.size+1):
            
 
        for i in range(self.N0):
                
                    
            
            
    
        if r>self.size:
        
        return self.func(self.table[N][l],self.table[N][max(0,r-(1<<N))])
    
        if r>self.size:
        
        
        if self.table[0][a]==self.func(self.table[N][l],self.table[N][max(0,r-(1<<N))]):
            
        return b
    
        return str(self.table[0])
 
        for i in self.table:
            print(*i)

    
            
    
        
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



n,m=LI()
g,ip=GI(n,m)

     
    
    q.append(x)
    
    
    while q:
        
        for nb,d in g[c]:
            if v[nb]==-1:
                q.append(nb)
                
                if v[nb]<=0:
                    0
    for a,b,s in ip:
        
        
        if v[a]+v[b]!=s:
            0
    return v

v0=check(0,0)
print(v0)
v1=check(0,1)
print(v1)

print([j-i for i,j in zip(v0,v1)])

show(g)