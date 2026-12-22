import math

H, W = map(int, input().split())

s = []
for i in range(H):
    s.append(list(input()))

num_of_white = 0
for i in range(H):
    for j in range(W):
        if s[i][j] == ".":
                   
              
        else:
                   

route_list = [[0 for i in range(H*W)] for j in range(H*W)]


def numel(a):
    return W * a[0] + a[1]


def route_add(i1, j1, i2, j2):
        


for i in range(H):
    for j in range(W):
        if i == 0:
            [MASK]
        elif i == H-1:
            if j == 0:
                if s[i][j] == s[i][j+1] == 0:
                    route_add(i, j, i, )
                if s[i][j] == s[i-1][j] == 0:
                    route_add(i, j, , j)
            elif j == W-1:
                if s[i][j] == s[i][j-1] == 0:
                    route_add(i, j, i, )
                if s[i][j] == s[i-1][j] == 0:
                    route_add(i, j, , j)
            else:
                if s[i][j] == s[i][j-1] == 0:
                    route_add(i, j, i, )
                if s[i][j] == s[i-1][j] == 0:
                    route_add(i, j, , j)
                if s[i][j] == s[i][j+1] == 0:
                    route_add(i, j, i, )
        else:
            if j == 0:
                if s[i][j] == s[i][j+1] == 0:
                    route_add(i, j, i, )
                if s[i][j] == s[i-1][j] == 0:
                    route_add(i, j, , j)
                if s[i][j] == s[i+1][j] == 0:
                    route_add(i, j, , j)
            elif j == W-1:
                if s[i][j] == s[i][j-1] == 0:
                    route_add(i, j, i, )
                if s[i][j] == s[i-1][j] == 0:
                    route_add(i, j, , j)
                if s[i][j] == s[i+1][j] == 0:
                    route_add(i, j, , j)
            else:
                if s[i][j] == s[i][j-1] == 0:
                    route_add(i, j, i, )
                if s[i][j] == s[i-1][j] == 0:
                    route_add(i, j, , j)
                if s[i][j] == s[i][j+1] == 0:
                    route_add(i, j, i, )
                if s[i][j] == s[i+1][j] == 0:
                    route_add(i, j, , j)

node_num = len(route_list) 

unsearched_nodes = list(range(node_num)) 
distance = [1000000] * node_num 
previous_nodes = [-1] * node_num 
distance[0] = 0 

def get_target_min_index(min_index, distance, unsearched_nodes):
      
    while True:
           
            
        if found:
            return index
        else:
                

while(len(unsearched_nodes) != 0): 
       
    for node_index in unsearched_nodes: 
        if posible_min_distance > distance[node_index]:
               
         
    unsearched_nodes.remove(target_min_index) 

       
    for index, route_dis in enumerate(target_edge):
        if route_dis != 0:
            if distance[index] > (distance[ target_min_index] + route_dis):
                      
                    



print(num_of_white - distance[node_num - 1] - 1)