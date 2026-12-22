for i in range(n):
    l,r=i,n-1
    while(l<=r):
        if a[l]+a[r]+a[i]==n:
            mx=max(mx,a[l]*a[r]*a[i])
            l+=1
            r-=1
        elif a[l]+a[r]+a[i]<n:
            l+=1
        else:
            r-=1
