BIG_NUM = 2000000000
HUGE_NUM = 9999999999999999
MOD = 1000000007
EPS = 0.000000001
global H,W
global num_diff
global diff_row,diff_col
         
         
    table[row][col]='Q'
    [MASK]
         
        tmp_row=row+diff_row[i];
        tmp_col=col+diff_col[i];
                 
            tmp_row+=diff_row[i]
            tmp_col+=diff_col[i]
     
                    print("Q",end = "")
                    print(".",end = "")
            print()
        
            
        recursive(base_row+1,0,table,put_num)
        recursive(base_row,base_col+1,table,put_num)
        
    next_table= [[None]*8for i in range(8)]
            next_table[row][col]=table[row][col]
    paint(next_table,base_row,base_col)
            
            recursive(base_row+1,0,next_table,put_num+1)
        recursive(base_row,base_col+1,next_table,put_num+1)
debug = 0
H = 8
W = 8
num_diff = 8
diff_row = [-1,-1,-1,0,0,1,1,1]
diff_col = [-1,0,1,-1,1,-1,0,1]
N=int(input())
first_table = [['.']*8 for i in range(8)]
    row,col=map(int,input().split())
    paint(first_table,row,col)
recursive(0,0,first_table,N)