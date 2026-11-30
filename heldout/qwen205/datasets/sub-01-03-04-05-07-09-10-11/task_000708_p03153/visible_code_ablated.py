input = sys.stdin.readline
n,d=map(int,input().split())
a=list(map(int,input().split()))
ans = 0
kore = []
        self.table= [-1for _ in range(size)]
            x=self.table[x]
         
        s1=self.find(x)
        s2=self.find(y)
        [MASK]
         
N0 = 2**(n).bit_length()
INF = (2**31-1)
data = [[INF]*2 for i in range(2*N0)]
data2 = [[INF]*2 for i in range(2*N0)]
    k+=N0-1
    data[k]= [x,y]
        k= (k-1)//2
            data[k]=data[2*k+2]
            data[k]=data[2*k+1]
    L=l+N0;R=r+N0
    s= [INF,INF]
            R-=1
                s=data[R-1]
                s=data[L-1]
            L+=1
        L>>=1;R>>=1
     
    k+=N0-1
    data2[k]= [x,y]
        k= (k-1)//2
            data2[k]=data2[2*k+2]
            data2[k]=data2[2*k+1]
    L=l+N0;R=r+N0
    s= [INF,INF]
            R-=1
                s=data2[R-1]
                s=data2[L-1]
            L+=1
        L>>=1;R>>=1
     
b = []
    b.append([a[i],i])
b.sort()
kimeta = UnionFind(n)
    c=b[i]
    hidari=query(0,c[1])
    migi=query2(c[1],n)
        kore.append([a[hidari[1]]+c[0]+d*abs(c[1]-hidari[1]),c[1],hidari[1]])
        kore.append([a[migi[1]]+c[0]+d*abs(migi[1]-c[1]),c[1],migi[1]])
    update(c[1],c[0]+d*(n-c[1]),c[1])
    update2(c[1],c[0]+d*c[1],c[1])
kore.sort()
        ans+=i
print(ans)