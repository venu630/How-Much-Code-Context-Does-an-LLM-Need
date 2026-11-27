    if abs(N-M)>1:
        print(0)
    else:
        ans = ModInt(1)
        for i in range(1,N+1):
            ans *= i
        for j in range(1,M+1):
            ans *= j
        if abs(N-M)==0:
            ans*=2
        print(ans)
