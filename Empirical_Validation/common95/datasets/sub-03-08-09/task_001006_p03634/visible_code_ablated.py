import sys,bisect,string,math,time,functools,random
from heapq import heappush,heappop,heapify
from collections import deque,defaultdict,Counter
from itertools import permutations,combinations,groupby
open(0)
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
    
    for tb in range(n**k):
            ;
    return rt
    if show_flg:print(*inp,end=end)

YN=['YES','NO'];Yn=['Yes','No']
mo=10**9+7
inf=float('inf')
l_alp=string.ascii_lowercase
input=lambda: sys.stdin.readline().rstrip()

        
        
        
        self.fact(n)
        for i in range(1,n+1):
            
            
            
        
        for i in range(1,n):
            
        return
    
        return self.fac[n]
        
        return self.inv[n]

        if y<0 or y>x:
            return 0
        return self.fac[x]*self.inv[x-y]*self.inv[y]%mo

show_flg=False
show_flg=True





        
        
        
        
        
        
        for i in range(n):
            
        for i in range(self.num-2,-1,-1):
            
    
          
          
        while k:
              
              
        
        
    
        if lazy[k]!=0:
            
            if(r-l>1):
                
                

        
        
        if q<=p:
            return self.ide_ele
          
          
        
        while q-p>1:
            if p&1 == 0:
                  
            if q&1 == 1:
                  
                  
              
              
        if p == q:
              
        else:
              
        return res
    
        if q<=p:
            return self.ide_ele
          
          
        
        while q-p>1:
            if p&1 == 0:
                  
            if q&1 == 1:
                  
                  
              
              
        if p == q:
              
        else:
              
        return res


        
        return str(rt)

        if init:
            self.stdin(inp_size)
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

        
        q.append((,x))
        
        
        
        while q:
            
            et.append(ce)
            for nb,d in self.edges[ce]:
                if v[nb]==None:
                    q.append((nb,ce))
                    q.append((ce,nb))
                    
           
        for i,j in enumerate(et):
            if vid[j][0]==-1:
                
            else:
                
        return v,et,vid
    
        
        for i,j in enumerate(et):
            self.st.update(i,j)
        
        return
    
        if self.LCA_init_stat==False:
            
            self.LCA_init(depth,et)
        return self.st.query(x,y+1)


n=I()
tr=Tree(n)

q,k=LI()
v=tr.dfs(k-1)
for i in range(q):
    
    print(v[x]+v[y])