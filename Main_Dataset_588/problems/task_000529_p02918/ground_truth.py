if rl == 0:
    print(n-1)
else:
    ret = 0
    if s[0] != s[n-1]:
        ret = 1
        if s[n-1] == 'L':
            rl-=1
    ans = default
    ans += 2*min(rl, k)
    if k-rl > 0:
        ans+=ret
    print(ans)