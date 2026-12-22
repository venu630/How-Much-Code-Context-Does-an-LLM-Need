        for i in range(1,n+1):
            for j in range(1,i+1):
                if a[i][j] != m:
                    continue
                cc = a[i][j]
                sf = -1 if a[i][j] == m else 1
                c,s = _f(i,j,a[i][j])
                # print('res',i,j,c,s,sf,len(s))
                if len(s) > 1:
                    for sc in s:
                        ts[sc].add(cc)
                        d[sc] = 0
