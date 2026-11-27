import math,string,itertools,fractions,heapq,collections,re,array,bisect,sys,random,time,copy,functools

sys.setrecursionlimit(10**7)
inf = 10**20
eps = 1.0 / 10**13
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

def _kosa(a1, a2, b1, b2):
    x1,y1 = a1
    x2,y2 = a2
    x3,y3 = b1
    x4,y4 = b2

    tc = (x1-x2)*(y3-y1)+(y1-y2)*(x1-x3)
    td = (x1-x2)*(y4-y1)+(y1-y2)*(x1-x4)
       

def kosa(a1, a2, b1, b2):
       

def distance(x1, y1, x2, y2):
       

def distance_p(a, b):
        

def main():
    rr = []

    def f(n,m):
        a = [LI() for _ in range(n)]
        b = [LI() for _ in range(m)]

        def search(a,b1,b2,rg):
            d = collections.defaultdict(lambda: inf)
            s = 0
            t = 1
            d[s] = 0
            q = []
            heapq.heappush(q, (0, s))
            v = collections.defaultdict(bool)
            [MASK]

             

        ad = distance_p(a[0], a[1])
        bd = distance_p(b[0], b[1])
        ar = search(a,b[0],b[1],list(range(1,n)))
        br = search(b,a[0],a[1],list(range(1,m)))
        r = -1
        if ar < 0:
            if br < 0:
                 
               
        if br < 0:
               

              

    while 1:
        n,m = LI()
        if n == 0:
            
        rr.append(f(n,m))
        # print(n, rr[-1])
        

      


print(main())