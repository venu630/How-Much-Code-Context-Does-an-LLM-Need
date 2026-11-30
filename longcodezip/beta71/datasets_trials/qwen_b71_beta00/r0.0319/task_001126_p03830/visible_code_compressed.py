# ... 












def C():


    def factor(n):
        [MASK]
    n = I()
    if n == 1:
        print(1)
        quit()
    f = defaultdict(lambda : 0)
    for i in range(2,n+1):
        fact = factor(i)
        for j,k in fact.items():
            if j > 1:
                f[j] += k
                f[j] %= mod
    ans = 1
    for i in f.values():
        ans *= (i+1)
        ans %= mod
    print(ans)
    return

#D

# ... 



