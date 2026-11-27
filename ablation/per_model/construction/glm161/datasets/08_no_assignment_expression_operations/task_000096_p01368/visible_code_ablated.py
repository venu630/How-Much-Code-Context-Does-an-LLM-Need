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

class WarshallFloyd():
    def __init__(self, e, n):
          
          

    def search(self):
          
          
                
        for i in range(n):
              
        for k,v in self.E.items():
              
            for b,c in v:
                # consider multiple edges
                if dk[b] > c:
                      
        for i in nl:
              
            for j in nl:
                if i == j:
                    continue
                  
                for k in nl:
                    if i != k and j != k and dj[k] > dj[i] + di[k]:
                            
        return d

class Flow():
    def __init__(self, e, N):
          
          
          

    def max_flow(self, s, t):
          
          
          

        def f(c):
              
            if c == t:
                return 1
            for i in e[c]:
                if v[i] is None and f(i):
                    e[c].remove(i)
                    e[i].add(c)
                    return 1
            return

        while True:
                
            if f(s) is None:
                break
              

        return r

def main():
      

    def f(n,m,l):
              
              
          
        for u,v,d in ma:
            e[u].append((v,d))
            e[v].append((u,d))
          
          
          
        [MASK]
        # for k,v in e2.items():
        #     print('k,v',k,v)
          
          
        # print('t',t)
        return l - t

    while 1:
          
        if n == 0:
            break
        rr.append(f(n,m,l))
        # print('rr', rr[-1])

    return '\n'.join(map(str,rr))


print(main())