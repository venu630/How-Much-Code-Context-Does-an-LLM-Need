input = sys.stdin.readline

N,K=map(int,.split())
A=list(map(int,.split()))


seg_el=1<<(N.bit_length())
SEG=[1<<30]*(2*seg_el)


    


    

def update(n,x,seg_el):
    
    
    
    
        
        
        
def getvalues(l,r):
    
    
    

    [MASK]

    return ANS

SEG2=[1<<30]*(2*seg_el)


    


    

def update2(n,x,seg_el):
    
    
    
    
        
        
        
def getvalues2(l,r):
    
    
    

        if L & 1:
            
            

        if R & 1:
            
            
        
        

    return ANS


Group=[i for i in range(N-K+1)]

def find(x):
    if Group[x]==-1:
        return-1
    
        
    return x

def Union(x,y):  
    if find(x) != find(y):
        

count=0
    if A[i]>A[i-1]:
        
    else:
        
    if count>=K-1:
        
    

    if A[i]<getvalues(i+1,i+K)<getvalues2(i+1,i+K)<A[i+K]:
        Union(i,)

B=[find(x) for x in range(N-K+1)]
