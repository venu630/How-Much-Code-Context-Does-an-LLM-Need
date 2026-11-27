    elif n == k:
        print(*[k for i in range(n)],sep = " ")
    else:
        a = [0]*n
        a[0] = 1
        for i in range(1,k+1):
            if i % 2 != 0:
                a[i] = s-1
            else:
                a[i] = 1
        for i in range(k+1,n):
            a[i] = 10**9
        print(*a,sep = " ")
