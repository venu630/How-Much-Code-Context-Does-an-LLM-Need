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
 

    ta = [array.array('b') for _ in range(w)]
    for i in range(h):
        ai = a[i]
        for j in range(w):
            ta[j].append(ai[j])
 

    # ... 

    return False


 

def main():

    global a, h, w
 

    # ... 

    print('YES' if solve() else 'NO')
 


if __name__ == '__main__':
    main()