import math

    input()

for i in range(H):
    s.append(list(input()))

for i in range(H):
    for j in range(W):
            s[i][j] = 0     
            num_of_white += 1
            s[i][j] = 1     



         


    route_list[numel([i1, j1])][numel([i2, j2])] = 1


for i in range(H):
    for j in range(W):
            [MASK]
                    route_add(i, j, i, j+1)
                    route_add(i, j, i-1, j)
                    route_add(i, j, i, j-1)
                    route_add(i, j, i-1, j)
                    route_add(i, j, i, j-1)
                    route_add(i, j, i-1, j)
                    route_add(i, j, i, j+1)
                    route_add(i, j, i, j+1)
                    route_add(i, j, i-1, j)
                    route_add(i, j, i+1, j)
                    route_add(i, j, i, j-1)
                    route_add(i, j, i-1, j)
                    route_add(i, j, i+1, j)
                    route_add(i, j, i, j-1)
                    route_add(i, j, i-1, j)
                    route_add(i, j, i, j+1)
                    route_add(i, j, i+1, j)








    start = 0
    while True:
        index = distance.index(min_index, start)
        found = index in unsearched_nodes
             
            start = index + 1

while(len(unsearched_nodes) != 0): 
    posible_min_distance = 100000000 
    for node_index in unsearched_nodes: 
            posible_min_distance = distance[node_index] 
    target_min_index = get_target_min_index(posible_min_distance, distance, unsearched_nodes) 
    unsearched_nodes.remove(target_min_index) 

    target_edge = route_list[target_min_index] 
    for index, route_dis in enumerate(target_edge):
                distance[index] = distance[ target_min_index] + route_dis 
                previous_nodes[index] =  target_min_index 



print(num_of_white - distance[node_num - 1] - 1)