# ... 














def gauss_jordan(A, b):
    n = len(A)
    B = [A[i][:] for i in range(n)]
    for i in range(n):
        B[i].append(b[i])

    [MASK]

    return list(map(lambda x: x[-1], B))

# ... 


    def f():
        n,s,t = LI()
        if n < 1:
            return None

        s -= 1
        t -= 1
        p = LI()
        aa = [LI() for _ in range(n)]

        e = collections.defaultdict(list)
        for i in range(n):
            ai = aa[i]
            for j in range(n):
                if ai[j] == 0:
                    continue
                e[i].append((j, ai[j]))


 
        def search(s):

        # ... 

                for uv, ud in e[u]:
                    if v[uv]:
                        continue
                    vd = k + ud
                    if d[uv] > vd:
                        d[uv] = vd
                        heapq.heappush(q, (vd, uv))
 

            return d
 

        d = search(t)
        if d[s] == inf:
            return "impossible"
 

        # ... 

        return "{:0.9f}".format(r[s])
 

    rr = []
    while True:
        r = f()
        if r is None:
            break
        rr.append(r)
 

    return JA(rr, "\n")
 

# start = time.time()
print(main())
# pe(time.time() - start)