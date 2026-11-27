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


def main():
      

    def f(n,m):
              
          
          
        [MASK]

        def search(s, ns):
               
              
              
            heapq.heappush(q, (0, s))
              
            while len(q):
                   
                if v[u]:
                    continue
                  

                for uv in e[u]:
                    if v[uv]:
                        continue
                    if uv in ns and u in ns:
                        continue
                        
                    if d[uv] > vd:
                          
                        heapq.heappush(q, (vd, uv))

            return d

           

           
        for ns in ds:
               
            for k in ns:
                if nd[k] < td[k]:
                      

        # for i in range(n):
        #     t = []
        #     u = []
        #     for j in range(m):
        #         tr = sd[(i,j)]
        #         if tr >= inf:
        #             tr = -1
        #         t.append("{:02d}".format(tr))
        #         if (i+1,j) in e[(i,j)]:
        #             u.append(" |  ")
        #         else:
        #             u.append(" x  ")
        #         if (i,j+1) in e[(i,j)]:
        #             t.append('-')
        #         else:
        #             t.append('x')
        #     print(' '.join(t))
        #     print(' '.join(u))

        # print("")

        # for i in range(n):
        #     t = []
        #     for j in range(m):
        #         tr = nd[(i,j)]
        #         if tr >= inf:
        #             tr = -1
        #         t.append(tr)
        #     print(' '.join(map(lambda x: "{:02d}".format(x), t)))

        def search2(s):
                
               
              
            heapq.heappush(q, ((nd[s],0), s))
              
            while len(q):
                   
                if v[u]:
                    continue
                  

                for uv in e[u]:
                    if v[uv]:
                        continue
                    if uv in ns and u in ns:
                        continue
                      
                    if k[0] < nd[uv] + vd[1]:
                           
                    if d[uv] > vd:
                          
                        heapq.heappush(q, (vd, uv))

            return d

          

          
        if r == inf:
            return -1

        return r

    while True:
          
        if n == 0:
            break
        rr.append(f(n,m))

    return '\n'.join(map(str, rr))


print(main())