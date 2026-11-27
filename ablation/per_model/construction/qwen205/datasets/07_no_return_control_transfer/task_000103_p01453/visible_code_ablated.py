import math,string,itertools,fractions,heapq,collections,re,array,bisect,sys,random,time,copy,functools

sys.setrecursionlimit(10**7)
inf = 10**20
eps = 1.0 / 10**10
mod = 10**9+7
dd = [(-1,0),(0,1),(1,0),(0,-1)]
ddn = [(-1,0),(-1,1),(0,1),(1,1),(1,0),(1,-1),(0,-1),(-1,-1)]

def LI():      sys.stdin.readline()
def LI_():      sys.stdin.readline()
def LF():      sys.stdin.readline()
def LS():  sys.stdin.readline()
def I():  sys.stdin.readline()
def F():  sys.stdin.readline()
def S():  input()
def pf(s):  print(s, flush=True)

def bs(f, mi, ma):
    st = time.time()
    mm = -1
    mi = fractions.Fraction(mi, 1)
    ma = fractions.Fraction(ma, 1)
    [MASK]
    if f(mm):
           
     

def main():
    rr = []

    def f(w,h):
        a = [S() for _ in range(h)]
        si = sj = -1
        for i in range(1,h-1):
            for j in range(1,w-1):
                if a[i][j] == 's':
                    si = i
                    sj = j
                    

        def search(sc):
            d = collections.defaultdict(lambda: inf)
            q = []
            for i in range(1,h-1):
                for j in range(1,w-1):
                    if a[i][j] == sc:
                        d[(i,j)] = 0
                        heapq.heappush(q, (0, (i,j)))

            v = collections.defaultdict(bool)
            while len(q):
                k, u = heapq.heappop(q)
                if v[u]:
                    
                v[u] = True

                for di,dj in dd:
                    ni = u[0] + di
                    nj = u[1] + dj
                    if not a[ni][nj] in '.s':
                        
                    uv = (ni,nj)
                    if v[uv]:
                        
                    vd = k + 1
                    if d[uv] > vd:
                        d[uv] = vd
                        heapq.heappush(q, (vd, uv))

             

        gd = search('g')
        wd = search('*')

        cgs = []
        cws = []
        for i in range(1,h-1):
            for j in range(1,w-1):
                if not a[i][j] in '.s':
                    
                if gd[(i,j)] >= inf:
                    cgs.append((i,j))
                else:
                    cws.append((i,j))
        cc = len(cgs) + len(cws)
        cgc = len(cgs)
        cgw = sum([wd[(i,j)] for i,j in cgs])

        sgw = [(inf,0,0)]
        for i,j in cws:
            gt = gd[(i,j)]
            wt = wd[(i,j)]
            sgw.append((gt-wt, wt, gt))
        sgw.sort()
        # print(sgw[:5], sgw[-5:])
        ls = len(sgw) - 1
        # print('ls', ls, len(cws))

        def ff(t):
            # print('ff', t)
            s = cgw
            si = bisect.bisect_left(sgw,(t,0,0))
            # print('si', si, sgw[si], sgw[si-1])
            tc = cgc
            s2 = cgw
            tc2 = tc + ls - si
            for i in range(si):
                s2 += sgw[i][2]
            for i in range(si,ls):
                s2 += sgw[i][1]

            # for i,j in cws:
            #     gt = gd[(i,j)]
            #     wt = wd[(i,j)]
            #     if t + wt < gt:
            #         s += wt
            #         tc += 1
            #     else:
            #         s += gt

            # print('s,s2,tc,tc2', s,s2,tc,tc2)

            av = (s2 + t*tc2) / cc
            # print('av,t', float(av), float(t))
               

        k = bs(ff, 0, 10**10)
        gt = gd[(si,sj)]
        wt = wd[(si,sj)]
        r = gt
        if wt + k < gt:
            r = wt + k
        # print('r', r)

         

    while 1:
        n,m = LI()
        if n == 0:
            
        rr.append(f(n,m))
        

      


print(main())