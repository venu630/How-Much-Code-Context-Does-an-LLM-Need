for i in range(n):
    time = 0
    for j in range(i,n-1):
        c,s,f = csf[j]
        if time >= s:
            k = time%f
            if k != 0:
                time = (time//f+1)*f+c
            else:
                time = time+c
        else:
            time = s+c
    ans.append(time)
