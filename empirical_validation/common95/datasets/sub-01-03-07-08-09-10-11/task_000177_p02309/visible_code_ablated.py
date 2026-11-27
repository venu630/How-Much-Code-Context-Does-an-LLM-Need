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
            
         
        
        if isinstance(other,list):
            
            for i in range(n):
                
             
        else:
             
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
        
         
        
        
        if n == 2:
            x.append(0)
            y.append(0)
        if n == 2 or n == 3:
            for i in range(3):
                
            
            if n == 2:
                 
            else:
                 
        if len(self) != 2:
             
        else:
            if is_equal(super().__getitem__(0), 0) and is_equal(super().__getitem__(1), 0):
                 
            elif is_equal(super().__getitem__(0), 0):
                if super().__getitem__(1) > 0:
                     
                elif super().__getitem__(1) < 0:
                    
            else:
                if super().__getitem__(0) > 0:
                     
                elif super().__getitem__(0) < 0:
                     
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
        if v2[0] < v1[0]:
            
        
        
         
        
        if dist != 0:
             
        else:
             
        
        
         
         
         
        
        
         
        
        if not is_equal(norm(proj-vector),0):
             
        else:
            
            
            for i in range(n):
                  
             
        if isinstance(other,Vector):
            
            if self.include(proj):
                 
            else:
                 
                ret.append(norm())
                ret.append(norm())
                 
        """
        線分に対して点が反時計回りの位置にある(1)か時計回りの位置にある(-1)か線分上にある(0)か
        ただし、直線上にはあるが線分上にはない場合は反時計回りの位置にあると判定して1を返す。
        """
        
        
        if self.include(vector):
             
        else:
            
            if cross[2] <= 0:
                 
            else:
                
        """
        線分の交差判定
        """
        
        
        
        
        if ccw12*ccw13*ccw20*ccw21 == 0:
             
        else:
            if ccw12*ccw13 < 0 and ccw20*ccw21 < 0:
                 
            else:
                 
        """
        線分の交点
        """
        
        
           
        if is_equal(self.v2[0] - self.v1[0], 0):
             
        else:
             
    """
    直線クラス
    """
        
         
         
        
        
        if isinstance(other, Line):
            if other.distance(self.c) > self.r:
                 
            else:
                
                
                
                 
                 
        if isinstance(other,Circle):
            if norm(self.c - other.c) > self.r + other.r:
                 
            else:
                
                
                
                
                
                
                 
x1,y1,r1=list(map(int,input().split()))
x2,y2,r2=list(map(int,input().split()))
circle1 = Circle(Vector([x1,y1]), r1)
circle2 = Circle(Vector([x2,y2]), r2)
p1,p2 = circle1.intersect_point(circle2)
if p2[0] < p1[0]:
    
elif p2[0] == p1[0]:
    
print("{:.7f} {:.7f} {:.7f} {:.7f}".format(*p1,*p2))