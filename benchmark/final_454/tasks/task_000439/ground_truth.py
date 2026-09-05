for i in range(n):
    if not a[i] in nms:
        nms[a[i]]=1
    else:
        num[a[i]]+=1

    if( a[i]-d in nms):
        lower[a[i]-d] = nms[a[i]-d]
        if(a[i] in upper):
            upper[a[i]] += 1
        else:
            upper[a[i]] = 1
