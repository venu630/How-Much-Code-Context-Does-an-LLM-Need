    for j in range(n):
        
        if j==t[ti]:
            alt+=max(0,M+1-a[j])
            M=max(a[j],M+1)
            ti+=1
        #show(j,M,alt,ti)
        if ti==k:
            break
        M=max(M,a[j])
