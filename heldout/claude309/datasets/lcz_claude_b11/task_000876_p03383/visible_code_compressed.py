#!/usr/bin/env python3
import array

orda = ord('a')
p12 = 2 ** 12

a = None
ta = None
h = None
w = None

row_keys = None
col_keys = None

# ... 




def calc_col_keys(sel = 0, count = 0, last = -1):
    [MASK]

# ... 


 

def check_sym(sel_rows, sel_rows2, center_row = None, sel_cols = None, sel_cols2 = None, center_col = None):

    # ... 

        cols2 = []
        keys = col_keys[sel_rows]
        keys2 = col_keys[sel_rows2]
        sc = None
        if center_row is not None:
            sc = a[center_row]
        for j in range(w):
            p2j = 2 ** j
            k = 0 if sc is None else sc[j]
            if p2j & sel_cols:
                k += (keys[j] * p12 + keys2[j]) * 32
                cols.append((k, j))
            elif p2j & sel_cols2:
                k += (keys2[j] * p12 + keys[j]) * 32
                cols2.append((k, j))
        cols.sort()
        cols2.sort()
        for j in range(len(cols)):
            if cols[j][0] != cols2[j][0]:
                return False
        if center_row is not None:
            sc = a[center_row]
            for j in range(len(cols)):
                if sc[cols[j][1]] != sc[cols2[j][1]]:
                    return False
        for i in range(len(rows)):
            ai = a[rows[i][1]]
            ai2 = a[rows2[i][1]]
            for j in range(len(cols)):
                if ai[cols[j][1]] != ai2[cols2[j][1]]:
                    return False
                if ai[cols2[j][1]] != ai2[cols[j][1]]:
                    return False
 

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

                if sel_rows & p2i:
                    continue
                sel_rows2 = t - sel_rows
                if sel_rows2 < sel_rows:
                    continue
                if check_sym(sel_rows, sel_rows2, i):
                    return True
    else:
        for sel_rows in col_keys.keys():
            sel_rows2 = t0 - sel_rows
            if sel_rows2 < sel_rows:
                continue
            if check_sym(sel_rows, sel_rows2):
                return True
 

    return False


 

def main():

    # ... 

    h, w = input().split()
    h = int(h)
    w = int(w)
    a = []
    for _ in range(h):
        si = input()
        ai = array.array('b')
        ai.frombytes(si.encode())
        for j in range(w):
            ai[j] -= orda
        a.append(ai)
 

    print('YES' if solve() else 'NO')
 

    # ... 