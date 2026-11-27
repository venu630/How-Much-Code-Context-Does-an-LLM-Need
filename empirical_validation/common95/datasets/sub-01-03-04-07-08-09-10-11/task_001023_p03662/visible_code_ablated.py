    
         
    
     
    heapq.heapify(q)
    [MASK]
     
     
    
    while a!=0:
        for i in range(len(path[e])):
                route.append(path[e][i][1])
                
                
                
    route.reverse()
     
         
         
             
            
             
        
        
                
                
            
            
         
        
n=int(input())
l = [[] for i in range(n)]
for i in range(n-1):
    input()
    l[].append([1,])
    l[].append([1,])
d = dijkstra(n,0,l)
p = path_recovery(n-1,d,l)
x = p[(len(p)-1)//2]
y = p[(len(p)-1)//2+1]
for i in range(len(l[x])):
        l[x].pop(i)
        
for i in range(len(l[y])):
        l[y].pop(i)
        
u = UnionFind(n)
for i in range(len(l)):
    for j in range(len(l[i])):
        u.unite(i,l[i][j][1])
    print('Fennec')
    print('Snuke')