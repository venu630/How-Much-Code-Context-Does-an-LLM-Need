sys.setrecursionlimit(2**20)
        self.parent=parent
        self.left=left
        self.right=right
    '''
    Tは木の構造と見立てたdict
    uはTのノード
    '''
    d=0
        u=T[u].parent
        d+=1

    '''
    一度にすべてのノードの深さを取得する関数(再帰的に処理を行う)。
    一気に全体の深さを求めるならばこちらの方がオーダーが小さい。
    pは現在扱う深さ
    '''
    D[u]=p
    if T[u].right is not None:
        get_all_depth(T,T[u].right,p)
    if T[u].left is not None:
        get_all_depth(T,T[u].left,p+1)
    chilren= []
    c=T[u].left
        chilren.append(c)
        c=T[c].right
     
    node_type='internal node'if T[node].left is not None else'leaf'
    if T[node].parent is None:
        parent=-1
        node_type='root'
    else:
        parent=T[node].parent
    children=ret_children(T,node)
    print(
        f'node {node}: parent = {parent}, depth = {D[node]}, {node_type}, {children}')
input()

[MASK]
    if T[node].parent is None:
        get_all_depth(T,node,0)
        
    print_for_a_node(T,node,D)