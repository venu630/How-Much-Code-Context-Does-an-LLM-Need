#
# 　　  ⋀_⋀　 

#　　  (･ω･)  
# .／ Ｕ ∽ Ｕ＼

#  │＊　合　＊│
#  │＊　格　＊│ 
#  │＊　祈　＊│ 
#  │＊　願　＊│ 
#  │＊　　　＊│ 
#      ￣

#
import sys

# ... 




def MI(): return map(int,input().split())

# ... 


def MI_(): return map(INT_,input().split())


def LI(): return list(MI())


def LI_(): return [int(x) - 1 for x in input().split()]

# ... 


def LIN(n:int): return [I() for _ in range(n)]


def LLIN(n: int): return [LI() for _ in range(n)]

# ... 










    def __add__(self, other):
        if isinstance(other, ModInt):
            return ModInt(self.x + other.x)
        else:
            return ModInt(self.x + other)

    __radd__ = __add__

# ... 




    def __mul__(self, other):
        if isinstance(other, ModInt):
            return ModInt(self.x * other.x)
        else:
            return ModInt(self.x * other)

    __rmul__ = __mul__

# ... 



            

    def __pow__(self, other):
        if isinstance(other, ModInt):
            return ModInt(pow(self.x, other.x, mod))
        else:
            return ModInt(pow(self.x, other, mod))

# ... 


def main():
    N,M=MI()
    [MASK]
if __name__ == '__main__':
    main()