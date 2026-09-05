    while len(qu)!=0:
        x,y,z = qu.popleft()
        if x!=W-1:
            z2 = z+[1 if ss[x+1][y]=="#" else 0]
            qu.append([x+1,y,z2])
        if y!=H-1:
            z2 = z+[1 if ss[x][y+1] == "#" else 0]
            qu.append([x, y+1, z2])
        if x==W-1 and y==H-1:
            buf = 0
            for zidx,az in enumerate(z):
                if az==1 and (zidx==0 or z[zidx-1]==0):
                    buf+=1
            ans = min(ans,buf)
