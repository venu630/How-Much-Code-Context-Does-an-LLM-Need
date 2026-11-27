    for c, a, b in L:
        if D[a][b] < c:
            continue

        res += 1
        D[a][b] = c
        D[b][a] = c

        for k in range(N - 1):
            for j in range(k + 1, N):
                D[k][j] = min(D[k][j], D[k][a] + D[a][b] + D[b][j])
                D[j][k] = D[k][j]
