# ... 





def calc_col_keys(sel = 0, count = 0, last = -1):
    [MASK]

# ... 


 

def check_sym(sel_rows, sel_rows2, center_row = None, sel_cols = None, sel_cols2 = None, center_col = None):

    # ... 

        if center_col is not None:
            sc = ta[center_col]
        for i in range(h):
            p2i = 2 ** i
            k = 0 if sc is None else sc[i]
            if p2i & sel_rows:
                k += (keys[i] * p12 + keys2[i]) * 32
                rows.append((k, i))
            elif p2i & sel_rows2:
                k += (keys2[i] * p12 + keys[i]) * 32
                rows2.append((k, i))
        rows.sort()
        rows2.sort()
        for i in range(len(rows)):
            if rows[i][0] != rows2[i][0]:
                return False
        if center_col is not None:
            sc = ta[center_col]
            for i in range(len(rows)):
                if sc[rows[i][1]] != sc[rows2[i][1]]:
                    return False
        cols = []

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