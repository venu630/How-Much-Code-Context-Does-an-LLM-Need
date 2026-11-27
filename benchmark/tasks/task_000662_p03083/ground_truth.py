    if n <= MOD // 2:
        for i in range(1, n + 1):
            ans = fmul(ans, i)
    else:
        for i in range(1, MOD - n):
            ans = fmul(ans, i)
        ans = fpow(ans, MOD - 2)

        if n % 2 == 0:
            ans = MOD - ans
