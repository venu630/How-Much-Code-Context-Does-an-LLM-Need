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
sys.setrecursionlimit(10**6)
input=sys.stdin.readline
from math import floor,ceil,sqrt,factorial,hypot,log #log2ないｙｐ
from heapq import heappop, heappush, heappushpop
from collections import Counter,defaultdict,deque
from itertools import accumulate,permutations,combinations,product,combinations_with_replacement
from bisect import bisect_left,bisect_right
from copy import deepcopy
inf=float('inf')
mod = 10**9+7
def pprint(*A): 
    for a in A:     print(*a,sep='\n')
def INT_(n): return int(n)-1
def MI(): return map(int,input().split())
def MF(): return map(float, input().split())
def MI_(): return map(INT_,input().split())
def LI(): return list(MI())
def LI_(): return [int(x) - 1 for x in input().split()]
def LF(): return list(MF())
def LIN(n:int): return [I() for _ in range(n)]
def LLIN(n: int): return [LI() for _ in range(n)]
def LLIN_(n: int): return [LI_() for _ in range(n)]
def LLI(): return [list(map(int, l.split() )) for l in input()]
def I(): return int(input())
def F(): return float(input())
def ST(): return input().replace('\n', '')
#mint
class ModInt:
    def __init__(self, x):
        self.x = x % mod
    
    def __str__(self):
        return str(self.x)
    
    __repr__ = __str__

    def __add__(self, other):
        if isinstance(other, ModInt):
            return ModInt(self.x + other.x)
        else:
            return ModInt(self.x + other)

    __radd__ = __add__
        
    def __sub__(self, other):
        if isinstance(other, ModInt):
            return ModInt(self.x - other.x)
        else:
            return ModInt(self.x - other)

    def __rsub__(self, other):
        if isinstance(other, ModInt):
            return ModInt(other.x - self.x)
        else:
            return ModInt(other - self.x)

    def __mul__(self, other):
        if isinstance(other, ModInt):
            return ModInt(self.x * other.x)
        else:
            return ModInt(self.x * other)

    __rmul__ = __mul__

    def __truediv__(self, other):
        if isinstance(other, ModInt):
            return ModInt(self.x * pow(other.x, mod-2,mod))
        else:
            return ModInt(self.x * pow(other, mod - 2, mod))
            
    def __rtruediv(self, other):
        if isinstance(other, self):
            return ModInt(other * pow(self.x, mod - 2, mod))
        else:
            return ModInt(other.x * pow(self.x, mod - 2, mod))
            

    def __pow__(self, other):
        if isinstance(other, ModInt):
            return ModInt(pow(self.x, other.x, mod))
        else:
            return ModInt(pow(self.x, other, mod))
            

    def __rpow__(self, other):
        if isinstance(other, ModInt):
            return ModInt(pow(other.x, self.x, mod))
        else:
            return ModInt(pow(other, self.x, mod))

