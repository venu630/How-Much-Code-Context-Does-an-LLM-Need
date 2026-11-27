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


def calc_row_keys(sel = 0, count = 0, last = -1):
    if count == w // 2:
          
          
        for i in range(h):
              
              
            for j in range(w):
                if sel & (2 ** j):
                    ss.append(ai[j])
            ss.sort()
              
            for ch in ss:
                  
                  
            arr.append(v)
    else:
        for j in range(last + 1, w):
            calc_row_keys(    ,   , j)


def calc_col_keys(sel = 0, count = 0, last = -1):
    [MASK]


def check_sym1(t):
      
    for ch in t:
            
      
    for code in range(26):
        if c & (2 ** code):
              
    return odd <= 1


def check_sym(sel_rows, sel_rows2, center_row = None, sel_cols = None, sel_cols2 = None, center_col = None):
    if sel_cols is None:
              
        if w % 2:
            for j in range(w):
                    
                    
                for sel_cols in row_keys.keys():
                    if sel_cols & p2j:
                        continue
                        
                    if sel_cols2 < sel_cols:
                        continue
                    if check_sym(sel_rows, sel_rows2, center_row, sel_cols, sel_cols2, j):
                        return True
            return False
        else:
            for sel_cols in row_keys.keys():
                    
                if sel_cols2 < sel_cols:
                    continue
                if check_sym(sel_rows, sel_rows2, center_row, sel_cols, sel_cols2):
                    return True
            return False
    else:
          
          
          
          
          
        if center_col is not None:
              
        for i in range(h):
                
                    
            if p2i & sel_rows:
                        
                rows.append((k, i))
            elif p2i & sel_rows2:
                        
                rows2.append((k, i))
        rows.sort()
        rows2.sort()
        for i in range(len(rows)):
            if rows[i][0] != rows2[i][0]:
                return False
        if center_col is not None:
              
            for i in range(len(rows)):
                if sc[rows[i][1]] != sc[rows2[i][1]]:
                    return False
          
          
          
          
          
        if center_row is not None:
              
        for j in range(w):
                
                    
            if p2j & sel_cols:
                        
                cols.append((k, j))
            elif p2j & sel_cols2:
                        
                cols2.append((k, j))
        cols.sort()
        cols2.sort()
        for j in range(len(cols)):
            if cols[j][0] != cols2[j][0]:
                return False
        if center_row is not None:
              
            for j in range(len(cols)):
                if sc[cols[j][1]] != sc[cols2[j][1]]:
                    return False
        for i in range(len(rows)):
              
              
            for j in range(len(cols)):
                if ai[cols[j][1]] != ai2[cols2[j][1]]:
                    return False
                if ai[cols2[j][1]] != ai2[cols[j][1]]:
                    return False

    return True


def solve():
    global row_keys, col_keys
    global ta

    if h == 1 or w == 1:
        if h == 1:
              
        else:
              
        return check_sym1(a0)

          
    for i in range(h):
          
        for j in range(w):
            ta[j].append(ai[j])

      
      
    calc_row_keys()
    calc_col_keys()

          
    if h % 2:
        for i in range(h):
                
                
            for sel_rows in col_keys.keys():
                if sel_rows & p2i:
                    continue
                    
                if sel_rows2 < sel_rows:
                    continue
                if check_sym(sel_rows, sel_rows2, i):
                    return True
    else:
        for sel_rows in col_keys.keys():
                
            if sel_rows2 < sel_rows:
                continue
            if check_sym(sel_rows, sel_rows2):
                return True

    return False


def main():
    global a, h, w

       input()
      
      
      
    for _ in range(h):
          input()
          
        ai.frombytes(si.encode())
        for j in range(w):
              
        a.append(ai)

    print('YES' if solve() else 'NO')


if __name__ == '__main__':
    main()