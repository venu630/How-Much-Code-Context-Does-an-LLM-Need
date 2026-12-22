def Golf():n,*t=map(int,open(0).read().split())
def I(): input()
def S_(): input()
def IS(): input()
def LS():     input()
def MI(): input()
def LI():    input()
def LI_():    input()
def NI(n): input()   
def NI_(n): input()   
def StoLI():    input()
def ItoS(n): 
def LtoS(ls):   
def RA(): open(0).read()
def GI(V,E,ls=None,Directed=False,index=1):
    org_inp=[];g=[[]for i in range(V)]
    FromStdin=True if ls==None else False
    [MASK]
     
def GGI(h,w,search=None,replacement_of_found='.',mp_def={'#':1,'.':0},boundary=1):
    mp=[boundary]*(w+2);found={}
    for i in range(h):
        s=input()
        for char in search:
            if char in s:
                found[char]=((i+1)*(w+2)+s.index(char)+1)
                mp_def[char]=mp_def[replacement_of_found]
        mp+=[boundary]+[mp_def[j]for j in s]+[boundary]
    mp+=[boundary]*(w+2)
     
def TI(n): 
def accum(ls):
    rt=[0]
    for i in ls:rt+=[rt[-1]+i]
     
def bit_combination(n,base=2):
    rt=[]
    for tb in range(base**n):s=[tb//(base**bt)%base for bt in range(n)];rt+=[s]
     
def gcd(x,y):
    if y==0: 
    if x%y==0: 
    while x%y!=0:x,y=y,x%y
     
def YN(x):print(['NO','YES'][x])
def Yn(x):print(['No','Yes'][x])
def show(*inp,end='\n'):
    if show_flg:print(*inp,end=end)
sys.stdin.readline()
def dijkstra(edge,st):
    n=len(edge)
    d=[(0if st==i else inf)for i in range(n)]
    prev=[0]*n
    q=[(j,i)for i,j in enumerate(d)]
    heapify(q)
    v=[False]*n
    while q:
        dist,cur=heappop(q)
        if v[cur]:
            
        v[cur]=True
        for dst,dist in edge[cur]:
            alt=d[cur]+dist
            if alt<d[dst]:
                d[dst]=alt
                prev[dst]=cur
                heappush(q,(alt,dst))
     
for i in rep(n):
    d,_=dijkstra(e_gas,i)
    for j in rep(i+1,n):
        if d[j]<=l:
            g[i]+=(j,1),
            g[j]+=(i,1),
for i in rep(n):
    d,_=dijkstra(g,i)
    dist+=[d]
for i in rep(q):
    s,t=LI_()
    ans=dist[s][t]-1
    if ans==inf-1:
        ans=-1
    print(ans)