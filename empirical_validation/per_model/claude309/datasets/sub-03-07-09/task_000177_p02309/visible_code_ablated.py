import math
EPS = 10**(-9)
       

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
        if isinstance(other,list):
            ret = 0
            for i in range(n):
                ret += super().__getitem__(i)*other.__getitem__(i)
             
        else:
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
        if n == 2:
            x.append(0)
            y.append(0)
        if n == 2 or n == 3:
            for i in range(3):
                ret[0],ret[1],ret[2] = x[1]*y[2]-x[2]*y[1],x[2]*y[0]-x[0]*y[2],x[0]*y[1]-x[1]*y[0]
            ret = Vector(ret)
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
            v1,v2 = v2,v1
        self.v1 = v1
        self.v2 = v2
    
         

        dist = norm(self.v2-self.v1)
        if dist != 0:
             
        else:
             
    
        unit_vec = self.get_unit_vec()
        t = unit_vec*(vector-self.v1)
           
    
         
    
         
    
        projection = self.projection(vector)
        v = projection - vector
           
    
        proj = self.projection(vector)
        if not is_equal(norm(proj-vector),0):
             
        else:
            n = len(self.v1)
            f = True
            for i in range(n):
                f &= ((self.v1[i] <= vector[i] <= self.v2[i]) or (self.v2[i] <= vector[i] <=self.v1[i]))
             
    
        if isinstance(other,Vector):
            proj = self.projection(other)
            if self.include(proj):
                 
            else:
                ret = []
                ret.append(norm(self.v1-other))
                ret.append(norm(self.v2-other))
                 

        """
        線分に対して点が反時計回りの位置にある(1)か時計回りの位置にある(-1)か線分上にある(0)か
        ただし、直線上にはあるが線分上にはない場合は反時計回りの位置にあると判定して1を返す。
        """
        direction = self.v2 - self.v1
        v = vector - self.v1
        if self.include(vector):
             
        else:
            cross = direction**v
            if cross[2] <= 0:
                 
            else:
                 
    
        """
        線分の交差判定
        """
        ccw12 = self.ccw(segment.v1)
        ccw13 = self.ccw(segment.v2)
        ccw20 = segment.ccw(self.v1)
        ccw21 = segment.ccw(self.v2)

        if ccw12*ccw13*ccw20*ccw21 == 0:
             
        else:
            if ccw12*ccw13 < 0 and ccw20*ccw21 < 0:
                 
            else:
                 
    
        """
        線分の交点
        """
        d1 = norm(self.projection(segment.v1) - segment.v1)
        d2 = norm(self.projection(segment.v2) - segment.v2)
                 
    
        if is_equal(self.v2[0] - self.v1[0], 0):
             
        else:
                 



    """
    直線クラス
    """
        proj = self.projection(vector)
         
    
           


        self.c = vector
        self.r = r
    
        if isinstance(other, Line):
            if other.distance(self.c) > self.r:
                 
            else:
                d = other.distance(self.c)
                proj = other.projection(self.c)
                unit_v = other.get_unit_vec()
                t = (self.r**2 - d**2)**0.5
                      

        if isinstance(other,Circle):
            if norm(self.c - other.c) > self.r + other.r:
                 
            else:
                d = norm(self.c - other.c)
                alpha = math.acos((self.r**2 + d**2 - other.r**2)/(2*d*self.r))
                L = other.c - self.c
                theta = L.angle()
                to1 = self.r*Vector([math.cos(theta + alpha), math.sin(theta + alpha)])
                to2 = self.r*Vector([math.cos(theta - alpha), math.sin(theta - alpha)])
                     

x1,y1,r1 = list(map(int,input().split()))
x2,y2,r2 = list(map(int,input().split()))
circle1 = Circle(Vector([x1,y1]), r1)
circle2 = Circle(Vector([x2,y2]), r2)
p1,p2 = circle1.intersect_point(circle2)
if p2[0] < p1[0]:
    p1,p2 = p2,p1
elif p2[0] == p1[0]:
    p1,p2 = p2,p1
print("{:.7f} {:.7f} {:.7f} {:.7f}".format(*p1,*p2))