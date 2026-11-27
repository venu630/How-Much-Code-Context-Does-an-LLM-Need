import heapq
from collections import deque
from enum import Enum
import sys
import math
from _heapq import heappush, heappop



global H,W
global num_diff
global diff_row,diff_col

        return True
        return False


    table[row][col] = 'Q'

    [MASK]



        return  False


        tmp_row = row+diff_row[i];
        tmp_col = col+diff_col[i];


                return False

            tmp_row += diff_row[i]
            tmp_col += diff_col[i]

    return True






                    print("Q",end = "")
                    print(".",end = "")
            print()
        return

            return

        recursive(base_row+1,0,table,put_num)

        recursive(base_row,base_col+1,table,put_num)


        return

    next_table = [[None]*8 for i in range(8)]

            next_table[row][col] = table[row][col]

    paint(next_table,base_row,base_col)

            return
            recursive(base_row+1,0,next_table,put_num+1)

        recursive(base_row,base_col+1,next_table,put_num+1)




  input()

    row,col = map(int,input().split())
    paint(first_table,row,col)

recursive(0,0,first_table,N)