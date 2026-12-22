EPS = 10**(-9)
       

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
        [MASK]

        n = len(self)
        if isinstance(other,list):
            ret = 0
            for i in range(n):
                ret += super().__getitem__(i)*other.__getitem__(i)
             
        else:
            ret = [0]*n
            for i in range(n):
                ret[i] = super().__getitem__(i)*other
             
    
    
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
                 

    """
    線分クラス
    """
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
                 
                ret = []
                ret.append(norm(self.v1-other))
                ret.append(norm(self.v2-other))
                 

        """
        線分に対して点が反時計回りの位置にある(1)か時計回りの位置にある(-1)か線分上にある(0)か
        """
        direction = self.v2 - self.v1
        v = vector - self.v1
        if self.include(vector):
             
        else:
            cross = direction**v
            if cross[2] <= 0:
                 
            else:
                 
    
        ccw12 = self.ccw(segment.v1)
        ccw13 = self.ccw(segment.v2)
        ccw20 = segment.ccw(self.v1)
        ccw21 = segment.ccw(self.v2)

        if ccw12*ccw13*ccw20*ccw21 == 0:
             
        else:
            if ccw12*ccw13 < 0 and ccw20*ccw21 < 0:
                 
            else:
                 







    """
    直線クラス
    """
        proj = self.projection(vector)
         


q = int(input())
P0s,P1s,P2s,P3s = [0]*q,[0]*q,[0]*q,[0]*q
for i in range(q):
    tmp = list(map(int, input().split()))
    P0s[i],P1s[i],P2s[i],P3s[i] = Vector(tmp[0:2]),Vector(tmp[2:4]),Vector(tmp[4:6]),Vector(tmp[6:8])

for i in range(q):
    p0,p1,p2,p3 = P0s[i],P1s[i],P2s[i],P3s[i]
    S1 = Segment(p0,p1)
    S2 = Segment(p2,p3)

    if S1.intersect(S2):
        print(1)
    else:
        print(0)