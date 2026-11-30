H,W=map(int,input().split())
s = []
for i in range(H):
    s.append(list(input()))
num_of_white = 0
for i in range(H):
    for j in range(W):
            
            
            
route_list = [[0 for i in range(H*W)] for j in range(H*W)]
     
    
for i in range(H):
    for j in range(W):
            [MASK]
                    route_add(i,j,i,)
                    route_add(i,j,,j)
                    route_add(i,j,i,)
                    route_add(i,j,,j)
                    route_add(i,j,i,)
                    route_add(i,j,,j)
                    route_add(i,j,i,)
                    route_add(i,j,i,)
                    route_add(i,j,,j)
                    route_add(i,j,,j)
                    route_add(i,j,i,)
                    route_add(i,j,,j)
                    route_add(i,j,,j)
                    route_add(i,j,i,)
                    route_add(i,j,,j)
                    route_add(i,j,i,)
                    route_add(i,j,,j)
node_num = len(route_list) 
unsearched_nodes = list(range(node_num)) 
distance = [1000000] * node_num 
previous_nodes = [-1] * node_num 
distance[0] = 0 
    
    while True:
        
          
             
            
while(len(unsearched_nodes) != 0): 
    
    for node_index in unsearched_nodes: 
            
    
    unsearched_nodes.remove(target_min_index)
    
    for index, route_dis in enumerate(target_edge):
                 
                
print(num_of_white - distance[node_num - 1] - 1)