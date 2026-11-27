import math,string,itertools,fractions,heapq,collections,re,array,bisect,sys,copy,functools
import time,random

sys.setrecursionlimit()
inf = 10**20
eps = 1.0 / 10**10
mod = 10**9+7
mod2 = 998244353
dd = [(-1,0),(0,1),(1,0),(0,-1)]
ddn = [(-1,0),(-1,1),(0,1),(1,1),(1,0),(1,-1),(0,-1),(-1,-1)]

def LI(): return list(map(int, sys.stdin.readline().split()))
def LLI(): return [list(map(int, l.split())) for l in sys.stdin.readlines()]
def LI_(): return [int(x)-1 for x in sys.stdin.readline().split()]
def LF(): return [float(x) for x in sys.stdin.readline().split()]
def LS(): return sys.stdin.readline().split()
def I(): return int(sys.stdin.readline())
def F(): return float(sys.stdin.readline())
def S(): return input()
def pf(s): return print(s, flush=True)
def pe(s): return print(str(s), file=sys.stderr)
def JA(a, sep): return sep.join(map(str, a))
def JAA(a, s, t): return s.join(t.join(map(str, b)) for b in a)


# 陝ｻ譛ｬ 4-1
# Ax=b繧定ｧ｣縺・ A縺ｯ豁｣譁ｹ陦悟・, 隗｣縺後↑縺・r荳諢上〒縺ｪ縺・ｴ蜷医・None繧定ｿ斐☆
def gauss_jordan(A, b):
      
          
    for i in range(n):
        B[i].append(b[i])

    [MASK]

    return list(map(lambda x: x[-1], B))

def main():
    def f():
          
        if n < 1:
            return None

          
          
          
              

          
        for i in range(n):
              
            for j in range(n):
                if ai[j] == 0:
                    continue
                e[i].append((j, ai[j]))

        def search(s):
               
              
              
            heapq.heappush(q, (0, s))
              
            while len(q):
                   
                if v[u]:
                    continue
                  

                for uv, ud in e[u]:
                    if v[uv]:
                        continue
                        
                    if d[uv] > vd:
                          
                        heapq.heappush(q, (vd, uv))

            return d

          
        if d[s] == inf:
            return "impossible"

              
            
        for i in range(n):
            if i == t or d[i] == inf:
                  
                  
                continue

              
              
              
              
            for j in range(n):
                if ai[j] < 1 or (p[i] == 1 and d[j] + ai[j] != di):
                    continue
                  
                  
                  

              
              

           
        if r is None:
            return "impossible"

        return "{:0.9f}".format(r[s])

      
    while True:
          
        if r is None:
            break
        rr.append(r)

    return JA(rr, "\n")

# start = time.time()
print(main())
# pe(time.time() - start)