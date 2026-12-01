    for i in range(N, 0, -1):
        #s = sum(result[i::i])
        s = 0
        for j in range(1000000):
            if i*j > N+1:
                break
            s += result[i*j]

        if s % 2 != A[i-1]:
            result[i] = 1
