for i in range(1,N):
    id=bisect.bisect_right(ball,(Y-ball[i][0],10**20))
    if i==1:
        if id!=0:
            for j in range(id):
                num1=ball[j][2]
                num2=ball[i][2]
                uf.unite(num1,num2)
    if id!=0:
        num1=ball[id-1][2]
        num2=ball[i][2]
        uf.unite(num1,num2)
