        for j0 in range(2, 15):
            if E[i0][j0] == 0:
                continue
            for i1 in range(4):
                for j1 in range(2, 15):
                    if E[i1][j1] == 0 or (i0, j0) >= (i1, j1):
                        continue
                    if check(A, B, C + [(i0, j0), (i1, j1)]):
                        cnt += 1
                    su += 1
