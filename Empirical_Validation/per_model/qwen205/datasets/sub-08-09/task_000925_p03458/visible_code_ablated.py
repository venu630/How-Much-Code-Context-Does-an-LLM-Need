
import sys
input = sys.stdin.readline

N,K=map(int,input().split())
S=[[0]*(2*K+1) for _ in range(2*K+1)]


dx=[0,0,K,2*K,K,0,-K,-2*K,-K,2*K,2*K,-2*K,-2*K]
dy=[0,2*K,K,0,-K,-2*K,-K,0,K,2*K,-2*K,2*K,-2*K]

def ch(a):
    
    
    if 0<=ax and ax<=2*K-1:
        if 0<=ay and ay<=2*K-1:
            return True
    return False

def ch4(a,b,c,d):
    
    for i in range(4):
        if ch(Li[i]):
            return True
    return False

def app(a):
    
    for i in range(2):
        
        if aa[i]<0:
            
        elif aa[i]>2*K-1:
            
    return aa
    
def paint(a,bw):
    
    return 0
    
    
    


for _ in range(N):
    input()
    
    
    if sc=="W":
        
    else:
        
        
    
    for i in range(len(dx)):
        
        
        
        
        
        [MASK]
            
    if bw==-1:
        
        
        
        
            
            

for i in range(2*K+1):
    for j in range(2*K):
        
        
for j in range(2*K+1):
    for i in range(2*K):
        
        
        
ans=0
for i in range(2*K+1):
    for j in range(2*K+1):
        if S[i][j]>ans:
            
          
        
print(ans)