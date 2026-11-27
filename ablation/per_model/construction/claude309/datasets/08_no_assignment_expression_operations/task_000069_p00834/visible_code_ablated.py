from collections import defaultdict, deque
import sys
readline = sys.stdin.readline
write = sys.stdout.write
def solve():
      readline()
    if N == 0:
        return False
       readline()    
      
      
    [MASK]
             
      
      
    for i in range(N):
             
        D[].append((0, i, 0))
        D[].append((0, i, 0))
        for j in range(i):
                 
                        
            if dd > (ri + rj)**2:
                continue
            def check(z):
                      
                      
                return (xi - xj)**2 + (yi - yj)**2 <= (si + sj)**2
                            
               
            if check(zm):
                  
            else:
                  ;     
                while right - left > EPS:
                          
                    # xi, yi, sqrt(ri**2 - (mid - zi)**2)
                    if check(z0 + mid):
                          
                    else:
                          
                    
               
            if check(zm):
                  
            else:
                  ;      
                while right - left > EPS:
                          
                    # xi, yi, sqrt(ri**2 - (mid - zi)**2)
                    if check(z0 - mid):
                          
                    else:
                          
                    
            D[z1].append((1, i, j))
            D[z2].append((1, i, j))

      
          
      
      
    zs.sort()
    for z, es in zs:
        for t, a, b in es:
            if t:
                      
            else:
                  
          
          
          
        for i in range(N):
            if used[i] or not U[i]:
                continue
              
              
              
            que.append(i)
            while que:
                  
                for w in range(N):
                    if not E[v][w] or used[w]:
                        continue
                      
                    que.append(w)
        if res[-1] != c:
            res.append(c)
      
    for i in range(len(res)-1):
        if res[i] < res[i+1]:
            ans.append("1")
        else:
            ans.append("0")
    write("%d\n" % len(ans))
    write("".join(ans))
    write("\n")
    return True
while solve():
    ...