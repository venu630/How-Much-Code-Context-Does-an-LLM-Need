from collections import defaultdict,deque
from heapq import heappush, heappop
import sys
import math
import bisect
import random
return [int(x) for x in sys.stdin.readline().split()]
return int(sys.stdin.readline())
return [list(x) for x in sys.stdin.readline().split()]
return list(sys.stdin.readline())[:-1]
    return [I() for i in range(n)]
    return [LI() for i in range(n)]
    return [S() for i in range(n)]
    return [LS() for i in range(n)]

sys.setrecursionlimit(1000000)
mod = 1000000007

      
      
      
    for y in range(h):
        for x in range(w):
            if s[y][x] == "B":
                for y_ in range(h):
                    for x_ in range(w):
                        if s[y_][x_] == "B":
                               
    print(ans)
    return


        if not s:
            return
          
          
          
        for x,y in s:
              
              
            if cro > 0:
                su.append((x,y)) 
            elif cro < 0:
                sd.append((x,y)) 

           

        if su:
              
              
            for i in range(1,len(su)):
                  
                if c*d_ < c_*d:
                      
                      
               
            k.append((tuple(p),i)) 
              
              
              
              
            for x,y in su:
                  
                  
                  
                if cro_b >= 0 and cro_c >= 0: 
                    continue
                else:
                    if cro_b < 0:
                        s1.append((x,y))
                    elif cro_c < 0:
                        s2.append((x,y))
            quickhull(l,p,s1,k,il,i) 
            quickhull(r,p,s2,k,ir,i) 

        if sd:
              
              
            for i in range(1,len(sd)):
                  
                if c*d_ < c_*d:
                      
                      
              
            k.append((tuple(p),i)) 
              
              
              
              
            for x,y in sd:
                  
                  
                  
                if cro_b <= 0 and cro_c <= 0: 
                    continue
                else:
                    if cro_b > 0:
                        s1.append((x,y))
                    elif cro_c > 0:
                        s2.append((x,y))
            quickhull(l,p,s1,k,il,i) 
            quickhull(p,r,s2,k,i,ir) 
        k.sort(key = lambda x:x[1])
        return tuple(zip(*k))[0]

    
        return a[0]*b[1]-a[1]*b[0]

    
          
          
        return (a*(p[0]-l[0])+b*(p[1]-l[1]))**2, a**2+b**2 

        return abs(x[0]-y[0])+abs(x[1]-y[1])
      
      
      
    for y in range(h):
        for x in range(w):
            if c[y][x] == "B":
                s.append([x,y])
      
    [MASK]
    return

      

    return

      

    return

      

    return

      

    return

      

    return

      

    return

      

    return

      

    return

if __name__ == "__main__":
    B()