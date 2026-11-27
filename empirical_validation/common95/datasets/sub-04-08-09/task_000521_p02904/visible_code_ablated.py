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
              
            

            
              
        
        

    return ANS


Group=[i for i in range(N-K+1)]

def find(x):
        return -1
    
    while Group[x] != x:
        
    return x

def Union(x,y):  
        

count=0
for i in range(1,N):
        
        
        
    

for i in range(N-K):
        Union(i,)

B=[find(x) for x in range(N-K+1)]
print(len(set(B)))