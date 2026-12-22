     
    
    
        
     
    """
    ベクトルクラス
    対応演算子
    +  : ベクトル和 
    -  : ベクトル差
    *  : スカラー倍、または内積
    /  : スカラー除法
    ** : 外積
    += : ベクトル和
    -= : ベクトル差
    *= : スカラー倍
    /= : スカラー除法
    メソッド
    self.norm(i) : L{i}ノルムを計算
    """
        
         
            
         
        
         
            
         
        
            
         
        
         
            
         
        
            
         
        
         
            
         
        
            
                
             
             
                
             
        
        [MASK]
        """
        ベクトルのスカラー除法
        Vector/scalar
        """
        
         
            
         
        """
        L{i}ノルム
        self.norm(i)
        """
         
        """
        外積
        self**other
        """
        
         
        
        
            x.append(0)
            y.append(0)
                
            
                 
                 
             
                 
                     
                    
                     
                     
    """
    線分クラス
    methods
    length()                 :
    get_unit_vec()           : 
    projection(vector)       :
    is_vertical(segment)     :
    is_horizontal(segment)   :
    reflection()             :
    include()                :
    distance()               :
    ccw()                    :
    intersect()              :
    intersect_point          :
    """
            
        
        
         
        
             
             
        
        
         
         
         
        
        
         
        
             
            
            
                  
             
            
                 
                 
                ret.append(norm())
                ret.append(norm())
                 
        """
        線分に対して点が反時計回りの位置にある(1)か時計回りの位置にある(-1)か線分上にある(0)か
        ただし、直線上にはあるが線分上にはない場合は反時計回りの位置にあると判定して1を返す。
        """
        
        
             
            
                 
                
        """
        線分の交差判定
        """
        
        
        
        
             
                 
                 
        """
        線分の交点
        """
        
        
           
             
             
    """
    直線クラス
    """
        
         
         
        
        
                 
                
                
                
                 
                 
                 
                
                
                
                
                
                
                 


    
    
