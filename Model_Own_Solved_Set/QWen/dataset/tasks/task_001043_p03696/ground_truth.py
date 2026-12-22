    for i in range(N):
        if S[i] == ")":
            c1 -= 1
        else:
            c1 += 1
        if S[N-i-1] == ")":
            c2 += 1
        else:
            c2 -= 1
        c1 = max(0, c1)
        c2 = max(0, c2)
