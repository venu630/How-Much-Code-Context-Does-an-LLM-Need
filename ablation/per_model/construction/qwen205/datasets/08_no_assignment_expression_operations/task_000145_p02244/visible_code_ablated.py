import heapq
from collections import deque
from enum import Enum
import sys
import math
from _heapq import heappush, heappop

BIG_NUM = 2000000000
HUGE_NUM = 9999999999999999
MOD = 1000000007
EPS = 0.000000001


global H,W
global num_diff
global diff_row,diff_col

def rangeCheck(row,col):
    if row >= 0 and row <= H-1 and col >= 0 and col <= W-1:
        return True
    else:
        return False

#table[row][col]にあるQueenの経路を塗る
def paint(table,row,col):

      

    [MASK]


#table[row][col]にQueenを置けるか調べる
def is_ok(table,row,col):

    #未定義マスでなければfalse
    if table[row][col] != '.':
        return  False

    #他のQueenと衝突するか調べる
    for i in range(num_diff):

          ;
          ;

        while rangeCheck(tmp_row,tmp_col) == True:

            if table[tmp_row][tmp_col] == 'Q':
                return False

              
              

    return True


def recursive(base_row,base_col,table,put_num):

    if put_num == 8:

        for row in range(H):
            for col in range(W):

                if table[row][col] == 'Q':

                    print("Q",end = "")
                else:
                    print(".",end = "")
            print()
        return

    #置かないで次へ
    if base_col == 7:
        if base_row == 7:
            return

        recursive(,0,table,put_num)

    else:
        recursive(base_row,,table,put_num)


    #置けないなら打ち切り
    if is_ok(table,base_row,base_col) == False:
        return

          

    for row in range(H):
        for col in range(W):
              

    paint(next_table,base_row,base_col)

    if base_col == 7:
        if base_row == 7:
            return
        else:
            recursive(,0,next_table,)

    else:
        recursive(base_row,,next_table,)


debug = 0
H = 8
W = 8
num_diff = 8
diff_row = [-1,-1,-1,0,0,1,1,1]
diff_col = [-1,0,1,-1,1,-1,0,1]


N = int(input())
first_table = [['.']*8 for i in range(8)]

for loop in range(N):
      input()
    paint(first_table,row,col)

recursive(0,0,first_table,N)