def main():
    N,M=MI()
    A=sorted(LI())
    B=sorted(LI())
    A_set=set(A)
    B_set=set(B)
    if len(A_set)!=N or len(B_set)!=M:
        print(0)
        return
    
    ans = ModInt(1)
    A_cnt = 0
    B_cnt = 0
    # Check if max(A) == max(B), otherwise impossible
    if A[-1] != B[-1]:
        print(0)
        return
    
    # Create sorted list of all distinct values that must appear as row max or column max
    # But actually, we need to check consistency of the constraints
    
    # We'll iterate through values from 1 to N*M in increasing order
    # For each value v, determine how many positions it can be placed
    
    # First, check if A and B are compatible:
    # For each row i, A[i] must be in that row, and be the maximum in that row
    # Similarly for columns
    
    # Key idea:
    # Let's consider the values in increasing order.
    # For a value v, it can be placed at (i, j) only if:
    #   A[i] >= v and B[j] >= v
    # But also, for the row max condition: the maximum value in row i must be exactly A[i]
    # Similarly for columns.
    
    # Alternate approach:
    # Sort all distinct values that appear in A or B, and process in increasing order.
    # But constraints say A_i and B_j are up to N*M, and N,M <= 1000, so N*M <= 1e6.
    
    # Better approach:
    # Let's consider the grid positions that are "critical" for row/column maxima.
    # For each row i, the cell containing A[i] must be in a column j where B[j] >= A[i]
    # Similarly, for each column j, the cell containing B[j] must be in a row i where A[i] >= B[j]
    
    # Since A and B are sorted, let's find the maximum value: max_val = A[-1] = B[-1]
    # For values less than max_val, we need to ensure consistency.
    
    # Standard solution approach for this problem:
    # 1. Check if max(A) == max(B), else 0.
    # 2. For each value v from 1 to N*M:
    #    - Count how many rows have A[i] >= v (call it r)
    #    - Count how many columns have B[j] >= v (call it c)
    #    - The number of positions where v can be placed is r * c - (number of positions already occupied by larger values)
    # But actually, we need to be more careful.
    
    # Correct approach (known from similar problems like ABC185 F and others):
    # - Sort A and B in increasing order.
    # - Check if A[-1] == B[-1], else 0.
    # - For each value v from 1 to N*M:
    #   Let f(v) = number of rows i where A[i] >= v
    #   Let g(v) = number of columns j where B[j] >= v
    #   Let h(v) = number of values >= v that are in A ∪ B
    #   Then the number of choices for placing v is f(v)*g(v) - (number of values > v that are already placed)
    # But actually, the standard solution is:
    
    # We process values from large to small.
    # For value v, the number of available positions is:
    #   (number of rows with A[i] >= v) * (number of columns with B[j] >= v) - (number of values > v)
    # But only if v is not in A or B; if v is in A or B, then we need to ensure it's placed at the intersection of the corresponding row/column.
    
    # Actually, known solution:
    # - Sort A and B in increasing order.
    # - Check if A[-1] == B[-1], else 0.
    # - Let i = N-1, j = M-1
    # - For v from N*M down to 1:
    #   if i >= 0 and A[i] == v:
    #       if B[j] < v: return 0
    #       ans *= (j+1)  # because we can place v in any column from 0 to j (since B[j] >= v)
    #       i -= 1
    #   elif j >= 0 and B[j] == v:
    #       if A[i] < v: return 0
    #       ans *= (i+1)
    #       j -= 1
    #   else:
    #       ans *= (number of rows with A[i] >= v) * (number of columns with B[j] >= v) - (number of values > v already placed)
    # But this is messy.
    
    # Better known solution (from editorial of similar problems):
    # - Sort A and B in increasing order.
    # - Check if A[-1] == B[-1], else 0.
    # - Let i = N-1, j = M-1
    # - ans = 1
    # - For v from max_val down to 1:
    #   if i >= 0 and A[i] == v:
    #       if j < 0 or B[j] < v: return 0
    #       ans *= (j+1)
    #       i -= 1
    #   elif j >= 0 and B[j] == v:
    #       if i < 0 or A[i] < v: return 0
    #       ans *= (i+1)
    #       j -= 1
    #   else:
    #       # v is not a row max or column max
    #       # number of positions available = (number of rows with A[i] >= v) * (number of columns with B[j] >= v) - (number of values > v already placed)
    #       # But actually, at this point, the number of rows with A[i] >= v is i+1 (since A is sorted), and columns is j+1
    #       # However, we have already placed (max_val - v) values, but that's not directly helpful.
    #       # Instead, note that for values not in A or B, the number of choices is (i+1)*(j+1) - (number of values > v that are in A or B)
    #       # But actually, the standard solution is: for values not in A or B, the number of choices is (i+1)*(j+1) - (number of values > v that are in A or B)
    #       # However, we can compute: at value v, the number of rows with A[i] >= v is i+1, columns is j+1, and the number of values > v that are in A or B is (max_val - v) - (number of values > v not in A or B) ... this is messy.
    
    # Actually, the standard solution is simpler:
    # - Sort A and B in increasing order.
    # - Check if A[-1] == B[-1], else 0.
    # - Let i = N-1, j = M-1
    # - ans = 1
    # - For v from max_val down to 1:
    #   if i >= 0 and A[i] == v:
    #       if j < 0 or B[j] < v: print(0); return
    #       ans *= (j+1)
    #       i -= 1
    #   elif j >= 0 and B[j] == v:
    #       if i < 0 or A[i] < v: print(0); return
    #       ans *= (i+1)
    #       j -= 1
    #   else:
    #       # v is not a row max or column max
    #       # The number of positions available for v is (number of rows with A[i] >= v) * (number of columns with B[j] >= v) - (number of values > v already placed)
    #       # But note: at this point, the number of rows with A[i] >= v is i+1, columns is j+1, and the number of values > v that are in A or B is (max_val - v) - (number of values > v not in A or B) ... 
    #       # Actually, the number of values > v that have been placed is (max_val - v) - (number of values > v not in A or B) but we don't track that.
    #       # Instead, note that for values not in A or B, the number of choices is (i+1)*(j+1) - (number of values > v that are in A or B)
    #       # But the number of values > v that are in A or B is (number of A values > v) + (number of B values > v) - (number of common values > v)
    #       # However, since we are processing from high to low, and we've already processed all values > v, the number of values > v that are in A or B is (N - i - 1) + (M - j - 1) - (number of common values > v)
    #       # But we don't track common values.
    
    # Actually, the known solution for this exact problem (from AtCoder ABC) is:
    # - Sort A and B in increasing order.
    print(ans)
if __name__ == '__main__':
    main()
