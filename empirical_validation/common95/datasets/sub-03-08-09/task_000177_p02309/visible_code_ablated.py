import math
EPS = 10**(-9)
    return abs(a-b) < EPS

      
      
    for j in range(n):
          
    return math.pow(ret,1/i)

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
                
        return self.__class__(ret)
    
          
          
        for i in range(n):
                
        return self.__class__(ret)
    
          
        for i in range(n):
              
        return self

           
          
        for i in range(n):
                
        return self.__class__(ret)

          
        for i in range(n):
              
        return self

           
          
        for i in range(n):
                
        return self.__class__(ret)
    
          
        if isinstance(other,list):
              
            for i in range(n):
                  
            return ret
        else:
              
            for i in range(n):
                  
            return self.__class__(ret)

          
        [MASK]
    
    
        """
        ベクトルのスカラー除法
        Vector/scalar
        """
          
          
        for i in range(n):
              
        return self.__class__(ret)
    
        """
        L{i}ノルム
        self.norm(i)
        """
        return norm(self,i)
    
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
                return ret
            else:
                return ret
        if len(self) != 2:
            return False
        else:
            if is_equal(super().__getitem__(0), 0) and is_equal(super().__getitem__(1), 0):
                return False
            elif is_equal(super().__getitem__(0), 0):
                if super().__getitem__(1) > 0:
                    return math.pi/2
                elif super().__getitem__(1) < 0:
                    return -math.pi/2
            else:
                if super().__getitem__(0) > 0:
                    return math.atan(super().__getitem__(1)/super().__getitem__(0))
                elif super().__getitem__(0) < 0:
                    return math.atan(super().__getitem__(1)/super().__getitem__(0)) + math.pi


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
              
          
          
    
        return norm(self.v1-self.v2)

          
        if dist != 0:
            return (self.v2-self.v1)/dist
        else:
            return False
    
          
          
        return self.v1 + t*unit_vec
    
        return is_equal(0,self.get_unit_vec()*other.get_unit_vec())
    
        return is_equal(0,self.get_unit_vec()**other.get_unit_vec())
    
          
            
        return projection + vector
    
          
        if not is_equal(norm(proj-vector),0):
            return False
        else:
              
              
            for i in range(n):
                           
            return f
    
        if isinstance(other,Vector):
              
            if self.include(proj):
                return norm(proj-other)
            else:
                  
                ret.append(norm())
                ret.append(norm())
                return min(ret)

        """
        線分に対して点が反時計回りの位置にある(1)か時計回りの位置にある(-1)か線分上にある(0)か
        ただし、直線上にはあるが線分上にはない場合は反時計回りの位置にあると判定して1を返す。
        """
            
            
        if self.include(vector):
            return 0
        else:
              
            if cross[2] <= 0:
                return 1
            else:
                return -1
    
        """
        線分の交差判定
        """
          
          
          
          

        if ccw12*ccw13*ccw20*ccw21 == 0:
            return True
        else:
            if ccw12*ccw13 < 0 and ccw20*ccw21 < 0:
                return True
            else:
                return False
    
        """
        線分の交点
        """
            
            
        return segment.v1 + (d1/(d1 + d2)) * (segment.v2 - segment.v1)
    
        if is_equal(self.v2[0] - self.v1[0], 0):
            return math.pi/2
        else:
            return math.atan((self.v2[1] - self.v1[1])/(self.v2[0] - self.v1[0]))



    """
    直線クラス
    """
          
        return is_equal(norm(proj-vector),0)
    
        return norm(self.projection(vector) - vector)


          
          
    
        if isinstance(other, Line):
            if other.distance(self.c) > self.r:
                return False
            else:
                  
                  
                  
                    
                return proj + t*unit_v, proj - t*unit_v

        if isinstance(other,Circle):
            if norm(self.c - other.c) > self.r + other.r:
                return False
            else:
                    
                      
                    
                  
                       
                       
                return self.c+ to1, self.c + to2

x1,y1,r1 = list(map(int,input().split()))
x2,y2,r2 = list(map(int,input().split()))
circle1 = Circle(Vector([x1,y1]), r1)
circle2 = Circle(Vector([x2,y2]), r2)
p1,p2 = circle1.intersect_point(circle2)
if p2[0] < p1[0]:
      
elif p2[0] == p1[0]:
      
print("{:.7f} {:.7f} {:.7f} {:.7f}".format(*p1,*p2))