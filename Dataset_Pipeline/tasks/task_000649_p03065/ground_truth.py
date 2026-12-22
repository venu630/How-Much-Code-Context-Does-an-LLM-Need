    while j < len(ans):
        b = [a[i]%ans[j] for i in range(n+1)]
        for i in range(n-ans[j]+1):
            b[i+ans[j]-1] -= b[i]
            b[i+ans[j]-1] %= ans[j]
            b[i] = 0
        if sum(b) != 0:
            ans.pop(j)
            j -= 1
        j += 1
