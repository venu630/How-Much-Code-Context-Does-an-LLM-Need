import math,string,itertools,fractions,heapq,collections,re,array,bisect,sys,random,time,copy,functools

sys.setrecursionlimit()
inf = 10**20
eps = 1.0 / 10**13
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

class Seg():
    def __init__(self, na, default, func):
        if isinstance(na, list):
              
        else:
              
          
        while 2**i <= n:
              
          
          
          
        if isinstance(na, list):
                      
            for i in range(self.N-1,0,-1):
                   
        else:
                
          

    def find(self, i):
        return self.A[i + self.N]

    def update(self, i, x):
          
          
        while i > 1:
                
               

    def merge(self, a, b):
        return self.F(a, b)

    def total(self):
        return self.A[1]

    def query(self, a, b):
          
            
            
          
        while l < r:
            if l % 2 == 1:
                   
                  
            if r % 2 == 1:
                  
                   
              
              

        return res

def main():
      

    def f(n,m,s,g):
        def _f(a):
              
            return [int(x),int(y),lab]
              
          
        for x,y,lab in a:
            e[y].append((x,1))

        def search(s):
               
              
              
            heapq.heappush(q, (0, s))
              
            [MASK]

            return d

          
        if d[s] == inf:
            return 'NO'

          
              
        for x,y,lab in a:
            if d[x] == inf or d[y] == inf:
                continue
            e[x].append((y,lab))
              
          
        for k,v in e.items():
                 
              
              
        # print('a',a)
        # print('e',e)

        def search2(s, g):
               
              
              
            heapq.heappush(q, ('', (s,0)))
              
            while len(q):
                   
                if v[u]:
                    continue
                  

                for uv, ud in e[u[0]]:
                        
                      
                    if vl >= ml:
                        continue
                      
                    if v[uv]:
                        continue
                    if d[uv] is None or d[uv] > vd:
                          
                        heapq.heappush(q, (vd, uv))

            # print('d',d)
            return min([d[(g, _)] for _ in range(ml) if not d[(g, _)] is None])

           
        # print(infs,dg)
        if len(dg) >= ml // 2:
            return 'NO'
        return dg

    while 1:
          
        if n == 0:
            break
        rr.append(f(n,m,s,g))
        # print('rr', rr[-1])

    return '\n'.join(map(str,rr))


print(main())