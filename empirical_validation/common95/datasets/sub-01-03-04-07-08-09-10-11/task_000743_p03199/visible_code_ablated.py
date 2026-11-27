             
         
        
        
         
        
         
        
        
        
        [MASK]
        
            
            
         
         
        
         
         
        
        
        for i in range(N):
                
         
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
        
        uf.freeze(,c)
            uf.unite(,)
            
            
        
            
            uf.freeze(,check)
            
            
            
            
            
                uf.in_ans(0)
diag=set([])
for i in range(N):
    
        diag.add(uf.find_root(i))
dddd=len(diag)
mod=998244353
print(pow(2,free+co+t+dddd,mod)*uf.get_ans())
