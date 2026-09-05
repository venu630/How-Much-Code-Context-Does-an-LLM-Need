    for c in string.ascii_lowercase:
        T = S
        N = len(T)
        cnt = 0
        while T.count(c) != N:
            N -= 1
            U = [""] * (N)
            for i in range(N):
                U[i] = T[i]
                if T[i+1] == c:
                    U[i] = T[i+1]
            T = U
            cnt += 1
        ans = min(ans, cnt)
