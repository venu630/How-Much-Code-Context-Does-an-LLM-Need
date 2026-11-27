import math
       

    ret = 0
    n = len(v)
    for j in range(n):
        ret += abs(v[j])**i
     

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
        n = len(self)
        ret = [0]*n
        for i in range(n):
            ret[i] = super().__getitem__(i) + other.__getitem__(i)
         
    
        n = len(self)
        ret = [0]*n
        for i in range(n):
            ret[i] = other.__getitem__(i) + super().__getitem__(i)
         
    
        n = len(self)
        for i in range(n):
            self[i] += other.__getitem__(i)
         

        n = len(self) 
        ret = [0]*n
        for i in range(n):
            ret[i] = super().__getitem__(i) - others.__getitem__(i)
         

        n = len(self)
        for i in range(n):
            self[i] -= other.__getitem__(i)
         

        n = len(self) 
        ret = [0]*n
        for i in range(n):
            ret[i] = others.__getitem__(i) - super().__getitem__(i)
         
    
        n = len(self)
            ret = 0
            for i in range(n):
                ret += super().__getitem__(i)*other.__getitem__(i)
             
            ret = [0]*n
            for i in range(n):
                ret[i] = super().__getitem__(i)*other
             

        n = len(self)
        [MASK]
    
    
        """
        ベクトルのスカラー除法
        Vector/scalar
        """
        n = len(self)
        ret = [0]*n
        for i in range(n):
            ret[i] = super().__getitem__(i)/other
         
    
        """
        L{i}ノルム
        self.norm(i)
        """
         
    
        """
        外積
        self**other
        """
        n = len(self)
        ret = [0]*3
        x = self[:]
        y = other[:]
            x.append(0)
            y.append(0)
            for i in range(3):
                ret[0],ret[1],ret[2] = x[1]*y[2]-x[2]*y[1],x[2]*y[0]-x[0]*y[2],x[0]*y[1]-x[1]*y[0]
            ret = Vector(ret)
                 
                 
             
                 
                     
                     
                     
                       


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
            v1,v2 = v2,v1
        self.v1 = v1
        self.v2 = v2
    
         

        dist = norm(self.v2-self.v1)
             
             
    
        unit_vec = self.get_unit_vec()
        t = unit_vec*(vector-self.v1)
           
    
         
    
         
    
        projection = self.projection(vector)
        v = projection - vector
           
    
        proj = self.projection(vector)
             
            n = len(self.v1)
            f = True
            for i in range(n):
                f &= ((self.v1[i] <= vector[i] <= self.v2[i]) or (self.v2[i] <= vector[i] <=self.v1[i]))
             
    
            proj = self.projection(other)
                 
                ret = []
                ret.append(norm(self.v1-other))
                ret.append(norm(self.v2-other))
                 

        """
        線分に対して点が反時計回りの位置にある(1)か時計回りの位置にある(-1)か線分上にある(0)か
        ただし、直線上にはあるが線分上にはない場合は反時計回りの位置にあると判定して1を返す。
        """
        direction = self.v2 - self.v1
        v = vector - self.v1
             
            cross = direction**v
                 
                 
    
        """
        線分の交差判定
        """
        ccw12 = self.ccw(segment.v1)
        ccw13 = self.ccw(segment.v2)
        ccw20 = segment.ccw(self.v1)
        ccw21 = segment.ccw(self.v2)

             
                 
                 
    
        """
        線分の交点
        """
        d1 = norm(self.projection(segment.v1) - segment.v1)
        d2 = norm(self.projection(segment.v2) - segment.v2)
                 
    
             
                 



    """
    直線クラス
    """
        proj = self.projection(vector)
         
    
           


        self.c = vector
        self.r = r
    
                 
                d = other.distance(self.c)
                proj = other.projection(self.c)
                unit_v = other.get_unit_vec()
                t = (self.r**2 - d**2)**0.5
                      

                 
                d = norm(self.c - other.c)
                alpha = math.acos((self.r**2 + d**2 - other.r**2)/(2*d*self.r))
                L = other.c - self.c
                theta = L.angle()
                to1 = self.r*Vector([math.cos(theta + alpha), math.sin(theta + alpha)])
                to2 = self.r*Vector([math.cos(theta - alpha), math.sin(theta - alpha)])
                     

  input()
  input()
    p1,p2 = p2,p1
    p1,p2 = p2,p1
print("{:.7f} {:.7f} {:.7f} {:.7f}".format(*p1,*p2))