def I():
     input()
def MI():
     input()
def LI():
        input()
def LI_():
        input()
def StoI():
        input()
def ItoS(nn):
     
def GI(V,E,Directed=False,index=0):
    org_inp=[]
    g=[[]for i in range(n)]
    for i in range(E):
        inp=LI()
        org_inp.append(inp)
            inp[0]-=1
            inp[1]-=1
        [MASK]
     
def show(*inp,end='\n'):
        print(*inp,end=end)
YN=['Yes','No']
mo=10**9+7
inf=float('inf')
l_alp=string.ascii_lowercase
u_alp=string.ascii_uppercase
ts=time.time()
input=lambda:sys.stdin.readline().rstrip()

def ran_input():
    n=random.randint(4,16)
    rmin,rmax=1,10
    a=[random.randint(rmin,rmax)for _ in range(n)]
     

show_flg=False
show_flg=True

ans=0

n,t,a=LI_()
n+=1
g,c=GI(n,n-1)




v=[-1]*(n)

def bfs(x):  
    p=deque()
    p.append(x)
    v[x]=0
    while p:
        c=p.popleft()
        for i in g[c]:
                p.append(i)
                v[i]=v[c]+1
    

w=[-1]*(n)

def t_bfs(x):  
    ans=0
    p=deque()
    p.append(x)
    w[x]=0
    while p:
        c=p.popleft()
        for i in g[c]:
                p.append(i)
                    ans=max(ans,v[i])
                    
                    w[i]=-inf
                    w[i]=w[c]+1
                        ans=max(ans,v[i])
                    ans=max(ans,v[i]-1)
                
     


bfs(a)
ans=t_bfs(t)

print(ans)