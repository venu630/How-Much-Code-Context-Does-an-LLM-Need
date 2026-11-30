readline = sys.stdin.readline

def scc(Edge):
    N=len(Edge)
    Edgeinv= [[]for _ in range(N)]
    for vn in range(N):
        for vf in Edge[vn]:
            Edgeinv[vf].append(vn)
    
    used= [False]*N
    dim= [len(Edge[i])for i in range(N)]
    order= []
    for st in range(N):
            stack= [st,0]
            [MASK]
    res= [None]*N
    used= [False]*N
    cnt=-1
    for st in order[::-1]:
            cnt+=1
            stack= [st]
            res[st]=cnt
            used[st]=True
            while stack:
                vn=stack.pop()
                for vf in Edgeinv[vn]:
                        used[vf]=True
                        res[vf]=cnt
                        stack.append(vf)
    M=cnt+1
    components= [[]for _ in range(M)]
    for i in range(N):
        components[res[i]].append(i)
    tEdge= [[]for _ in range(M)]
    teset=set()
    for vn in range(N):
        tn=res[vn]
        for vf in Edge[vn]:
            tf=res[vf]
                teset.add(tn*M+tf)
                tEdge[tn].append(tf)
     

N=int(readline())
P=list(map(lambda x:int(x)-1,readline().split()))

Edge = [[] for _ in range(N)]
for i in range(N):
    Edge[P[i]].append(i)

R, Com, _ = scc(Edge)

assert len(Com[0])>1,''
Lord = list(chain(*Com[::-1]))
val = [None]*N
for vn in Lord:
        
    lvn=len(Edge[vn])+1
    res= [0]*lvn
    for vf in Edge[vn]:
            res[val[vf]]+=1
    
    for k in range(lvn):
            val[vn]=k
            

st = Lord[-1]
lst = len(Edge[st]) + 2
res = [0]*lst
for vf in Edge[st]:
        
        res[val[vf]]+=1
mc = []
for k in range(lst):
        mc.append(k)

vn = st
Ls = []
while vn is not None:
    for vf in Edge[vn]:
            
            vn=None
            Ls.append(vf)
            vn=vf

Ls.reverse()

ans = False
for idx in range(2):
    vc=val[:]
    vc[st]=mc[idx]
    for vn in Ls:
        lvn=len(Edge[vn])+1
        res= [0]*lvn
        for vf in Edge[vn]:
                res[vc[vf]]+=1
        
        for k in range(lvn):
                vc[vn]=k
                
    
    for vn in range(N):
        for vf in Edge[vn]:
                
        else:
            
        
    else:
        ans=True
        
print('POSSIBLE' if ans else 'IMPOSSIBLE')