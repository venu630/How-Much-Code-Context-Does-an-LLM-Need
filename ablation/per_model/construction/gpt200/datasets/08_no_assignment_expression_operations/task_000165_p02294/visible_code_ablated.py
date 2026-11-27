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
          
        if isinstance(other,list):
              
            for i in range(n):
                  
            return ret
        else:
              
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
          
          
          
          
        if n == 2:
            x.append(0)
            y.append(0)
        if n == 2 or n == 3:
            for i in range(3):
                  
              
            if n == 2:
                return ret
            else:
                return ret

class Segment:
    """
    線分クラス
    """
    def __init__(self,v1,v2):
          
          
    
    def length(self):
        return norm(self.v1-self.v2)

    def get_unit_vec(self):
        #方向単位ベクトル
          
        if dist != 0:
            return (self.v2-self.v1)/dist
        else:
            return False
    
    def projection(self,vector):
        #射影点(線分を直線と見たときの)
          
          
        return self.v1 + t*unit_vec
    
    def is_vertical(self,other):
        #線分の直交判定
        return is_equal(0,self.get_unit_vec()*other.get_unit_vec())
    
    def is_horizontal(self,other):
        #線分の平行判定
        return is_equal(0,self.get_unit_vec()**other.get_unit_vec())
    
    def reflection(self,vector):
        #反射点(線分を直線と見たときの)
          
            
        return projection + vector
    
    def include(self,vector):
        #線分が点を含むか否か
          
        if not is_equal(norm(proj-vector),0):
            return False
        else:
              
              
            for i in range(n):
                           
            return f
    
    def distance(self,other):
        #点と線分の距離
        if isinstance(other,Vector):
              
            if self.include(proj):
                return norm(proj-other)
                  
                ret.append(norm())
                ret.append(norm())
                return min(ret)

    def ccw(self,vector):
        """
        線分に対して点が反時計回りの位置にある(1)か時計回りの位置にある(-1)か線分上にある(0)か
        """
            
            
        if self.include(vector):
            return 0
        else:
              
            if cross[2] <= 0:
                return 1
            else:
                return -1
    
    def intersect(self,segment):
          
          
          
          

        if ccw12*ccw13*ccw20*ccw21 == 0:
            return True
        else:
            if ccw12*ccw13 < 0 and ccw20*ccw21 < 0:
                return True
            else:
                return False







class Line(Segment):
    """
    直線クラス
    """
    #直線上に点が存在するか否か
    def include(self,vector):
          
        return is_equal(norm(proj-vector),0)


q = int(input())
P0s,P1s,P2s,P3s = [0]*q,[0]*q,[0]*q,[0]*q
for i in range(q):
       input()
      

for i in range(q):
      
      
      

    if S1.intersect(S2):
        print(1)
    else:
        print(0)