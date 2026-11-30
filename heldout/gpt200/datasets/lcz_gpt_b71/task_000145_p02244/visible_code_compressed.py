# ... 



def paint(table,row,col):

    table[row][col] = 'Q'

    [MASK]


#table[row][col]にQueenを置けるか調べる

# ... 


 

def recursive(base_row,base_col,table,put_num):

    # ... 

                    print("Q",end = "")
                else:
                    print(".",end = "")
            print()
        return
 
    #置かないで次へ

    # ... 

        recursive(base_row+1,0,table,put_num)
 

    else:
        recursive(base_row,base_col+1,table,put_num)
 


    #置けないなら打ち切り

    # ... 

    else:
        recursive(base_row,base_col+1,next_table,put_num+1)
 

debug = 0

    # ... 

recursive(0,0,first_table,N)