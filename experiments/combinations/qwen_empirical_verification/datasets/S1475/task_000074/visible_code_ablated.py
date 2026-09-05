def is_equal(a,b):
     

def norm(v,i=2):
    
    
    for j in range(n):
        
     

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
            
         
    
    def __radd__(self,other):
        
         
        for i in range(n):
            
         
    
    def __iadd__(self, other):
        
        for i in range(n):
            
         

    def __sub__(self,others):
        
         
        for i in range(n):
            
         

    def __iadd__(self, other):
        
        for i in range(n):
            
         

    def __rsub__(self,others):
        
         
        for i in range(n):
            
         
    
    def __mul__(self,other):
        
        [MASK]

    def __rmul__(self,other):
        
        if isinstance(other,list):
            
            for i in range(n):
                
             
        else:
             
            for i in range(n):
                
             
    
    
    def __truediv__(self,other):
        """
        ベクトルのスカラー除法
        Vector/scalar
        """
        
         
        for i in range(n):
            
         
    
    def norm(self,i):
        """
        L{i}ノルム
        self.norm(i)
        """
         
    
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
                 
            else:
                 

class Segment:
    """
    線分クラス
    """
    def __init__(self,v1,v2):
        
        
    
    def length(self):
         

    def get_unit_vec(self):
        
        if dist != 0:
             
        else:
             
    
    def projection(self,vector):
        
        
         
    
    def is_vertical(self,other):
         
    
    def is_horizontal(self,other):
         
    
    def reflection(self,vector):
        
        
         
    
    def include(self,vector):
        
        if not is_equal(norm(proj-vector),0):
             
        else:
            
            
            for i in range(n):
                  
             
    
    def distance(self,other):
        if isinstance(other,Vector):
            
            if self.include(proj):
                 
                 
                ret.append(norm())
                ret.append(norm())
                 

    def ccw(self,vector):
        """
        線分に対して点が反時計回りの位置にある(1)か時計回りの位置にある(-1)か線分上にある(0)か
        """
        
        
        if self.include(vector):
             
        else:
            
            if cross[2] <= 0:
                 
            else:
                
    
    def intersect(self,segment):
        
        
        
        

        if ccw12*ccw13*ccw20*ccw21 == 0:
             
        else:
            if ccw12*ccw13 < 0 and ccw20*ccw21 < 0:
                 
            else:
                 







class Line(Segment):
    """
    直線クラス
    """
    def include(self,vector):
        
         


input()
for i in range(q):
    input()
    

for i in range(q):
    
    
    

    if S1.intersect(S2):
        print(1)
    else:
        print(0)