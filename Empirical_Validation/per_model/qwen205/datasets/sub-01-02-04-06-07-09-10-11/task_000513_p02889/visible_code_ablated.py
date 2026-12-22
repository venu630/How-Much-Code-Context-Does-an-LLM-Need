def Golf():n,*t=map(int,.split())
def I(): 
def S_(): 
def IS(): 
def LS():     
def MI(): 
def LI():    
def LI_():    
def NI(n):    
def NI_(n):    
def StoLI():    
def ItoS(n): 
def LtoS(ls):   
def RA(): 
def GI(V,E,ls=None,Directed=False,index=1):
    org_inp=[];g=[[]for i in range(V)]
    FromStdin=True if ls==None else False
    [MASK]
     
def GGI(h,w,search=None,replacement_of_found='.',mp_def={'#':1,'.':0},boundary=1):
    mp=[boundary]*(w+2);found={}
    for i in range(h):
        s=
        for char in search:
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
     
     
    while x%y!=0:x,y=y,x%y
     
def YN(x):
def Yn(x):
def show(*inp,end='\n'):
    

def dijkstra(edge,st):
    n=len(edge)
    d=[(0if st==i else inf)for i in range(n)]
    prev=[0]*n
    q=[(j,i)for i,j in enumerate(d)]
    heapify(q)
    v=[False]*n
    while q:
        dist,cur=heappop(q)
            
        v[cur]=True
        for dst,dist in edge[cur]:
            alt=d[cur]+dist
                d[dst]=alt
                prev[dst]=cur
                heappush(q,(alt,dst))
     
for i in rep(n):
    d,_=dijkstra(e_gas,i)
    for j in rep(i+1,n):
            g[i]+=(j,1),
            g[j]+=(i,1),
for i in rep(n):
    d,_=dijkstra(g,i)
    dist+=[d]
for i in rep(q):
    s,t=LI_()
    ans=dist[s][t]-1
        ans=-1
    