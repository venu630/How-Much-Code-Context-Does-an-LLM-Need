input()
    s.append(list(input()))
        if s[i][j] == ".":
            s[i][j]=0
            num_of_white+=1
        else:
            s[i][j]=1
     
    route_list[numel([i1,j1])][numel([i2,j2])]=1
        if i == 0:
            [MASK]
        elif i == H-1:
            if j == 0:
                if s[i][j] == s[i][j+1] == 0:
                    route_add(i,j,i,j+1)
                if s[i][j] == s[i-1][j] == 0:
                    route_add(i,j,i-1,j)
            elif j == W-1:
                if s[i][j] == s[i][j-1] == 0:
                    route_add(i,j,i,j-1)
                if s[i][j] == s[i-1][j] == 0:
                    route_add(i,j,i-1,j)
            else:
                if s[i][j] == s[i][j-1] == 0:
                    route_add(i,j,i,j-1)
                if s[i][j] == s[i-1][j] == 0:
                    route_add(i,j,i-1,j)
                if s[i][j] == s[i][j+1] == 0:
                    route_add(i,j,i,j+1)
        else:
            if j == 0:
                if s[i][j] == s[i][j+1] == 0:
                    route_add(i,j,i,j+1)
                if s[i][j] == s[i-1][j] == 0:
                    route_add(i,j,i-1,j)
                if s[i][j] == s[i+1][j] == 0:
                    route_add(i,j,i+1,j)
            elif j == W-1:
                if s[i][j] == s[i][j-1] == 0:
                    route_add(i,j,i,j-1)
                if s[i][j] == s[i-1][j] == 0:
                    route_add(i,j,i-1,j)
                if s[i][j] == s[i+1][j] == 0:
                    route_add(i,j,i+1,j)
            else:
                if s[i][j] == s[i][j-1] == 0:
                    route_add(i,j,i,j-1)
                if s[i][j] == s[i-1][j] == 0:
                    route_add(i,j,i-1,j)
                if s[i][j] == s[i][j+1] == 0:
                    route_add(i,j,i,j+1)
                if s[i][j] == s[i+1][j] == 0:
                    route_add(i,j,i+1,j)





    start=0
        index=distance.index(min_index,start)
        found=index in unsearched_nodes
        if found:
             
        else:
            start=index+1

    posible_min_distance=100000000
    
        if posible_min_distance > distance[node_index]:
            posible_min_distance=distance[node_index]
    target_min_index=get_target_min_index(posible_min_distance,distance,unsearched_nodes)
    unsearched_nodes.remove(target_min_index)
    target_edge=route_list[target_min_index]
        if route_dis != 0:
            if distance[index] > (distance[ target_min_index] + route_dis):
                distance[index]=distance[ target_min_index]+route_dis
                previous_nodes[index]=target_min_index
print(num_of_white - distance[node_num - 1] - 1)