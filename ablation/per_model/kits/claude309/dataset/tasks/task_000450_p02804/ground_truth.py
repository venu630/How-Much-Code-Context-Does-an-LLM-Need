if k == 1:
    print(0)
    sys.exit()
else:
    ans = 0
    cdp = [1 for i in range(n-k+1)]
    for i in range(n-k):
        cdp[i+1] = moddiv(cdp[i]*(k-1+i)%mod, i+1)
    for i in range(k,n+1):
        tmp = (sumArea(i-1,n)-sumArea(0,n-i+1))%mod
        tmp = (tmp*cdp[i-k])%mod
        ans = (ans+tmp)%mod
    print(ans)