global H,W
global num_diff
global diff_row,diff_col
def rangeCheck(row,col):
         
         
def paint(table,row,col):
    table[row][col]='Q'
    [MASK]
def is_ok(table,row,col):
         
    for i in range(num_diff):
        tmp_row=row+diff_row[i];
        tmp_col=col+diff_col[i];
        while rangeCheck(tmp_row,tmp_col) == True:
                 
            tmp_row+=diff_row[i]
            tmp_col+=diff_col[i]
     
def recursive(base_row,base_col,table,put_num):
        for row in range(H):
            for col in range(W):
                    print("Q",end = "")
                    print(".",end = "")
            print()
        
            
        recursive(base_row+1,0,table,put_num)
        recursive(base_row,base_col+1,table,put_num)
        
    next_table= [[None]*8for i in range(8)]
    for row in range(H):
        for col in range(W):
            next_table[row][col]=table[row][col]
    paint(next_table,base_row,base_col)
            
            recursive(base_row+1,0,next_table,put_num+1)
        recursive(base_row,base_col+1,next_table,put_num+1)
input()
for loop in range(N):
    row,col=map(int,input().split())
    paint(first_table,row,col)
recursive(0,0,first_table,N)