    N=len(Edge)
    Edgeinv= [[]for _ in range(N)]
            Edgeinv[vf].append(vn)
    used= [False]*N
    dim= [len(Edge[i])for i in range(N)]
    order= []
        if not used[st]:
            stack= [st,0]
            [MASK]
    res= [None]*N
    used= [False]*N
    cnt=-1
        if not used[st]:
            cnt+=1
            stack= [st]
            res[st]=cnt
            used[st]=True
                vn=stack.pop()
                    if not used[vf]:
                        used[vf]=True
                        res[vf]=cnt
                        stack.append(vf)
    M=cnt+1
    components= [[]for _ in range(M)]
        components[res[i]].append(i)
    tEdge= [[]for _ in range(M)]
    teset=set()
        tn=res[vn]
            tf=res[vf]
            if tn != tf and tn*M + tf not in teset:
                teset.add(tn*M+tf)
                tEdge[tn].append(tf)
     
readline()
 readline()
    Edge[P[i]].append(i)
assert len(Com[0])>1,''
    if not R[vn]:
        
    lvn=len(Edge[vn])+1
    res= [0]*lvn
        if val[vf] < lvn:
            res[val[vf]]+=1
        if not res[k]:
            val[vn]=k
            
    if val[vf] is None:
        
    if val[vf] < lst:
        res[val[vf]]+=1
    if not res[k]:
        mc.append(k)
        if R[vf]:
            
        if vf == st:
            vn=None
        else:
            Ls.append(vf)
            vn=vf
Ls.reverse()
    vc=val[:]
    vc[st]=mc[idx]
        lvn=len(Edge[vn])+1
        res= [0]*lvn
            if vc[vf] < lvn:
                res[vc[vf]]+=1
            if not res[k]:
                vc[vn]=k
                
            if vc[vn] == vc[vf]:
                
            
        
        ans=True
        
print('POSSIBLE' if ans else 'IMPOSSIBLE')