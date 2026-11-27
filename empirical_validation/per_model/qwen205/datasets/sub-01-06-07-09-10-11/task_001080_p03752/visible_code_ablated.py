def Golf():*a,=map(int,)
def I(): 
def S_(): 
def IS(): 
def LS():     
def LI():    
def LI_():    
def NI(n):    
def NI_(n):    
def StoLI():    
def ItoS(n): 
def LtoS(ls):   
def GI(V,E,Directed=False,index=0):
    org_inp=[];g=[[]for i in range(n)]
    for i in range(E):
        inp=LI();org_inp.append(inp)
        if index==0:inp[0]-=1;inp[1]-=1
        if len(inp)==2:
            a,b=inp;g[a].append(b)
            if not Directed:g[b].append(a)
        elif len(inp)==3:
            a,b,c=inp;aa=(inp[0],inp[2]);bb=(inp[1],inp[2]);g[a].append(bb)
            if not Directed:g[b].append(aa)
     
def GGI(h,w,search=None,replacement_of_found='.',mp_def={'#':1,'.':0}):
    mp=[1]*(w+2);found={}
    for i in range(h):
        s=
        for char in search:
            if char in s:
                found[char]=((i+1)*(w+2)+s.index(char)+1)
                mp_def[char]=mp_def[replacement_of_found]
        mp+=[1]+[mp_def[j]for j in s]+[1]
    mp+=[1]*(w+2)
     
def TI(n): 
def bit_combination(k,n=2):
    rt=[]
    for tb in range(n**k):
        s=[tb//(n**bt)%n for bt in range(k)]
        rt+=[s]
     
def show(*inp,end='\n'):
    if show_flg:
YN=['YES','NO'];Yn=['Yes','No']
mo=10**9+7
inf=float('inf')
l_alp=string.ascii_lowercase
input=lambda:.rstrip()
def ran_input():
    n=random.randint(4,16)
    rmin,rmax=1,10
    a=[random.randint(rmin,rmax)for _ in range(n)]
     
show_flg=False
show_flg=True
N=10**6+2
m=[0]*(N)
n,k=LI()
a=LI()
N=1<<n
ans=inf
for i in range(N):
    c=0
    t=[]
    for j in range(n):
        if (i>>j)&1:
            c+=1
            t+=[j]
    if c!=k:
        
    alt=0
    ti=0
    M=-1
    [MASK]
    if alt<ans:
        ans=alt
