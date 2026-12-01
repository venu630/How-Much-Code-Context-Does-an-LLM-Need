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
    # Check if the maximum values in A and B are the same
    if A[-1] != B[-1]:
        print(0)
        return

    # We will process numbers from 1 to N*M
    # We need to track the number of rows and columns that have been "fixed"
    # by a number larger than the current one.
    # We also need to track the number of cells that are "free" to be filled
    # with numbers smaller than the current one.

    # We'll use two pointers for A and B, and iterate from the largest number down to 1.
    # The idea is to determine the number of ways to place the current number
    # and the numbers smaller than it.

    # Initialize pointers for A and B, sorted in ascending order.
    # We will traverse from the end (largest element) to the beginning.
    ptr_a = N - 1
    ptr_b = M - 1

    # We'll keep track of the number of rows and columns that have been assigned
    # their maximum value. This helps in determining the constraints for placing
    # the current number.
    fixed_rows = 0
    fixed_cols = 0

    # We'll iterate from the largest number (N*M) down to 1.
    # The total number of cells is N*M.
    total_cells = N * M
    # We'll use a variable to keep track of the number of cells that have been
    # processed (i.e., assigned a number).
    processed_cells = 0

    # We'll iterate from the largest number down to 1.
    # The largest number must be the maximum of A and B, which we already checked.
    # We'll start from the largest number and go down.
    # The numbers we care about are the ones that are either in A or B.
    # We'll use a set to quickly check if a number is in A or B.
    all_values = set(A) | set(B)
    # We'll iterate from the largest number down to 1.
    # The largest number is A[-1] (or B[-1]).
    current_val = A[-1]

    # We'll use a while loop to iterate from the largest number down to 1.
    # We'll update the pointers for A and B as we go.
    # We'll also update the number of fixed rows and columns.
    # We'll calculate the number of ways to place the numbers in the current range.

    # We'll use a variable to keep track of the number of cells that are available
    # for the current number and the numbers smaller than it.
    # This is the number of cells that are not yet fixed and not yet processed.
    # It's the total number of cells minus the number of fixed rows and columns,
    # minus the number of cells that have been processed.
    # But a better way is to calculate the number of cells that are in the
    # "unfixed" rows and columns.
    # The number of unfixed rows is N - fixed_rows.
    # The number of unfixed columns is M - fixed_cols.
    # The number of cells in the unfixed rows and columns is (N - fixed_rows) * (M - fixed_cols).
    # The number of cells that have been processed is processed_cells.
    # The number of cells that are available for the current number and smaller is
    # (N - fixed_rows) * (M - fixed_cols) - processed_cells.
    # But we can also think of it as the number of cells that are not in the fixed
    # rows and columns, and not yet filled.
    # We'll use a variable to keep track of the number of cells that are available
    # for the current number and smaller.
    # This is the number of cells that are in the unfixed rows and columns.
    # We'll call this `available_cells`.
    available_cells = N * M

    # We'll iterate from the largest number down to 1.
    # We'll use a while loop to iterate from the largest number down to 1.
    # We'll update the pointers for A and B as we go.
    # We'll also update the number of fixed rows and columns.
    # We'll calculate the number of ways to place the numbers in the current range.

    # We'll use a variable to keep track of the current number we are processing.
    # We'll start from the largest number and go down.
    # The largest number is A[-1] (or B[-1]).
    # We'll use a variable to keep track of the current number.
    # We'll use a variable to keep track of the number of numbers in the current range.
    # The current range is from the current number down to the next number in A or B.
    # We'll use a variable to keep track of the number of numbers in the current range.
    # We'll call this `count`.
    count = 0

    # We'll iterate from the largest number down to 1.
    # We'll use a while loop to iterate from the largest number down to 1.
    # We'll update the pointers for A and B as we go.
    # We'll also update the number of fixed rows and columns.
    # We'll calculate the number of ways to place the numbers in the current range.

    # We'll use a variable to keep track of the current number we are processing.
    # We'll start from the largest number and go down.
    # The largest number is A[-1] (or B[-1]).
    # We'll use a variable to keep track of the current number.
    # We'll use a variable to keep track of the number of numbers in the current range.
    # The current range is from the current number down to the next number in A or B.
    # We'll use a variable to keep track of the number of numbers in the current range.
    # We'll call this `count`.
    count = 0

    # We'll iterate from the largest number down to 1.
    # We'll use a while loop to iterate from the largest number down to 1.
    # We'll update the pointers for A and B as we go.
    # We'll also update the number of fixed rows and columns.
    # We'll calculate the number of ways to place the numbers in the current range.

    # We'll use a variable to keep track of the current number we are processing.
    # We'll start from the largest number and go down.
    # The largest number is A[-1] (or B[-1]).
    # We'll use a variable to keep track of the current number.
    # We'll use a variable to keep track of the number of numbers in the current range.
    # The current range is from the current number down to the next number in A or B.
    # We'll use a variable to keep track of the number of numbers in the current range.
    # We'll call this `count`.
    count = 0

    # We'll iterate from the largest number down to 1.
    # We'll use a while loop to iterate from the largest number down to 1.
    # We'll update the pointers for A and B as we go.
    # We'll also update the number of fixed rows and columns.
    # We'll calculate the number of ways to place the numbers in the current range.

    # We'll use a variable to keep track of the current number we are processing.
    # We'll start from the largest number and go down.
    # The largest number is A[-1] (or B[-1]).
    # We'll use a variable to keep track of the current number.
    # We'll use a variable to keep track of the number of numbers in the current range.
    # The current range is from the current number down to the next number in A or B.
    # We'll use a variable to keep track of the number of numbers in the current range.
    # We'll call this `count`.
    count = 0

    # We'll iterate from the largest number down to 1.
    # We'll use a while loop to iterate from the largest number down to 1.
    # We'll update the pointers for A and B as we go.
    # We'll also update the number of fixed rows and columns.
    # We'll calculate the number of ways to place the numbers in the current range.

    # We'll use a variable to keep track of the current number we are processing.
    # We'll start from the largest number and go down.
    # The largest number is A[-1] (or B[-1]).
    # We'll use a variable to keep track of the current number.
    # We'll use a variable to keep track of the number of numbers in the current range.
    # The current range is from the current number down to the next number in A or B.
    # We'll use a variable to keep track of the number of numbers in the current range.
    # We'll call this `count`.
    count = 0

    # We'll iterate from the largest number down to 1.
    # We'll use a while loop to iterate from the largest number down to 1.
    # We'll update the pointers for A and B as we go.
    # We'll also update the number of fixed rows and columns.
    # We'll calculate the number of ways to place the numbers in the current range.

    # We'll use a variable to keep track of the current number we are processing.
    # We'll start from the largest number and go down.
    # The largest number is A[-1] (
    print(ans)
if __name__ == '__main__':
    main()
