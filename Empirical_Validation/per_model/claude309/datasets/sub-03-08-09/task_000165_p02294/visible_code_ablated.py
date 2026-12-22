EPS = 10**(-9)
    return abs(a-b) < EPS

    import math
      
      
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
    
          
        [MASK]

          
        if isinstance(other,list):
              
            for i in range(n):
                  
            return ret
        else:
              
            for i in range(n):
                  
            return self.__class__(ret)
    
    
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

    """
    線分クラス
    """
          
          
    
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
                  
                ret.append(norm())
                ret.append(norm())
                return min(ret)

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
    
          
          
          
          

        if ccw12*ccw13*ccw20*ccw21 == 0:
            return True
        else:
            if ccw12*ccw13 < 0 and ccw20*ccw21 < 0:
                return True
            else:
                return False







    """
    直線クラス
    """
          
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