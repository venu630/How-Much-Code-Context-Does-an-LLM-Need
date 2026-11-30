# ... 





def calc_col_keys(sel = 0, count = 0, last = -1):
    [MASK]

# ... 


 

def check_sym(sel_rows, sel_rows2, center_row = None, sel_cols = None, sel_cols2 = None, center_col = None):

    # ... 

    return True


 

def solve():

    # ... 

    if h == 1 or w == 1:
        if h == 1:
            a0 = a[0]
        else:
            a0 = ''.join(s)
        return check_sym1(a0)
 

    # ... 

    row_keys = {}
    col_keys = {}
    calc_row_keys()
    calc_col_keys()
 

    # ... 

    return False


 

def main():

    global a, h, w
 

    # ... 

    print('YES' if solve() else 'NO')
 


if __name__ == '__main__':
    main()