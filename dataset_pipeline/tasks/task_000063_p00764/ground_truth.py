        for i in range(n-1):
            for j in range(2):
                t = inters[i][j]
                f = True
                for k in range(i):
                    if not kosa(s,t, inters[k][0], inters[k][1]):
                        f = False
                        break
                if f:
                    dp[i][j] = distance_p(s,t)
