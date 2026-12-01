# https://onlinejudge.u-aizu.ac.jp/courses/lesson/1/ALDS1/7/ALDS1_7_A
# 図参照
# 配列を3つ用意してもよいがここではクラスを定義する。
# 本ではNILを-1としていたがここではNoneとして実装する（どっちのほうがいいんだろう）

import sys
sys.setrecursionlimit(2**20)  # 再帰回数上限の向上


class Node:
    def __init__(self,
                 parent,
                 left,
                 right):
        self.parent = parent
        self.left = left  # 一番左の**子**ノードということに注意
        self.right = right


def get_depth(T: dict, u: int):
    '''
    Tは木の構造と見立てたdict
    uはTのノード
    '''
    d = 0
    while T[u].parent is not None:
        u = T[u].parent
        d += 1  # 親をたどりながらdを増やしていく。


D = {}  # 深さを保存しておく用のdict


def get_all_depth(T: dict, u: int, p: int):
    '''
    一度にすべてのノードの深さを取得する関数(再帰的に処理を行う)。
    一気に全体の深さを求めるならばこちらの方がオーダーが小さい。
    pは現在扱う深さ
    '''
    D[u] = p
    # ココらへんの動きは図を参照、ふさごとに深さ優先探索している感じ
    if T[u].right is not None:
        # 右の兄弟ノード(深さは同じ)から入れていく
        get_all_depth(T, T[u].right, p)
    if T[u].left is not None:
        # 兄弟を入れ終わったら次は下のふさへ
        get_all_depth(T, T[u].left, p+1)


def ret_children(T, u):
    chilren = []
    c = T[u].left
    while c is not None:
        chilren.append(c)
        c = T[c].right
    return chilren

# 答え出力用


def print_for_a_node(T: dict, node: int, D: dict):
    node_type = 'internal node' if T[node].left is not None else 'leaf'
    if T[node].parent is None:
        parent = -1
        node_type = 'root'
    else:
        parent = T[node].parent
    children = ret_children(T, node)

    print(
        f'node {node}: parent = {parent}, depth = {D[node]}, {node_type}, {children}')


# この問題は入力をNoneに適する形に整形するのも少し難しい
n = int(input())

T = {k: Node(None, None, None) for k in range(n)}  # pythonぽくないけど初期化
Looking at the code, I need to fill in the part that reads the input and builds the tree structure using the left-child, right-sibling representation.

For each node, I need to:
1. Read the node ID, its degree k, and its children
2. Set parent relationships
3. Set left (leftmost child) and right (right sibling) pointers

The key insight for left-child, right-sibling representation:
- `T[u].left` = leftmost child of u
- `T[u].right` = immediate right sibling of u
- Children are linked via their `right` pointers

For each node's children list `[c1, c2, ..., ck]`:
- `T[u].left = c1` (leftmost child)
- `T[c1].right = c2`, `T[c2].right = c3`, etc. (siblings linked right)
- Each child's parent = u

for _ in range(n):
    line = list(map(int, input().split()))
    u = line[0]
    k = line[1]
    children = line[2:2+k]
    if k > 0:
        T[u].left = children[0]
        for i, c in enumerate(children):
            T[c].parent = u
            if i + 1 < k:
                T[c].right = children[i+1]

for node in range(n):
    if T[node].parent is None:
        get_all_depth(T, node, 0)  # rootを入れなければいけないことに注意
        # Dに深さが入った
        break

# print(n)
# print(T)
# print(D)

for node in range(n):
    print_for_a_node(T, node, D)

