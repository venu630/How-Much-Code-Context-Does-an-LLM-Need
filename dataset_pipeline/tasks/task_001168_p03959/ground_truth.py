    for i in range(n-1):
        if anums[i] != anums[i+1]:
            if fixed[i+1] and ans[i+1] != anums[i+1]:
                print(0)
                return
            if ans[i+1] < anums[i+1]:
                print(0)
                return
            fixed[i+1] = 1
        ans[i+1] = min(ans[i+1], anums[i+1])
