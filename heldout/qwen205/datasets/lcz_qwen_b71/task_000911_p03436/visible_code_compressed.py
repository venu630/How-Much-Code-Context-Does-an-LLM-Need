import math

H, W = map(int, input().split())

s = []
for i in range(H):
    s.append(list(input()))

num_of_white = 0
for i in range(H):
    for j in range(W):
        if s[i][j] == ".":
            s[i][j] = 0     # 白なら 0
            num_of_white += 1
        else:
            s[i][j] = 1     # 黒なら 1

route_list = [[0 for i in range(H*W)] for j in range(H*W)]

# ... 


 

def route_add(i1, j1, i2, j2):

    route_list[numel([i1, j1])][numel([i2, j2])] = 1
 


for i in range(H):

    for j in range(W):
        if i == 0:
            [MASK]

    # ... 

                if s[i][j] == s[i][j-1] == 0:
                    route_add(i, j, i, j-1)
                if s[i][j] == s[i-1][j] == 0:
                    route_add(i, j, i-1, j)
                if s[i][j] == s[i][j+1] == 0:
                    route_add(i, j, i, j+1)
                if s[i][j] == s[i+1][j] == 0:
                    route_add(i, j, i+1, j)
 

    # ... 

unsearched_nodes = list(range(node_num)) # 未探索ノード
distance = [1000000] * node_num # ノードごとの距離のリスト
previous_nodes = [-1] * node_num # 最短経路でそのノードのひとつ前に到達するノードのリスト
distance[0] = 0 # 初期のノードの距離は0とする
 

# @GDaigo さんのコメントより関数の追加 2017/03/18

# ... 