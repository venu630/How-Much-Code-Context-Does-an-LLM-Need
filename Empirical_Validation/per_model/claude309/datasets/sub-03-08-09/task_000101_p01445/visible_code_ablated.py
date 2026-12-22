import sys
readline = sys.stdin.readline
write = sys.stdout.write
from string import digits

from collections import deque
          
              

            
              
        self.G[fr].append(forward)
        self.G[to].append(backward)

            
              
        self.G[v1].append(edge1)
        self.G[v2].append(edge2)

            
          
          
          
        while deq:
              
                
            for w, cap, _ in G[v]:
                if cap and level[w] is None:
                      
                    deq.append(w)
        return level[t] is not None

        if v == t:
            return f
          
        for e in self.it[v]:
                
            if cap and level[v] < level[w]:
                     
                if d:
                      
                      
                    return d
        return 0

          
            
          
        while self.bfs(s, t):
               
              
            while f:
                    
                  
        return flow

        
      
      
    while 1:
        if S[cur] in digits:
              
            while S[cur] in digits:
                    
                   
        else:
              
        [MASK]
          
        if S[cur] != '+':
            break
           
    return E

        readline()
    if N == 0:
        return False
      
          
    for i in range(M):
            readline()
          ;   
           
        for j in range(L+1):
            if poly[j] > 0:
                ds[j].add_multi_edge(u, v, poly[j], poly[j])
      
      
    for j in range(L+1):
           
          
          
    for j in range(L-1, -1, -1):
          
          
          
          
          
        for v in range(N):
            for w, cap, _ in G[v]:
                if cap:
                      
        for v in range(N):
            for w in range(N):
                if E[v][w]:
                    d.add_edge(v, w, INF)
           
          
      
    if res[0] > 0:
        ans.append(str(res[0]))
    if res[1] > 0:
        ans.append((  ) if    else "x")
    for i in range(2, L+1):
        if res[i] > 0:
            ans.append((   ) if    else (  ))
    if not ans:
        ans.append("0")
    ans.reverse()
    write("+".join(ans))
    write("\n")
    return True
while solve():
    ...