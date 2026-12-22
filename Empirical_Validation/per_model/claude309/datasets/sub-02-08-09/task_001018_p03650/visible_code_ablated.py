import sys
from itertools import chain

def scc(Edge):
      
          
    for vn in range(N):
        for vf in Edge[vn]:
            Edgeinv[vf].append(vn)
    
      
          
      
    for st in range(N):
        if not used[st]:
               
            [MASK]
      
      
      
    for st in order[::-1]:
        if not used[st]:
              
              
              
              
            while stack:
                  
                for vf in Edgeinv[vn]:
                    if not used[vf]:
                          
                          
                        stack.append(vf)
      
          
    for i in range(N):
        components[res[i]].append(i)
          
      
    for vn in range(N):
          
        for vf in Edge[vn]:
              
            if tn != tf and tn*M + tf not in teset:
                teset.add(  )
                tEdge[tn].append(tf)
    return res, components, tEdge

  readline()
     readline()

for i in range(N):
    Edge[P[i]].append(i)


assert    ,''
for vn in Lord:
    if not R[vn]:
        break
        
      
    for vf in Edge[vn]:
        if val[vf] < lvn:
              
    
    for k in range(lvn):
        if not res[k]:
              
            break

for vf in Edge[st]:
    if val[vf] is None:
        continue
    if val[vf] < lst:
          
for k in range(lst):
    if not res[k]:
        mc.append(k)

while vn is not None:
    for vf in Edge[vn]:
        if R[vf]:
            continue
        if vf == st:
              
        else:
            Ls.append(vf)
              

Ls.reverse()

for idx in range(2):
      
      
    for vn in Ls:
          
          
        for vf in Edge[vn]:
            if vc[vf] < lvn:
                  
        
        for k in range(lvn):
            if not res[k]:
                  
                break
    
    for vn in range(N):
        for vf in Edge[vn]:
            if vc[vn] == vc[vf]:
                break
        else:
            continue
        break
    else:
          
        break
print('POSSIBLE' if ans else 'IMPOSSIBLE')