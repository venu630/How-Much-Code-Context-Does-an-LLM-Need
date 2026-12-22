for s, t in zip(S, S[1:]):
    if (s, t) == (1, 1):
        print(0, 0, 0)
        exit()
    elif (s, t) == (1, 0):
        dp0, dp1, dp2 = one_to_zero(dp0, dp1, dp2)
    elif (s, t) == (0, 1):
        dp0, dp1, dp2 = zero_to_one(dp0, dp1, dp2)
    elif (s, t) == (0, 0):
        dp0, dp1, dp2 = zero_to_zero(dp0, dp1, dp2)
