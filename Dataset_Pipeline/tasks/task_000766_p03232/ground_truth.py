    for i in range(L):
        s = sum(xs) * math.factorial(L-1)
        leftLen = i
        rightLen = L-i-1
        left = 0
        right = 0
        if leftLen > 0:
            #left = cost(xs[:i]) * math.factorial(rightLen) * comb(L-1, rightLen)
            left = cost(xs[:i]) * perm(L-1, rightLen)
        if rightLen > 0:
            #right = cost(xs[i+1:]) * math.factorial(leftLen) * comb(L-1, leftLen)
            right = cost(xs[i + 1:]) * perm(L - 1, leftLen)
        T += (s + left + right) % MOD
