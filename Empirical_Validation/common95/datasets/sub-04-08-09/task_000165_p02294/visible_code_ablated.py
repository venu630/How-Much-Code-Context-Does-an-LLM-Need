EPS = 10**(-9)
def is_equal(a,b):
    return abs(a-b) < EPS

def norm(v,i=2):
    import math
      
      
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

    def __iadd__(self, other):
          
        for i in range(n):
              
        return self

    def __rsub__(self,others):
           
          
        for i in range(n):
                
        return self.__class__(ret)
    
    def __mul__(self,other):
          
        [MASK]

    def __rmul__(self,other):
          
              
            for i in range(n):
                  
            return ret
              
            for i in range(n):
                  
            return self.__class__(ret)
    
    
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

class Segment:
    """
    線分クラス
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
        """
            
            
            return 0
              
                return 1
                return -1
    
    def intersect(self,segment):
          
          
          
          

            return True
                return True
                return False







class Line(Segment):
    """
    直線クラス
    """
    def include(self,vector):
          
        return is_equal(norm(proj-vector),0)


q = int(input())
P0s,P1s,P2s,P3s = [0]*q,[0]*q,[0]*q,[0]*q
for i in range(q):
       input()
      

for i in range(q):
      
      
      

        print(1)
        print(0)