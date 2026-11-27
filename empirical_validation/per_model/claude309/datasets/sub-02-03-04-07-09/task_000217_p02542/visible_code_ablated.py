import sys

input()
input()    


 


for i in range(N):
    for j in range(M):
            EGGS.append((i,j))


[MASK]

for i in range(EGGNUM):
    EDGE[start].add(N*M+i)

for i in range(N):
    for j in range(M):
            EDGE[M*i+j].add(goal)
 
 
import heapq

    
        z0,w0=EGGS[x-N*M]
        z1,w1=divmod(y,M)

         

        z0,w0=EGGS[y-N*M]
        z1,w1=divmod(x,M)

         

         
    
for flow in range(EGGNUM):
    ANS=[float("inf")]*V
    Q=[(0,start)]
    ANS[start]=0
 
    while Q:
        time,fr=heapq.heappop(Q)
            
 
        for to in EDGE[fr]:
            c = cost(fr,to)
                ANS[to]=ANS[fr]+c
                BACK[to]=fr
                heapq.heappush(Q,(ANS[to],to))

 
    LA+=ANS[goal]
 
    NOW=goal
    while NOW!=start:
        fr=BACK[NOW]
        EDGE[fr].remove(NOW)
        EDGE[NOW].add(fr)
 
        NOW=fr
 
print(3000*EGGNUM-LA)