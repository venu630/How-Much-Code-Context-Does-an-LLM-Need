# ... 












def main():
    rr = []



    def f(n,m):
        a = [LI() for _ in range(n*2-1)]
        e = collections.defaultdict(set)
        ds = []
        [MASK]


 
        def search(s, ns):

        # ... 

            return d
 

        # ... 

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

        # ... 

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
 

        # ... 

        return r
 

    while True:
        n,m = LI()
        if n == 0:
            break
        rr.append(f(n,m))
 

    return '\n'.join(map(str, rr))
 

        # ... 