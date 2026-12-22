while a+c >= i:
    for k in range(i+1):
        if a >= i-k and c >= k:
            a -= i-k
            c -= k
            ans += 1
    i += 1
    d = max(a,c)
    e = min(a,c)
    a = d
    c = e
