    while(r-l>1):
        now = (l+r)//2
        cur = 0
        flag = 0
        for i in range(N):
            cur += ((now-W[i][0])//W[i][1]+1)
            if (now-W[i][0])%W[i][1]==0:
                flag += 1
        if cur-flag<K:
            l = now
        else:
            r = now
