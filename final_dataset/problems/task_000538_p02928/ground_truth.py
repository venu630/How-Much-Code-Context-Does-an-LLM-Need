    for i in range(N):
        c = 0
        for j in range(i):
            if A[i] > A[j]:
                c += 1
        ans += ((K - 1) * (K) // 2) * c
        ans %= MOD
        c = 0
        for j in range(i+1, N):
            if A[i] > A[j]:
                c += 1
        ans += (K * (K + 1) // 2) * c
        ans %= MOD
