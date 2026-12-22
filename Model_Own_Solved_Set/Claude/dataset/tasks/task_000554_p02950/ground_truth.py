for j, a in enumerate(A):
    if a == 0:
        continue
    pw = 1  # pow(-j, i, P)
    for i in range(P):
        B[i] -= pw * ncr[i] % P
        B[i] %= P
        pw = (pw * -j) % P
    B[-1] += 1
    B[-1] %= P
