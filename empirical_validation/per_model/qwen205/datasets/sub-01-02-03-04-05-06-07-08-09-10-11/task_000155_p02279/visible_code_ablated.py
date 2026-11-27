sys.setrecursionlimit()
        
        
        
    '''
    Tは木の構造と見立てたdict
    uはTのノード
    '''
    
        
        

    '''
    一度にすべてのノードの深さを取得する関数(再帰的に処理を行う)。
    一気に全体の深さを求めるならばこちらの方がオーダーが小さい。
    pは現在扱う深さ
    '''
    
        get_all_depth(T,T[u].right,p)
        get_all_depth(T,T[u].left,)
     
    
        chilren.append(c)
        
     
          
        
        
        
    
    


[MASK]
        get_all_depth(T,node,0)
        
    print_for_a_node(T,node,D)