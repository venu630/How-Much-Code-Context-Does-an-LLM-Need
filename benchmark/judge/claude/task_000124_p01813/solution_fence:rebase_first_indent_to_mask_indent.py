import math,string,itertools,fractions,heapq,collections,re,array,bisect,sys,random,time,copy,functools

sys.setrecursionlimit(10**7)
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


def main():
    s = S()
    fm = {}

    def sa(s):
        a = []
        for c in s:
            if '0' <= c <= '9':
                ci = int(c)
                if len(a) > 0 and isinstance(a[-1], int):
                    a[-1] = a[-1] * 10 + ci
                else:
                    a.append(ci)
            else:
                a.append(c)
        return a

    def f(s, sf):
        key = (s, sf)
        if key in fm:
            return fm[key]
        # print(s,sf)
        a = sa(s)
        l = len(a)
        if l == 1:
            if isinstance(a[0], int):
                return a[0]
            return None
        r = None
        for i in range(0,l-2):
            if not isinstance(a[i], int):
                continue
            if a[i-1] == '(' or a[i+1] == ')':
                continue
            tl = f(''.join(map(str, a[:i+1])), sf)
            if tl is None:
                continue
            op = a[i+1]
                    if op == '+':
                        tr = f(''.join(map(str, a[i+2:])), sf)
                    else:
                        tr = f(''.join(map(str, a[i+2:])), not sf)
                    if tr is None:
                        continue
                    if op == '+':
                        tl = tl + tr
                    else:
                        tl = tl - tr
            if tl is None:
                continue
            if sf:
                if r is None or r < tl:
                    r = tl
            else:
                if r is None or r > tl:
                    r = tl

        kc = 0
        for c in a:
            if c == '(':
                kc += 1
            elif c == ')':
                kc -= 1
                if kc < 0:
                    kc = 0
        if kc > 0:
            a += [')'] * kc
        kc = 0
        for c in a[::-1]:
            if c == '(':
                kc -= 1
                if kc < 0:
                    kc = 0
            elif c == ')':
                kc += 1
        if kc > 0:
            a = ['('] * kc + a

        while '(' in a:
            # print('while (', a)
            i = len(a) - 1
            while '(' != a[i]:
                i -= 1
            j = a.index(')', i)
            if j-i < 2:
                break
            tr = a[i+1]
            for k in range(i+2,j,2):
                if a[k] == '+':
                    tr += a[k+1]
                else:
                    tr -= a[k+1]
            a[i:j+1] = [tr]

        if not '(' in a:
            # print('not (', a)
            tr = a[0]
            for i in range(1,len(a),2):
                if a[i] == '+':
                    tr += a[i+1]
                else:
                    tr -= a[i+1]
            if sf:
                if r is None or r < tr:
                    r = tr
            else:
                if r is None or r > tr:
                    r = tr

        fm[key] = r
        return r


    r = f(s, True)
    return r


print(main())

