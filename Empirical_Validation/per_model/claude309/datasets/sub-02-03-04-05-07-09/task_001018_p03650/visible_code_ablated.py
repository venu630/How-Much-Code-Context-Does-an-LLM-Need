import sys
from itertools import chain

    N = len(Edge)
    Edgeinv = [[] for _ in range(N)]
            Edgeinv[vf].append(vn)
    
    used = [False]*N
    dim = [len(Edge[i]) for i in range(N)]
    order = []
            stack = [st, 0]
            [MASK]
    res = [None]*N
    used = [False]*N
    cnt = -1
            cnt += 1
            stack = [st]
            res[st] = cnt
            used[st] = True
                vn = stack.pop()
                        used[vf] = True
                        res[vf] = cnt
                        stack.append(vf)
    M = cnt+1
    components = [[] for _ in range(M)]
        components[res[i]].append(i)
    tEdge = [[] for _ in range(M)]
    teset = set()
        tn = res[vn]
            tf = res[vf]
                teset.add(tn*M + tf)
                tEdge[tn].append(tf)
       

  readline()
     readline()

    Edge[P[i]].append(i)


assert len(Com[0]) > 1 ,''
        
    lvn = len(Edge[vn]) + 1
    res = [0]*lvn
            res[val[vf]] += 1
    
            val[vn] = k
            

        
        res[val[vf]] += 1
        mc.append(k)

            
            vn = None
            Ls.append(vf)
            vn = vf

Ls.reverse()

    vc = val[:]
    vc[st] = mc[idx]
        lvn = len(Edge[vn])+1
        res = [0]*lvn
                res[vc[vf]] += 1
        
                vc[vn] = k
                
    
                
            
        
        ans = True
        
print('POSSIBLE' if ans else 'IMPOSSIBLE')