     

    
            
                 
     
    
     
        
        fac.append(temp)
     
    
    
     
     
        heapq.heappush(edges,temp)
    
    
        
            
        
            
                heapq.heappush(edges,temp)
        
        
     
    
        

     
cities.sort(key=lambda x:x[0][0])
    
    
    graph[no1].append([abs(),no2])
    graph[no2].append([abs(),no1])
cities.sort(key=lambda x:x[0][1])
    
    
    graph[no1].append([abs(),no2])
    graph[no2].append([abs(),no1])

    heapq.heappush(edges,temp)
[MASK]
