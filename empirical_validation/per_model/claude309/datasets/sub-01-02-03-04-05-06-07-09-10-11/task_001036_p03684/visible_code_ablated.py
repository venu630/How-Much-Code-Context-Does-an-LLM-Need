     

    fac=get_fact(n)
    com= [["error"for _ in range(n+1)]for _ in range (n+1)]
                com[i][j]=fac[i]// (fac[i-j]*fac[j])
     
    temp=1
    fac= [1]
        temp*=i
        fac.append(temp)
     
    start=graph[0]
    n=len(graph)
    went= [False]*n
    edges= []
        heapq.heappush(edges,temp)
    went[0]=True
    cost=0
        minedge=heapq.heappop(edges)
            
        v=minedge[1]
            
                heapq.heappush(edges,temp)
        went[v]=True
        cost+=minedge[0]
     
    n=
    graph= [input_as_int()for _ in range(n)]

     
cities.sort(key=lambda x:x[0][0])
    no1=city1[1]
    no2=city2[1]
    graph[no1].append([abs(city1[0][0]-city2[0][0]),no2])
    graph[no2].append([abs(city1[0][0]-city2[0][0]),no1])
cities.sort(key=lambda x:x[0][1])
    no1=city1[1]
    no2=city2[1]
    graph[no1].append([abs(city1[0][1]-city2[0][1]),no2])
    graph[no2].append([abs(city1[0][1]-city2[0][1]),no1])

    heapq.heappush(edges,temp)
[MASK]
