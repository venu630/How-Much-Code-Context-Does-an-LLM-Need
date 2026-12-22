        for h in range(H):
            if HR[h]==1:
                continue
            coinc=0
            dif=0
            for w in range(W):
                if WR[w]==1:
                    continue

                if coinc==0:
                    coinc=A[h][w]
                elif A[h][w]!=coinc:
                    dif=1
                    break

            if dif==0:
                okflag=0
                break
