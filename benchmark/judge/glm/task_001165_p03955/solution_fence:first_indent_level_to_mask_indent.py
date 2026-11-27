
"""

https://atcoder.jp/contests/agc006/tasks/agc006_e

まず、ちゃんと並んでない場合はだめ

3x+0
3x+1
3x+2
またはこれが上下反転されているもの以外が存在したら即NO
これを xと表すことにする。上下反転を-xと表すこととする
すると初期状態はxで表すと
1,2,3,4,5…,N　となる。

操作は、連続する3つを選び、両端を入れ替え、3つの項に-1を掛ける
となる。

そのため、偶奇が違う数があるとout
次に転倒数を考える。転倒数は交換するたびに1減る or 1増える
偶奇番目を分けて考える

交換すると、両端の偶奇の正負のパリティは変化しないが、反対側が変化する
よって、偶奇が逆の集合の転倒数を求める
→奇数ならば積は負・偶数なら積は正　が保たれる　そうでない場合はNO

それ以外はすべて作れるのか…？証明したい

 1 2 3 4
-3-2-1 4
-3-4 1 2

分からん…とりあえず出してみよう

"""

from sys import stdin
import sys

def bitadd(a,w,bit): #aにwを加える(1-origin)
 
    x = a
    while x <= (len(bit)-1):
        bit[x] += w
        x += x & (-1 * x)
 
def bitsum(a,bit): #ind 1～aまでの和を求める
 
    ret = 0
    x = a
    while x > 0:
        ret += bit[x]
        x -= x & (-1 * x)
    return ret

N = int(stdin.readline())

a = []
for i in range(3):
    tmp = list(map(int,stdin.readline().split()))
    a.append(tmp)

lis = []
bi  = []

for j in range(N):
    a[0][j] -= 1
    a[1][j] -= 1
    a[2][j] -= 1
    # Check if the numbers in each column are either x, x+1, x+2 or x+2, x+1, x (for some x)
    # and that the entire grid is a permutation of the initial numbers.
    # Also, we need to assign a sign to each column: +1 for the normal order, -1 for the reversed.
    # The value 'x' for a column is determined by the middle element (which is always x+1).
    # The sign is determined by the top element: if it's x, sign is +1; if it's x+2, sign is -1.

    # First, let's create a mapping from the value to its expected column index and sign.
    # The initial grid has value v = 3*j + i at (i, j) (0-indexed).
    # So for a value v, the initial column is j = (v // 3), and the row is i = v % 3.
    # The value in the middle row (i=1) is always 3*j+1.
    # So, for a given value in the middle row, we can find its original column.

    # We will create an array `pos` where pos[v] = (original_col, original_row)
    pos = [None] * (3 * N)
    for j in range(N):
        for i in range(3):
            val = 3 * j + i
            pos[val] = (j, i)

    # Now, we process the input grid column by column.
    # For each column j, we check the three values.
    # The middle value must be one of the form 3*k+1.
    # The other two values must be 3*k and 3*k+2.
    # The top value determines the sign of the column.

    # We will create two lists:
    # `lis` will store the original column index for each column in the input grid.
    # `bi` will store the sign (+1 or -1) for each column in the input grid.

    lis = []
    bi = []

    # A set to keep track of all values we've seen to ensure they are distinct and from the initial set.
    seen_values = set()

    for j in range(N):
        col_vals = [a[0][j], a[1][j], a[2][j]]

        # Check for duplicates or out-of-range values by adding to the set.
        # The problem states they are distinct, but this is a good sanity check.
        for val in col_vals:
            if val in seen_values:
                print("No")
                sys.exit()
            seen_values.add(val)

        # The middle value must be of the form 3*k+1.
        mid_val = col_vals[1]
        if mid_val % 3 != 1:
            print("No")
            sys.exit()

        # The original column for this group of numbers is k = mid_val // 3.
        original_col = mid_val // 3

        # The top value must be either 3*k or 3*k+2.
        top_val = col_vals[0]
        if top_val != 3 * original_col and top_val != 3 * original_col + 2:
            print("No")
            sys.exit()

        # The bottom value must be the remaining one.
        bot_val = col_vals[2]
        if {top_val, bot_val} != {3 * original_col, 3 * original_col + 2}:
            print("No")
            sys.exit()

        # Determine the sign.
        # If top_val is 3*k, the order is normal (sign +1).
        # If top_val is 3*k+2, the order is reversed (sign -1).
        sign = 1 if top_val == 3 * original_col else -1

        lis.append(original_col)
        bi.append(sign)

evenall = 1
for i in range(0,N,2):
    evenall *= bi[i]
oddall = 1
for i in range(1,N,2):
    oddall *= bi[i]


a = lis
#print (a,bi)
#even
BIT = [0] * (N+2)
ans = 0
for i in range(0,N,2):
    ans += i//2 - bitsum(a[i]+1,BIT)
    bitadd(a[i]+1,1,BIT)

#print (ans , oddall)
if (ans % 2 == 0 and oddall == -1) or (ans % 2 == 1 and oddall == 1):
    print ("No")
    sys.exit()

#odd
BIT = [0] * (N+2)
ans = 0
for i in range(1,N,2):
    ans += i//2 - bitsum(a[i]+1,BIT)
    bitadd(a[i]+1,1,BIT)

#print (ans , evenall)
if (ans % 2 == 0 and evenall == -1) or (ans % 2 == 1 and evenall == 1):
    print ("No")
    sys.exit()

print ("Yes")
