sys.setrecursionlimit()
    """
    init(init_val, ide_ele): 配列init_valで初期化 O(N)
    update(k, x): k番目の値をxに更新 O(N)
    query(l, r): 区間[l, r)をsegfuncしたものを返す O(logN)
    """
        """
        init_val: 配列の初期値
        segfunc: 区間にしたい操作
        ide_ele: 単位元
        n: 要素数
        num: n以上の最小の2のべき乗
        tree: セグメント木(1-index)
        """
        
        
        
         
         
            
            
        """
        k番目の値をxに更新
        k: index(0-index)
        x: update value
        """
        
        
            
            
        """
        [left, right)のsegfuncしたものを得る
        left: index(0-index)
        right: index(0-index)
        """
        
        
        
                
                
                
            
            
         
    """ 愚直解 """
         
    
        
                
                    
                
                
    
    
        
        
    
    """ DP + セグ木 """
         
    
         
    cnt_num[0].update(0,1)
    [MASK]
    
        
        
    
    
    
    resolve2()