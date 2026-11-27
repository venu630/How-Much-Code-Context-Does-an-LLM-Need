input()
input()
        self.table= [-1for _ in range(size)]
            x=self.table[x]
         
        s1=self.find(x)
        s2=self.find(y)
        [MASK]
         
    k+=N0-1
    data[k]= [x,y]
        k= (k-1)//2
        if data[2*k+1][0] > data[2*k+2][0]:
            data[k]=data[2*k+2]
        else:
            data[k]=data[2*k+1]
    L=l+N0;R=r+N0
    s= [INF,INF]
        if R & 1:
            R-=1
            if s[0] > data[R-1][0]:
                s=data[R-1]
        if L & 1:
            if s[0] > data[L-1][0]:
                s=data[L-1]
            L+=1
        L>>=1;R>>=1
     
    k+=N0-1
    data2[k]= [x,y]
        k= (k-1)//2
        if data2[2*k+1][0] > data2[2*k+2][0]:
            data2[k]=data2[2*k+2]
        else:
            data2[k]=data2[2*k+1]
    L=l+N0;R=r+N0
    s= [INF,INF]
        if R & 1:
            R-=1
            if s[0] > data2[R-1][0]:
                s=data2[R-1]
        if L & 1:
            if s[0] > data2[L-1][0]:
                s=data2[L-1]
            L+=1
        L>>=1;R>>=1
     
    b.append([a[i],i])
b.sort()
    c=b[i]
    hidari=query(0,c[1])
    migi=query2(c[1],n)
    if hidari[1] != INF:
        kore.append([a[hidari[1]]+c[0]+d*abs(c[1]-hidari[1]),c[1],hidari[1]])
    if migi[1] != INF:
        kore.append([a[migi[1]]+c[0]+d*abs(migi[1]-c[1]),c[1],migi[1]])
    update(c[1],c[0]+d*(n-c[1]),c[1])
    update2(c[1],c[0]+d*c[1],c[1])
kore.sort()
    if kimeta.union(j,k):
        ans+=i
print(ans)