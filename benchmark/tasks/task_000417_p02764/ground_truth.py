    while r-l > 1e-7:
        t = (l+r) / 2
        v = [[1]*n for i in range(n)]
        for i in range(n):
          v[i][i] = 0
        for i in range(n):
            for j in range(n):
                if i == j:
                    continue
                if check(i,j,t):
                    v[i][j] = v[j][i] = 0
        if MaximumIndependentSet(n,v) >= k:
            r = t
        else:
            l = t
