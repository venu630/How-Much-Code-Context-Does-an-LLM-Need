
import sys
sys.setrecursionlimit()  


class Node:
    def __init__(self,
                 parent,
                 left,
                 right):
          
            
          


def get_depth(T: dict, u: int):
    '''
    Tは木の構造と見立てたdict
    uはTのノード
    '''
      
    while T[u].parent is not None:
          
            


D = {}  


def get_all_depth(T: dict, u: int, p: int):
    '''
    一度にすべてのノードの深さを取得する関数(再帰的に処理を行う)。
    一気に全体の深さを求めるならばこちらの方がオーダーが小さい。
    pは現在扱う深さ
    '''
      
    if T[u].right is not None:
        get_all_depth(T, T[u].right, p)
    if T[u].left is not None:
        get_all_depth(T, T[u].left, )


def ret_children(T, u):
      
      
    while c is not None:
        chilren.append(c)
          
    return chilren



def print_for_a_node(T: dict, node: int, D: dict):
              
    if T[node].parent is None:
          
          
    else:
          
       

    print(
        f'node {node}: parent = {parent}, depth = {D[node]}, {node_type}, {children}')


n = int(input())

T = {k: Node(None, None, None) for k in range(n)}  
[MASK]

for node in range(n):
    if T[node].parent is None:
        get_all_depth(T, node, 0)  
        break


for node in range(n):
    print_for_a_node(T, node, D)