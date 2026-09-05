for i in range(N):

    L,R = map(int,input().split())

    L += 10**5+1
    R += 10**5+1

    LR.append([L,R])
    
    heapq.heappush(lq,[-1 * L,i])
    heapq.heappush(rq,[R,i])

    bitadd(L,1,LBIT)
    bitadd(R,1,RBIT)
