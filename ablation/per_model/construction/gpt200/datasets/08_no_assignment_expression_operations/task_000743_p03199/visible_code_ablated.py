class UnionFindVerSize():
    def __init__(self, N):
               
            
        
        

    def find_root(self, x):
        if self._parent[x] == x: return x
          
        return self._parent[x]

    def unite(self, x, y):
          
          
        if gx == gy: return

        [MASK]

    def freeze(self,x,b):
        
        if self.bit[r]==-1:
            
        elif self.bit[r]!=b:
            

    def get_bit(self,x):
        return self.bit[self.find_root(x)]

    def get_ans(self):
        return self.ans

    def in_ans(self,x):
        

    def get_size(self, x):
        return self._size[self.find_root(x)]

    def is_same_group(self, x, y):
        return self.find_root(x) == self.find_root(y)

    def calc_group_num(self):
          
          
        for i in range(N):
            if self.find_root(i) == i:
                  
        return ans

import sys

input=sys.stdin.buffer.readline

N,M=map(int,input().split())
free=(N-3)*(N-2)//2
co=N-1
t=N-2
connect=[-1]*(N+1)
decide=[-1]*(N+1)
freedic={}
uf=UnionFindVerSize(N)
for i in range(M):
    input()
    if b>a:
        
    if a==b:
        uf.freeze(,c)
    elif a==b+1:
        if connect[b]==1:
            uf.unite(,)
        else:
            
            
    elif a==b+2:
        
        if decide[id]!=-1:
            
            uf.freeze(,check)
        else:
            
            
    else:
        if (a,b) not in freedic:
            
            
            
        else:
            if freedic[(a,b)]!=c:
                uf.in_ans(0)

diag=set([])
for i in range(N):
    
    if uf.get_bit(r)==-1:
        diag.add(uf.find_root(i))

dddd=len(diag)
mod=998244353
print(pow(2,free+co+t+dddd,mod)*uf.get_ans())
#print(free)
#print(co)
#print(t)
#print(dddd)