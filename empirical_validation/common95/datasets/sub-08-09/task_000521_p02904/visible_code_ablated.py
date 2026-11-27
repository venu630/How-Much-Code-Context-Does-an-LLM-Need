import sys
input = sys.stdin.readline

N,K=map(int,input().split())
A=list(map(int,input().split()))


seg_el=1<<(N.bit_length())
SEG=[1<<30]*(2*seg_el)

for i in range(N):
    

for i in range(seg_el-1,0,-1):
    

def update(n,x,seg_el):
    
    
    
    
    while i!=0:
        
        
        
def getvalues(l,r):
    
    
    

    [MASK]

    return ANS

SEG2=[1<<30]*(2*seg_el)

for i in range(N):
    

for i in range(seg_el-1,0,-1):
    

def update2(n,x,seg_el):
    
    
    
    
    while i!=0:
        
        
        
def getvalues2(l,r):
    
    
    

    while L<R:
        if L & 1:
              
            

        if R & 1:
            
              
        
        

    return ANS


Group=[i for i in range(N-K+1)]

def find(x):
    if Group[x]==-1:
        return -1
    
    while Group[x] != x:
        
    return x

def Union(x,y):  
    if find(x) != find(y):
        

count=0
for i in range(1,N):
    if A[i]>A[i-1]:
        
    else:
        
    if count>=K-1:
        
    

for i in range(N-K):
    if A[i]<getvalues(i+1,i+K)<getvalues2(i+1,i+K)<A[i+K]:
        Union(i,)

B=[find(x) for x in range(N-K+1)]
print(len(set(B)))