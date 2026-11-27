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


def main():
    rr = []

    def f(w,h,p):
        a = [S() for _ in range(h)]
        b = [S() for _ in range(p)]
        im = []
        for l in a:
            t = []
            for c in l:
                k = 0
                [MASK]
                for i in range(6):
                    t.append((k >> i) & 1)
            if len(t) > w:
                t[-6:] = t[len(t)-6+len(t)-w:]
            im.append(t)

        ip = []
        for i in range(h):
            t = []
            for j in range(w-p+1):
                u = 0
                for k in range(j,j+p):
                    u = u * 2 + im[i][k]
                t.append(u)
            ip.append(t)

        pt = []
        for l in b:
            t = []
            for c in l:
                k = 0
                if 'A' <= c <= 'Z':
                    k = ord(c) - ord('A')
                elif 'a' <= c <= 'z':
                    k = ord(c) - ord('a') + 26
                elif '0' <= c <= '9':
                    k = ord(c) - ord('0') + 52
                elif c == '+':
                    k = 62
                else:
                    k = 63
                for i in range(5,-1,-1):
                    t.append((k >> i) & 1)
            pt.append(t[:p])
        pt2 = [[pt[j][i] for j in range(p)] for i in range(p)]

        pts = set()
        pp = [(0,p,1),(p-1,-1,-1)]
        for k in range(4):
            i1,i2,i3 = pp[k % 2]
            j1,j2,j3 = pp[k//2%2]
            u = []
            u2 = []
            for i in range(i1,i2,i3):
                t = 0
                t2 = 0
                for j in range(j1,j2,j3):
                    t = t * 2 + pt[i][j]
                    t2 = t2 * 2 + pt2[i][j]
                u.append(t)
                u2.append(t2)
            pts.add(tuple(u))
            pts.add(tuple(u2))

        r = 0
        for i in range(h-p+1):
            for j in range(w-p+1):
                f = 0
                for p1 in pts:
                    ff = 1
                    for k in range(p):
                        if ip[i+k][j] != p1[k]:
                            ff = 0
                            
                    if ff:
                        f = 1
                        
                if f:
                    r += 1
                    

        # print('whp',w,h,p)
        # print(pts)
        # print('\n'.join([' '.join(map(str, _)) for _ in ip]))
        # print('')
        # print('\n'.join([' '.join(map(str, _)) for _ in im]))
        # print('')
        # print('\n'.join([' '.join(map(str, _)) for _ in pt]))

         

    while True:
        n,m,l = LI()
        if n == 0:
            
        rr.append(f(n,m,l))

      


print(main())