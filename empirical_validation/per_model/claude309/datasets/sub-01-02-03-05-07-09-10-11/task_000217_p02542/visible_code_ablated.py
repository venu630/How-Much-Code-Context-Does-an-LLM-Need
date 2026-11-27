input()
input()   
        if MAP[i][j]=="o":
            EGGS.append((i,j))
[MASK]
    EDGE[start].add(N*M+i)
        if MAP[i][j]!="#":
            EDGE[M*i+j].add(goal)
    if N*M<=x<N*M+100 and y<N*M:
        z0,w0=EGGS[x-N*M]
        z1,w1=divmod(y,M)
         
    elif N*M<=y<N*M+100 and x<N*M:
        z0,w0=EGGS[y-N*M]
        z1,w1=divmod(x,M)
        
    else:
         
    ANS=[float("inf")]*V
    Q=[(0,start)]
    ANS[start]=0
        time,fr=heapq.heappop(Q)
        if time>ANS[fr]:
            
            c=cost(fr,to)
            if ANS[to]>ANS[fr]+c:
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