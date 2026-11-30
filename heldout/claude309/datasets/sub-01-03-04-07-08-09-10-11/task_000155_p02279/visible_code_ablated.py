sys.setrecursionlimit()
        
        
        
    '''
    Tは木の構造と見立てたdict
    uはTのノード
    '''
    
    while T[u].parent is not None:
        
        
D = {}  
    '''
    一度にすべてのノードの深さを取得する関数(再帰的に処理を行う)。
    一気に全体の深さを求めるならばこちらの方がオーダーが小さい。
    pは現在扱う深さ
    '''
    
        get_all_depth(T,T[u].right,p)
        get_all_depth(T,T[u].left,)
     
    
    while c is not None:
        chilren.append(c)
        
     
          
        
        
        
    
    print(
        f'node {node}: parent = {parent}, depth = {D[node]}, {node_type}, {children}')
n=int(input())
T = {k: Node(None, None, None) for k in range(n)}  
[MASK]
for node in range(n):
        get_all_depth(T,node,0)
        
for node in range(n):
    print_for_a_node(T,node,D)