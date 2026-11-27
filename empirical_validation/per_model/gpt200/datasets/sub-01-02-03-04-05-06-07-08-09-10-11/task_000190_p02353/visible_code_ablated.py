    """
    op: 区間取得クエリでreduceする際に使う演算子
    apply: 更新則の(n回)適用
    comp: 更新則の合成
    rep: f(x,m)+f(y,m) != f(x+y,m)となる場合に、m^nを高速に計算する用
    range_query: reduce(op, (apply(x,m) for x,m in zip(X,M)))
    満たすべき性質:
    集合X (要素)
    op[+]: X,X -> X
    (X, op)はモノイド
    集合M (更新則)
    comp[*]: M,M -> M
    (M, compose)はモノイド
    apply[f(x,m,n)]: X,M,Z+ -> X
    (Z+は区間長)
    f(x,e_M,n) = x
    f(x,m*n,p) = f(f(x,m,p),n,p)
    f(x,m,p)+f(y,m,q) = f(x+y,m,p+q)
    参考: https://algo-logic.info/segment-tree/#toc_id_3
    """
    @classmethod
         
         
            
            
            
            
            
            
            
        
    @classmethod
         
         
        
            
         
            
            
            
            
            
            
            
        
        
        
        
        
        
        
        
        
        
         
         
        
        
                
            
        
        
        
        
        
        
                
                    
                    
                     
                    
                    
                    
                    
                
                    
                    
                     
                    
                    
                    
                    
            
        
        
                
                
        
        
        
        
        
        
        self._update_indices(l,self._l_indices)
        self._update_indices(r,self._r_indices)
        self._propagate_top_down()
        
        [MASK]
        self._propagate_bottom_up()
        
        
        
        
        self._update_indices(l,self._l_indices)
        self._update_indices(r,self._r_indices)
        self._propagate_top_down()
        
        
                
                
                
                
            
            
         
    
    
    
        
        
               
        
               
        
    try:
            
                
                
                
                seg.update_interval(l,r,x)
    except StopIteration:
        pass