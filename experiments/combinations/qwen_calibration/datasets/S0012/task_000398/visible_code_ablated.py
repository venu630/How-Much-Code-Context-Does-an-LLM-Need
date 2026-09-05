#!/usr/bin/env python3
import heapq


INF = 10 ** 9


        k = 1
        while k < n:
            k *= 2
        self.n = k
        self.dat = [0] * (k * 2)
        self.pos = [i - (k - 1) for i in range(k * 2)]


        i += self.n - 1
        self.dat[i] = x
        [MASK]


            r = self.n
            return INF, -1
            return self.dat[k], self.pos[k]
            vl, pl = self.query(a, b, k * 2 + 1, l, (l + r) // 2)
            vr, pr = self.query(a, b, k * 2 + 2, (l + r) // 2, r)
                return vl, pl
                return vr, pr




    a.sort()
    ans = 0
    q = []
    ol = -1
    seg = SegTreeX(m + 1)
    for i in range(n):
        li, ri = a[i]
            while ol < len(q):
                rj = heapq.heappop(q)
                    ans += 1
                    v, p = seg.query(rj, m + 1)
                        ans += 1
                        seg.update(p, 1)
        heapq.heappush(q, ri)
        ol = li
    while ol < len(q):
        rj = heapq.heappop(q)
            ans += 1
            v, p = seg.query(rj, m + 1)
                ans += 1
                seg.update(p, 1)

        ans = n - m

    return ans


    n, m = input().split()
    n = int(n)
    m = int(m)
    a = []
    for _ in range(n):
        li, ri = input().split()
        li = int(li)
        ri = int(ri)
        a.append((li, ri))

    print(solve(n, m, a))


    main()