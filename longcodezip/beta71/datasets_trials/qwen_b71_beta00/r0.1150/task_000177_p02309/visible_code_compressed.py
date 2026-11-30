import math
EPS = 10**(-9)


def is_equal(a,b):
    return abs(a-b) < EPS

# ... 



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

# ... 









    def __rmul__(self,other):
        n = len(self)
        [MASK]

# ... 
























    
    def intersect_point(self,other):

    # ... 