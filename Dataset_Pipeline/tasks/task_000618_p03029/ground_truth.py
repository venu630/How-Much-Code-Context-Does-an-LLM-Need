        for denkyuu in range(M):
            ns = 0
            sn = i
            for s in range(N):
                if s+1 in A[denkyuu]:
                    ns += sn % 2
                    print("a", denkyuu, s+1)
                sn //= 2
            if ns % 2 != P[denkyuu]:
                pat -=1
                print(i, denkyuu, P[denkyuu], sn)
                break
