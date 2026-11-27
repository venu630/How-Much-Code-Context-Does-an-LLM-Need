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
            
         
        
            
            for i in range(n):
                
             
             
            for i in range(n):
                
             
        
        [MASK]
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
        
         
        
        
            x.append(0)
            y.append(0)
            for i in range(3):
                
            
                 
                 
             
                 
                     
                    
                     
                     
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
            
        
        
         
        
             
             
        
        
         
         
         
        
        
         
        
             
            
            
            for i in range(n):
                  
             
            
                 
                 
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
        
         
         
        
        
                 
                
                
                
                 
                 
                 
                
                
                
                
                
                
                 
x1,y1,r1=list(map(int,input().split()))
x2,y2,r2=list(map(int,input().split()))
circle1 = Circle(Vector([x1,y1]), r1)
circle2 = Circle(Vector([x2,y2]), r2)
p1,p2 = circle1.intersect_point(circle2)
    
    
print("{:.7f} {:.7f} {:.7f} {:.7f}".format(*p1,*p2))