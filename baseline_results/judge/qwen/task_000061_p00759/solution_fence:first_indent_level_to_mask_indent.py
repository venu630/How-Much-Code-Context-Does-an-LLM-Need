import math,string,itertools,fractions,heapq,collections,re,array,bisect,sys,random,time,copy,functools

sys.setrecursionlimit(10**7)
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
    rr = []

    def f(n,m):
        a = [LI() for _ in range(n*2-1)]
        e = collections.defaultdict(set)
        ds = []
        for i in range(n*2-1):
            if i % 2 == 0:
                # horizontal doors (between rows i//2 and i//2+1)
                row = a[i]
                r = i // 2
                for j in range(len(row)):
                    if row[j] == 0:  # door exists
                        u = (r, j)
                        v = (r+1, j)
                        e[u].add(v)
                        e[v].add(u)
                        ds.append({u, v})
            else:
                # vertical doors (within row i//2)
                row = a[i]
                r = i // 2
                for j in range(len(row)-1):
                    if row[j] == 0:  # door exists
                        u = (r, j)
                        v = (r, j+1)
                        e[u].add(v)
                        e[v].add(u)
                        ds.append({u, v})

        def search(s, ns):
            d = collections.defaultdict(lambda: inf)
            d[s] = 0
            q = []
            heapq.heappush(q, (0, s))
            v = collections.defaultdict(bool)
            while len(q):
                k, u = heapq.heappop(q)
                if v[u]:
                    continue
                v[u] = True

                for uv in e[u]:
                    if v[uv]:
                        continue
                    if uv in ns and u in ns:
                        continue
                    vd = k + 1
                    if d[uv] > vd:
                        d[uv] = vd
                        heapq.heappush(q, (vd, uv))

            return d

        sd = search((0,0), set())

        nd = collections.defaultdict(lambda: -1)
        for ns in ds:
            td = search((n-1,m-1), ns)
            for k in ns:
                if nd[k] < td[k]:
                    nd[k] = td[k]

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
            d = collections.defaultdict(lambda: (inf, inf))
            d[s] = (nd[s], 0)
            q = []
            heapq.heappush(q, ((nd[s],0), s))
            v = collections.defaultdict(bool)
            while len(q):
                k, u = heapq.heappop(q)
                if v[u]:
                    continue
                v[u] = True

                for uv in e[u]:
                    if v[uv]:
                        continue
                    if uv in ns and u in ns:
                        continue
                    vd = (k[0],k[1]+1)
                    if k[0] < nd[uv] + vd[1]:
                        vd = (nd[uv]+vd[1], vd[1])
                    if d[uv] > vd:
                        d[uv] = vd
                        heapq.heappush(q, (vd, uv))

            return d

        rd = search2((0,0))

        r = rd[(n-1,m-1)][0]
        if r == inf:
            return -1

        return r

    while True:
        n,m = LI()
        if n == 0:
            break
        rr.append(f(n,m))

    return '\n'.join(map(str, rr))


print(main())

