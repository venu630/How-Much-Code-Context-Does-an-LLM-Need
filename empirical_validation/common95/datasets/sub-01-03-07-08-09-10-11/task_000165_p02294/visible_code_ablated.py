EPS = 10**(-9)
     
    
    
    for j in range(n):
        
     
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
        
         
        for i in range(n):
            
         
        
         
        for i in range(n):
            
         
        
        for i in range(n):
            
         
        
         
        for i in range(n):
            
         
        
        for i in range(n):
            
         
        
         
        for i in range(n):
            
         
        
        [MASK]
        
        if isinstance(other,list):
            
            for i in range(n):
                
             
        else:
             
            for i in range(n):
                
             
        """
        ベクトルのスカラー除法
        Vector/scalar
        """
        
         
        for i in range(n):
            
         
        """
        L{i}ノルム
        self.norm(i)
        """
         
        """
        外積
        self**other
        """
        
         
        
        
        if n == 2:
            x.append(0)
            y.append(0)
        if n == 2 or n == 3:
            for i in range(3):
                
            
            if n == 2:
                 
            else:
                 
    """
    線分クラス
    """
        
        
         
        
        if dist != 0:
             
        else:
             
        
        
         
         
         
        
        
         
        
        if not is_equal(norm(proj-vector),0):
             
        else:
            
            
            for i in range(n):
                  
             
        if isinstance(other,Vector):
            
            if self.include(proj):
                 
                 
                ret.append(norm())
                ret.append(norm())
                 
        """
        線分に対して点が反時計回りの位置にある(1)か時計回りの位置にある(-1)か線分上にある(0)か
        """
        
        
        if self.include(vector):
             
        else:
            
            if cross[2] <= 0:
                 
            else:
                
        
        
        
        
        if ccw12*ccw13*ccw20*ccw21 == 0:
             
        else:
            if ccw12*ccw13 < 0 and ccw20*ccw21 < 0:
                 
            else:
                 
    """
    直線クラス
    """
        
         
q=int(input())
P0s,P1s,P2s,P3s = [0]*q,[0]*q,[0]*q,[0]*q
for i in range(q):
    input()
    
for i in range(q):
    
    
    
    if S1.intersect(S2):
        print(1)
    else:
        print(0)