    for i in range(2*N):
        if not i in B:
            continue
        cur = B[i]
        cnt = 0
        SB[cur][i] = 0
        for j in range(2*N):
            if not j in B:
                SB[cur][j] = cnt
                continue
            if B[j]<=cur:
                cnt += 1
            SB[cur][j] = cnt
