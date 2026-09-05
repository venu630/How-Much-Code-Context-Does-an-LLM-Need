    if K % 2 == 0:
        c1, c2 = 0, 0
        for i in range(1, N+1):
            if i % K == 0:
                c1 += 1
            if i % K == K // 2:
                c2 += 1
        print(c1 ** 3 + c2 ** 3)
    else:
        print((N // K) ** 3)
