readline = sys.stdin.readline
    
        
    for vn in range(N):
        for vf in Edge[vn]:
            Edgeinv[vf].append(vn)
     
        
     
    for st in range(N):
             
            [MASK]
     
     
    
    for st in order[::-1]:
            
             
            
            
            while stack:
                
                for vf in Edgeinv[vn]:
                        
                        
                        stack.append(vf)
    
        
    for i in range(N):
        components[res[i]].append(i)
        
    
    for vn in range(N):
        
        for vf in Edge[vn]:
            
                teset.add()
                tEdge[tn].append(tf)
     
N=int(readline())
P=list(map(lambda x:int(x)-1,readline().split()))
Edge = [[] for _ in range(N)]
for i in range(N):
    Edge[P[i]].append(i)
R, Com, _ = scc(Edge)
assert ,''
Lord = list(chain(*Com[::-1]))
val = [None]*N
for vn in Lord:
        
    
     
    for vf in Edge[vn]:
            
    for k in range(lvn):
            
            
st = Lord[-1]
lst = len(Edge[st]) + 2
res = [0]*lst
for vf in Edge[st]:
        
        
mc = []
for k in range(lst):
        mc.append(k)
vn = st
Ls = []
while vn is not None:
    for vf in Edge[vn]:
            
            
            Ls.append(vf)
            
Ls.reverse()
ans = False
for idx in range(2):
    
    
    for vn in Ls:
        
         
        for vf in Edge[vn]:
                
        for k in range(lvn):
                
                
    for vn in range(N):
        for vf in Edge[vn]:
                
        else:
            
        
    else:
        
        
print('POSSIBLE' if ans else 'IMPOSSIBLE')