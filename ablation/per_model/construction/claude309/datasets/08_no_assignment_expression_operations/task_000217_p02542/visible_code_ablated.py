import sys
input = sys.stdin.readline

N,M=map(int,input().split())
MAP=[input().strip() for i in range(N)]

# vertex 0～N*M
# egg N*M～N*M+100
# start N*M+101
# goal N*M+102

start = N*M+101
goal = N*M+102
V=N*M+110
 
EDGE=[set() for i in range(V)]

EGGS=[]

for i in range(N):
    for j in range(M):
        if MAP[i][j]=="o":
            EGGS.append((i,j))

EGGNUM=len(EGGS)

[MASK]

for i in range(EGGNUM):
    EDGE[start].add()

for i in range(N):
    for j in range(M):
        if MAP[i][j]!="#":
            EDGE[].add(goal)
 
BACK=[-1]*V
LA=0
 
import heapq
OVER=3000

def cost(x,y):
    #print(x,y)
    
    if N*M<=x<N*M+100 and y<N*M:
        
        

        return 3000-(z1-z0+w1-w0)

    elif N*M<=y<N*M+100 and x<N*M:
        
        

        return -(3000-(z1-z0+w1-w0))

    else:
        return 0
    
for flow in range(EGGNUM):
    
    
    
 
    while Q:
        
        if time>ANS[fr]:
            continue
 
        for to in EDGE[fr]:
              
            if ANS[to]>ANS[fr]+c:
                
                
                heapq.heappush(Q,(ANS[to],to))

    #print(ANS)
 
    
 
    
    while NOW!=start:
        
        EDGE[fr].remove(NOW)
        EDGE[NOW].add(fr)
 
        
 
print(3000*EGGNUM-LA)