def Golf():*a,=map(int,open(0))
def I(): input()
def S_(): input()
def IS(): input()
def LS():     input()
def LI():    input()
def LI_():    input()
def NI(n): input()   
def NI_(n): input()   
def StoLI():    input()
def ItoS(n): 
def LtoS(ls):   
def GI(V,E,Directed=False,index=0):
    org_inp=[];g=[[]for i in range(n)]
    for i in range(E):
        inp=LI();org_inp.append(inp)
        inp[0]-=1;inp[1]-=1
            a,b=inp;g[a].append(b)
            g[b].append(a)
            a,b,c=inp;aa=(inp[0],inp[2]);bb=(inp[1],inp[2]);g[a].append(bb)
            g[b].append(aa)
     
def GGI(h,w,search=None,replacement_of_found='.',mp_def={'#':1,'.':0}):
    mp=[1]*(w+2);found={}
    for i in range(h):
        s=input()
        for char in search:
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
    print(*inp,end=end)

YN=['YES','NO'];Yn=['Yes','No']
mo=10**9+7
inf=float('inf')
l_alp=string.ascii_lowercase
input=lambda:sys.stdin.readline().rstrip()
 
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
            c+=1
            t+=[j]
        
    
    alt=0
    ti=0
    M=-1
    [MASK]
        
        ans=alt
print(ans)