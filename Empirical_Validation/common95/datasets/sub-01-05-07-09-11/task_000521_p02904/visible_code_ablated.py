input = sys.stdin.readline

N,K=map(int,input().split())
A=list(map(int,input().split()))


seg_el=1<<(N.bit_length())
SEG=[1<<30]*(2*seg_el)


    SEG[i+seg_el]=A[i]


    SEG[i]=min(SEG[i*2],SEG[i*2+1])

def update(n,x,seg_el):
    i=n+seg_el
    SEG[i]=x
    i>>=1
    
        SEG[i]=min(SEG[i*2],SEG[i*2+1])
        i>>=1
        
def getvalues(l,r):
    L=l+seg_el
    R=r+seg_el
    ANS=1<<30

    [MASK]

     

SEG2=[1<<30]*(2*seg_el)


    SEG2[i+seg_el]=A[i]


    SEG2[i]=max(SEG2[i*2],SEG2[i*2+1])

def update2(n,x,seg_el):
    i=n+seg_el
    SEG2[i]=x
    i>>=1
    
        SEG2[i]=max(SEG2[i*2],SEG2[i*2+1])
        i>>=1
        
def getvalues2(l,r):
    L=l+seg_el
    R=r+seg_el
    ANS=-1

        if L & 1:
            ANS=max(ANS,SEG2[L])
            L+=1

        if R & 1:
            R-=1
            ANS=max(ANS,SEG2[R])
        L>>=1
        R>>=1

     


Group=[i for i in range(N-K+1)]

def find(x):
    if Group[x]==-1:
        
    
        x=Group[x]
     

def Union(x,y):  
    if find(x) != find(y):
        Group[find(y)]=Group[find(x)]=min(find(y),find(x))

count=0
    if A[i]>A[i-1]:
        count+=1
    else:
        count=0
    if count>=K-1:
        Group[i-K+1]=-1
    

    if A[i]<getvalues(i+1,i+K)<getvalues2(i+1,i+K)<A[i+K]:
        Union(i,i+1)

B=[find(x) for x in range(N-K+1)]
print(len(set(B)))