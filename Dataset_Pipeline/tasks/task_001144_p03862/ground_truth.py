    for i in range(n - 1):
        if a[i] + a[i + 1] <= x:
            continue

        v = a[i+1] + a[i] - x
        if a[i + 1] >= v:
            a[i + 1] -= v
            ans += v
        else:
            ans += a[i + 1]
            v -=a[i+1]
            a[i + 1] = 0
            a[i] -= v
            ans+=v
