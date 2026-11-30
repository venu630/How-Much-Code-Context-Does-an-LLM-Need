H,W=map(int,input().split())
s = []
    s.append(list(input()))
num_of_white = 0
            s[i][j]=0
            num_of_white+=1
            s[i][j]=1
route_list = [[0 for i in range(H*W)] for j in range(H*W)]
     
    route_list[numel([i1,j1])][numel([i2,j2])]=1
            [MASK]
                    route_add(i,j,i,j+1)
                    route_add(i,j,i-1,j)
                    route_add(i,j,i,j-1)
                    route_add(i,j,i-1,j)
                    route_add(i,j,i,j-1)
                    route_add(i,j,i-1,j)
                    route_add(i,j,i,j+1)
                    route_add(i,j,i,j+1)
                    route_add(i,j,i-1,j)
                    route_add(i,j,i+1,j)
                    route_add(i,j,i,j-1)
                    route_add(i,j,i-1,j)
                    route_add(i,j,i+1,j)
                    route_add(i,j,i,j-1)
                    route_add(i,j,i-1,j)
                    route_add(i,j,i,j+1)
                    route_add(i,j,i+1,j)
node_num = len(route_list) 
unsearched_nodes = list(range(node_num)) 
distance = [1000000] * node_num 
previous_nodes = [-1] * node_num 
distance[0] = 0 
    start=0
        index=distance.index(min_index,start)
        found=index in unsearched_nodes
             
            start=index+1

    posible_min_distance=100000000
    
            posible_min_distance=distance[node_index]
    target_min_index=get_target_min_index(posible_min_distance,distance,unsearched_nodes)
    unsearched_nodes.remove(target_min_index)
    target_edge=route_list[target_min_index]
                distance[index]=distance[ target_min_index]+route_dis
                previous_nodes[index]=target_min_index
print(num_of_white - distance[node_num - 1] - 1)