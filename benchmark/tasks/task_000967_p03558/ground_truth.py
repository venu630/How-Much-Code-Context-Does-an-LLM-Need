    while i <= k:
        if k%i == 0:
            while k%i == 0:
                k //= i
            d = float("inf")
            for j in range(1,1000000):
                c = f(i*j)
                if c < d:
                    d = c
            ans = max(ans,d)
        i += 1
