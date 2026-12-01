        for j in range(i + 1, M):
            v = A[j] - A[i]
            if v.y < 0 or (v.y == 0 and v.x < 0):
                v = -v
            c = Fraction(v.x ** 2, v.abs2())
            if v.x < 0:
                c = -c
            if c not in did_map:
                did_map[c] = last_did
                did = last_did
                last_did += 1
            else:
                did = did_map[c]
            D[i][j] = did
            D[j][i] = did
