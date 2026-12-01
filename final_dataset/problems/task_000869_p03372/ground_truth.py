    for i in range(N + 1):
        v1 = heap.get_max()
        v2 = rev_tsum[i]
        c1 = dmin[v1]
        if 0 <= N - i < N:
            c2 = C - xv[N - i][0]
        else:
            c2 = 0
        value = v1 + v2 - min(c1, c2)
        ans = max(ans, value)
        heap.delete(tsum[N - i])
