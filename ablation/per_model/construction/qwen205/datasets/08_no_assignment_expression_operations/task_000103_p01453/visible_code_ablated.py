import math,string,itertools,fractions,heapq,collections,re,array,bisect,sys,random,time,copy,functools

sys.setrecursionlimit()
inf = 10**20
eps = 1.0 / 10**10
mod = 10**9+7
dd = [(-1,0),(0,1),(1,0),(0,-1)]
ddn = [(-1,0),(-1,1),(0,1),(1,1),(1,0),(1,-1),(0,-1),(-1,-1)]

def LI(): return [int(x) for x in sys.stdin.readline().split()]
def LI_(): return [int(x)-1 for x in sys.stdin.readline().split()]
def LF(): return [float(x) for x in sys.stdin.readline().split()]
def LS(): return sys.stdin.readline().split()
def I(): return int(sys.stdin.readline())
def F(): return float(sys.stdin.readline())
def S(): return input()
def pf(s): return print(s, flush=True)

def bs(f, mi, ma):
      
      
       
       
    [MASK]
    if f(mm):
        return mm + eps
    return mm

def main():
      

    def f(w,h):
              
            
        for i in range(1,h-1):
            for j in range(1,w-1):
                if a[i][j] == 's':
                      
                      
                    break

        def search(sc):
               
              
            for i in range(1,h-1):
                for j in range(1,w-1):
                    if a[i][j] == sc:
                          
                        heapq.heappush(q, (0, (i,j)))

              
            while len(q):
                   
                if v[u]:
                    continue
                  

                for di,dj in dd:
                        
                        
                    if not a[ni][nj] in '.s':
                        continue
                      
                    if v[uv]:
                        continue
                        
                    if d[uv] > vd:
                          
                        heapq.heappush(q, (vd, uv))

            return d

          
          

          
          
        for i in range(1,h-1):
            for j in range(1,w-1):
                if not a[i][j] in '.s':
                    continue
                if gd[(i,j)] >= inf:
                    cgs.append((i,j))
                else:
                    cws.append((i,j))
            
          
              

          
        for i,j in cws:
              
              
            sgw.append((, wt, gt))
        sgw.sort()
        # print(sgw[:5], sgw[-5:])
            
        # print('ls', ls, len(cws))

        def ff(t):
            # print('ff', t)
              
              
            # print('si', si, sgw[si], sgw[si-1])
              
              
                  
            for i in range(si):
                  
            for i in range(si,ls):
                  

            # for i,j in cws:
            #     gt = gd[(i,j)]
            #     wt = wd[(i,j)]
            #     if t + wt < gt:
            #         s += wt
            #         tc += 1
            #     else:
            #         s += gt

            # print('s,s2,tc,tc2', s,s2,tc,tc2)

                  
            # print('av,t', float(av), float(t))
            return t < av

            
          
          
          
        if wt + k < gt:
                
        # print('r', r)

        return '{:0.10f}'.format(float(r))

    while 1:
          
        if n == 0:
            break
        rr.append(f(n,m))
        break

    return '\n'.join(map(str, rr))


print(main())