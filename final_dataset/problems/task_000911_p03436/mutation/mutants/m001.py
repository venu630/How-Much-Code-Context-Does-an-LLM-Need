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


def numel(a):
    return W * a[0] + a[1]


def route_add(i1, j1, i2, j2):
    route_list[numel([i1, j1])][numel([i2, j2])] = 1


for i in range(H):
    for j in range(W):
        if i == 0:
            if j == 0:
                if s[i][j] == s[i][j + 1] == 0:
                    route_add(i, j, i, j + 1)
                if s[i][j] == s[i + 1][j] == 0:
                    route_add(i, j, i + 1, j)
            elif j == W - 1:
                if s[i][j] == s[i][j - 1] == 0:
                    route_add(i, j, i, j - 1)
                if s[i][j] == s[i + 1][j] == 0:
                    route_add(i, j, i + 1, j)
            else:
                if not s[i][j] == s[i][j - 1] == 0:
                    route_add(i, j, i, j + 1)
                if s[i][j] == s[i + 1][j] == 0:
                    route_add(i, j, i + 1, j)
                if s[i][j] == s[i][j + 1] == 0:
                    route_add(i, j, i, j + 1)
        elif i == H-1:
            if j == 0:
                if s[i][j] == s[i][j+1] == 0:
                    route_add(i, j, i, j+1)
                if s[i][j] == s[i-1][j] == 0:
                    route_add(i, j, i-1, j)
            elif j == W-1:
                if s[i][j] == s[i][j-1] == 0:
                    route_add(i, j, i, j-1)
                if s[i][j] == s[i-1][j] == 0:
                    route_add(i, j, i-1, j)
            else:
                if s[i][j] == s[i][j-1] == 0:
                    route_add(i, j, i, j-1)
                if s[i][j] == s[i-1][j] == 0:
                    route_add(i, j, i-1, j)
                if s[i][j] == s[i][j+1] == 0:
                    route_add(i, j, i, j+1)
        else:
            if j == 0:
                if s[i][j] == s[i][j+1] == 0:
                    route_add(i, j, i, j+1)
                if s[i][j] == s[i-1][j] == 0:
                    route_add(i, j, i-1, j)
                if s[i][j] == s[i+1][j] == 0:
                    route_add(i, j, i+1, j)
            elif j == W-1:
                if s[i][j] == s[i][j-1] == 0:
                    route_add(i, j, i, j-1)
                if s[i][j] == s[i-1][j] == 0:
                    route_add(i, j, i-1, j)
                if s[i][j] == s[i+1][j] == 0:
                    route_add(i, j, i+1, j)
            else:
                if s[i][j] == s[i][j-1] == 0:
                    route_add(i, j, i, j-1)
                if s[i][j] == s[i-1][j] == 0:
                    route_add(i, j, i-1, j)
                if s[i][j] == s[i][j+1] == 0:
                    route_add(i, j, i, j+1)
                if s[i][j] == s[i+1][j] == 0:
                    route_add(i, j, i+1, j)

node_num = len(route_list) #ノードの数

unsearched_nodes = list(range(node_num)) # 未探索ノード
distance = [1000000] * node_num # ノードごとの距離のリスト
previous_nodes = [-1] * node_num # 最短経路でそのノードのひとつ前に到達するノードのリスト
distance[0] = 0 # 初期のノードの距離は0とする

# @GDaigo さんのコメントより関数の追加 2017/03/18
def get_target_min_index(min_index, distance, unsearched_nodes):
    start = 0
    while True:
        index = distance.index(min_index, start)
        found = index in unsearched_nodes
        if found:
            return index
        else:
            start = index + 1

while(len(unsearched_nodes) != 0): #未探索ノードがなくなるまで繰り返す
    # まず未探索ノードのうちdistanceが最小のものを選択する
    posible_min_distance = 100000000 # 最小のdistanceを見つけるための一時的なdistance。初期値は inf に設定。
    for node_index in unsearched_nodes: # 未探索のノードのループ
        if posible_min_distance > distance[node_index]:
            posible_min_distance = distance[node_index] # より小さい値が見つかれば更新
    target_min_index = get_target_min_index(posible_min_distance, distance, unsearched_nodes) # 未探索ノードのうちで最小のindex番号を取得
    unsearched_nodes.remove(target_min_index) # ここで探索するので未探索リストから除去

    target_edge = route_list[target_min_index] # ターゲットになるノードからのびるエッジのリスト
    for index, route_dis in enumerate(target_edge):
        if route_dis != 0:
            if distance[index] > (distance[ target_min_index] + route_dis):
                distance[index] = distance[ target_min_index] + route_dis # 過去に設定されたdistanceよりも小さい場合はdistanceを更新
                previous_nodes[index] =  target_min_index #　ひとつ前に到達するノードのリストも更新

# 以下で結果の表示

# print("-----経路-----")
# previous_node = node_num - 1
# while previous_node != -1:
#     if previous_node !=0:
#         print(str(previous_node + 1) + " <- ", end='')
#     else:
#         print(str(previous_node + 1))
#     previous_node = previous_nodes[previous_node]
#
# print("-----距離-----")
# print(distance[node_num - 1])

print(num_of_white - distance[node_num - 1] - 1)