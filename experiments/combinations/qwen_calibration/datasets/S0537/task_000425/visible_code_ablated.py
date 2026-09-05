#!usr/bin/env python3
def LI(): return [int(x) for x in sys.stdin.readline().split()]
def I(): return int(sys.stdin.readline())
def LS():return [list(x) for x in sys.stdin.readline().split()]
def S(): return list(sys.stdin.readline())[:-1]
def IR(n):
    return [I() for i in range(n)]
def LIR(n):
    return [LI() for i in range(n)]
def SR(n):
    return [S() for i in range(n)]
def LSR(n):
    return [LS() for i in range(n)]
sys.setrecursionlimit(1000000)
mod = 1000000007
#A
def A():
    n = I()
    return
#B
def B():
    n = I()
    return
#C
def C():
    def factor(n):
        [MASK]
    n = I()
        print(1)
        quit()
    f = defaultdict(lambda : 0)
        fact = factor(i)
                f[j] += k
                f[j] %= mod
    ans = 1
        ans *= (i+1)
        ans %= mod
    print(ans)
    return
#D
def D():
    def root(x):
            return x
        par[x] = root(par[x])
        return par[x]
    def unite(x,y):
        x = root(x)
        y = root(y)
            par[x] = y
            par[y] = x
                rank[x] += 1
    n,a,b = LI()
    par = [i for i in range(n)]
    rank = [0]*n
    x = LI()
            unite(i,i+1)
    ans = 0
    f = [1]*n
    f[0] = 0
            ans += b
            f[root(i)] = 0
            ans += a*(x[i]-x[i-1])
    print(ans)
    return
#E
def E():
    n = I()
    return
#F
def F():
    n = I()
    return
#Solve
    C()