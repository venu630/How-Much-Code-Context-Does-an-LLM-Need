import sys

input()
input()    


 


            EGGS.append((i,j))


[MASK]

    EDGE[start].add(N*M+i)

            EDGE[M*i+j].add(goal)
 
 
import heapq

    
        z0,w0=EGGS[x-N*M]
        z1,w1=divmod(y,M)

         

        z0,w0=EGGS[y-N*M]
        z1,w1=divmod(x,M)

         

         
    
    ANS=[float("inf")]*V
    Q=[(0,start)]
    ANS[start]=0
 
        time,fr=heapq.heappop(Q)
            
 
            c = cost(fr,to)
                ANS[to]=ANS[fr]+c
                BACK[to]=fr
                heapq.heappush(Q,(ANS[to],to))

 
    LA+=ANS[goal]
 
    NOW=goal
        fr=BACK[NOW]
        EDGE[fr].remove(NOW)
        EDGE[NOW].add(fr)
 
        NOW=fr
 
print(3000*EGGNUM-LA)