import math
EPS = 10**(-9)
def is_equal(a,b):
    return abs(a-b) < EPS

def norm(v,i=2):
      
      
    for j in range(n):
          
    return math.pow(ret,1/i)

class Vector(list):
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
    def __add__(self,other):
          
          
        for i in range(n):
                
        return self.__class__(ret)
    
    def __radd__(self,other):
          
          
        for i in range(n):
                
        return self.__class__(ret)
    
    def __iadd__(self, other):
          
        for i in range(n):
              
        return self

    def __sub__(self,others):
           
          
        for i in range(n):
                
        return self.__class__(ret)

    def __isub__(self, other):
          
        for i in range(n):
              
        return self

    def __rsub__(self,others):
           
          
        for i in range(n):
                
        return self.__class__(ret)
    
    def __mul__(self,other):
          
              
            for i in range(n):
                  
            return ret
              
            for i in range(n):
                  
            return self.__class__(ret)

    def __rmul__(self,other):
          
        [MASK]
    
    
    def __truediv__(self,other):
        """
        ベクトルのスカラー除法
        Vector/scalar
        """
          
          
        for i in range(n):
              
        return self.__class__(ret)
    
    def norm(self,i):
        """
        L{i}ノルム
        self.norm(i)
        """
        return norm(self,i)
    
    def __pow__(self,other):
        """
        外積
        self**other
        """
          
          
          
          
            x.append(0)
            y.append(0)
            for i in range(3):
                  
              
                return ret
                return ret
    def angle(self):
            return False
                return False
                    return math.pi/2
                    return -math.pi/2
                    return math.atan(super().__getitem__(1)/super().__getitem__(0))
                    return math.atan(super().__getitem__(1)/super().__getitem__(0)) + math.pi


class Segment:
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
    def __init__(self,v1,v2):
              
          
          
    
    def length(self):
        return norm(self.v1-self.v2)

    def get_unit_vec(self):
          
            return (self.v2-self.v1)/dist
            return False
    
    def projection(self,vector):
          
          
        return self.v1 + t*unit_vec
    
    def is_vertical(self,other):
        return is_equal(0,self.get_unit_vec()*other.get_unit_vec())
    
    def is_horizontal(self,other):
        return is_equal(0,self.get_unit_vec()**other.get_unit_vec())
    
    def reflection(self,vector):
          
            
        return projection + vector
    
    def include(self,vector):
          
            return False
              
              
            for i in range(n):
                           
            return f
    
    def distance(self,other):
              
                return norm(proj-other)
                  
                ret.append(norm())
                ret.append(norm())
                return min(ret)

    def ccw(self,vector):
        """
        線分に対して点が反時計回りの位置にある(1)か時計回りの位置にある(-1)か線分上にある(0)か
        ただし、直線上にはあるが線分上にはない場合は反時計回りの位置にあると判定して1を返す。
        """
            
            
            return 0
              
                return 1
                return -1
    
    def intersect(self,segment):
        """
        線分の交差判定
        """
          
          
          
          

            return True
                return True
                return False
    
    def intersect_point(self,segment):
        """
        線分の交点
        """
            
            
        return segment.v1 + (d1/(d1 + d2)) * (segment.v2 - segment.v1)
    
    def angle(self):
            return math.pi/2
            return math.atan((self.v2[1] - self.v1[1])/(self.v2[0] - self.v1[0]))



class Line(Segment):
    """
    直線クラス
    """
    def include(self,vector):
          
        return is_equal(norm(proj-vector),0)
    
    def distance(self,vector):
        return norm(self.projection(vector) - vector)


class Circle():
    def __init__(self,vector,r):
          
          
    
    def intersect_point(self,other):
                return False
                  
                  
                  
                    
                return proj + t*unit_v, proj - t*unit_v

                return False
                    
                      
                    
                  
                       
                       
                return self.c+ to1, self.c + to2

x1,y1,r1 = list(map(int,input().split()))
x2,y2,r2 = list(map(int,input().split()))
circle1 = Circle(Vector([x1,y1]), r1)
circle2 = Circle(Vector([x2,y2]), r2)
p1,p2 = circle1.intersect_point(circle2)
      
      
print("{:.7f} {:.7f} {:.7f} {:.7f}".format(*p1,*p2))