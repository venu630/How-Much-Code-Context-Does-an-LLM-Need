rep=range
n,*t=map(int,open(0).read().split())
 input()
 input()
 input()
     input()
 input()
    input()
    input()
 input()   
 input()   
    input()
 
   
 open(0).read()
    org_inp=[];g=[[]for i in range(V)]
    FromStdin=True if ls==None else False
    [MASK]
     
    mp=[boundary]*(w+2);found={}
        s=input()
                found[char]=((i+1)*(w+2)+s.index(char)+1)
                mp_def[char]=mp_def[replacement_of_found]
        mp+=[boundary]+[mp_def[j]for j in s]+[boundary]
    mp+=[boundary]*(w+2)
     
 
    rt=[0]
    rt+=[rt[-1]+i]
     
    rt=[]
    s=[tb//(base**bt)%base for bt in range(n)];rt+=[s]
     
     
     
    x,y=y,x%y
     
print(['NO','YES'][x])
print(['No','Yes'][x])
    print(*inp,end=end)
mo=10**9+7
inf=float('inf')
FourNb=[(-1,0),(1,0),(0,1),(0,-1)];EightNb=[(-1,0),(1,0),(0,1),(0,-1),(1,1),(-1,-1),(1,-1),(-1,1)];compas=dict(zip('WENS',FourNb));cursol=dict(zip('LRUD',FourNb))
l_alp=string.ascii_lowercase
read=sys.stdin.buffer.read
readline=sys.stdin.buffer.readline
input=lambda:sys.stdin.readline().rstrip()
    n=len(edge)
    d=[(0if st==i else inf)for i in range(n)]
    prev=[0]*n
    q=[(j,i)for i,j in enumerate(d)]
    heapify(q)
    v=[False]*n
        dist,cur=heappop(q)
            
        v[cur]=True
            alt=d[cur]+dist
                d[dst]=alt
                prev[dst]=cur
                heappush(q,(alt,dst))
     
show_flg=False
show_flg=True
ans=0
n,m,l=LI()
e_gas,_=GI(n,m)
d_gas=[]
g=[[]for i in rep(n)]
    d,_=dijkstra(e_gas,i)
            g[i]+=(j,1),
            g[j]+=(i,1),
dist=[]
    d,_=dijkstra(g,i)
    dist+=[d]
q=I()
    s,t=LI_()
    ans=dist[s][t]-1
        ans=-1
    print(ans)