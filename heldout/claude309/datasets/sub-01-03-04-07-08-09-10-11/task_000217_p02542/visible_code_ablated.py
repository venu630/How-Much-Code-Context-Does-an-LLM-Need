input = sys.stdin.readline
N,M=map(int,input().split())
MAP=[input().strip()for i in range(N)]
start = N*M+101
goal = N*M+102
V=N*M+110
EDGE=[set() for i in range(V)]
EGGS=[]
for i in range(N):
    for j in range(M):
            EGGS.append((i,j))
EGGNUM=len(EGGS)
[MASK]
for i in range(EGGNUM):
    EDGE[start].add()
for i in range(N):
    for j in range(M):
            EDGE[].add(goal)
BACK=[-1]*V
LA=0
OVER=3000
        
        
         
        
        
        
         
for flow in range(EGGNUM):
    
    
    
    while Q:
        
            
        for to in EDGE[fr]:
            
                
                
                heapq.heappush(Q,(ANS[to],to))
    
    
    while NOW!=start:
        
        EDGE[fr].remove(NOW)
        EDGE[NOW].add(fr)
        
print(3000*EGGNUM-LA)