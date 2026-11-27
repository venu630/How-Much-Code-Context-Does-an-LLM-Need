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

class ModInt():
    def __init__(self, n):
        self.n = n

    def __add__(self, x):
        x = ModInt.xn(x)
           

    def __sub__(self, x):
        x = ModInt.xn(x)
           

    def __mul__(self, x):
        x = ModInt.xn(x)
           

    def __truediv__(self, x):
        x = ModInt.xn(x)
               

    @classmethod
    def xn(cls, x):
        if isinstance(x, ModInt):
             
         

    def __str__(self):
         

def M(n):  

class RollingHash():
    def __init__(self, s):
        self.N = n = len(s)
        a = [ord(c) for c in s]
        self.A1 = a1 = [M(a[0])]
        self.A2 = a2 = [M(a[0])]
        for c in a[1:]:
            a1.append(a1[-1] * 997 + c)
            a2.append(a2[-1] * 991 + c)

    def get(self, l, r):
        if l == 0:
              
        t1 = (self.A1[r] - self.A1[l-1] * pow(997, r-l+1, mod)).n
        t2 = (self.A2[r] - self.A2[l-1] * pow(991, r-l+1, mod)).n
          

def main():
    rr = []

    def f(n,m):
        rs = set()
        s = S()
        qa = [S() for _ in range(m)]
        l = 0
        r = 0
        rh = RollingHash(s)
        [MASK]

        rrs = set()
        for l, r in rs:
            rrs.add(rh.get(l,r))
         

    while 1:
        n,m = LI()
        if n == 0:
            
        rr.append(f(n,m))
        # print('rr', rr[-1])
        

     


print(main())