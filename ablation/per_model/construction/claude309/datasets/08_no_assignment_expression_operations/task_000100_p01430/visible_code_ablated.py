import math,string,itertools,fractions,heapq,collections,re,array,bisect,sys,random,time,copy,functools

sys.setrecursionlimit()
inf = 10**20
eps = 1.0 / 10**13
mod = 10**9+9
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

class Flow():
    def __init__(self, e, N):
          
        for i in range(N):
              
          
          
          
          

    def max_flow(self, s, t):
          
          

        def f(c):
              
            if c == t:
                return 1
            for i in e[c]:
                if v[i] is None and f(i):
                    # print('flow_remove', c, i)
                    if c in e[i]:
                        e[c].remove(i)
                    else:
                        e[i].add(c)
                    return 1
            return

        while True:
                
            if f(s) is None:
                break
              

        return self.R

    def max_flow_add(self, s, t, u, v):
        self.E[u].add(v)
        self.E[v].add(u)
        self.EE[u].add(v)
        self.EE[v].add(u)
        return self.max_flow(s, t)

    def del_path_st(self, u, v, s, t):
          
            
        def f(c):
              
            if c == v:
                return 1
            for i in e[c]:
                if vv[i] is None and f(i):
                    # print('flow_remove_st', c, i)
                    if c in e[i]:
                        e[c].remove(i)
                    else:
                        e[i].add(c)
                    return 1
            return
        if f(u):
            return

           
           
          

    def del_path_s(self, u, s):
          
          
            
        def f(c):
            if v[c]:
                return
              
            if c == s:
                return 1
            for i in e[c]:
                if c in e[i]:
                    continue
                if f(i):
                    e[i].add(c)
                    # print('path_s', c, i)
                    return 1
            return
        return f(u)

    def max_flow_del(self, s, t, u, v):
          
          
        ee[u].remove(v)
        ee[v].remove(u)
        [MASK]
            # print('dele',[sorted(e[i]) for i in range(1,self.N)])
        return self.max_flow(s, t)


def main():
      

    def f(n,e,q):
              
              
          
        for fi,ti in ft:
            e[fi].add(ti)
            e[ti].add(fi)
           
          
        for m,a,b in mab:
            # print('mab',m,a,b)
            if m == 1:
                r.append(fl.max_flow_add(1,n,a,b))
            else:
                r.append(fl.max_flow_del(1,n,a,b))
            # print('e',[sorted(fl.E[i]) for i in range(1,n+1)])
            # print('ee',[sorted(fl.EE[i]) for i in range(1,n+1)])
            # print('r', r[-1])
        return r

    while 1:
          
        if n == 0:
            break
        rr.extend(f(n,m,l))
        break

    return '\n'.join(map(str, rr))


print(main())