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
          
          
        for i in range(h):
              
              
            for j in range(w):
                    ss.append(ai[j])
            ss.sort()
              
            for ch in ss:
                  
                  
            arr.append(v)
        for j in range(last + 1, w):
            calc_row_keys(    ,   , j)


def calc_col_keys(sel = 0, count = 0, last = -1):
    [MASK]


def check_sym1(t):
      
    for ch in t:
            
      
    for code in range(26):
              
    return odd <= 1


def check_sym(sel_rows, sel_rows2, center_row = None, sel_cols = None, sel_cols2 = None, center_col = None):
              
            for j in range(w):
                    
                    
                for sel_cols in row_keys.keys():
                        continue
                        
                        continue
                        return True
            return False
            for sel_cols in row_keys.keys():
                    
                    continue
                    return True
            return False
          
          
          
          
          
              
        for i in range(h):
                
                    
                        
                rows.append((k, i))
                        
                rows2.append((k, i))
        rows.sort()
        rows2.sort()
        for i in range(len(rows)):
                return False
              
            for i in range(len(rows)):
                    return False
          
          
          
          
          
              
        for j in range(w):
                
                    
                        
                cols.append((k, j))
                        
                cols2.append((k, j))
        cols.sort()
        cols2.sort()
        for j in range(len(cols)):
                return False
              
            for j in range(len(cols)):
                    return False
        for i in range(len(rows)):
              
              
            for j in range(len(cols)):
                    return False
                    return False

    return True


def solve():
    global row_keys, col_keys
    global ta

              
              
        return check_sym1(a0)

          
    for i in range(h):
          
        for j in range(w):
            ta[j].append(ai[j])

      
      
    calc_row_keys()
    calc_col_keys()

          
        for i in range(h):
                
                
            for sel_rows in col_keys.keys():
                    continue
                    
                    continue
                    return True
        for sel_rows in col_keys.keys():
                
                continue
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


    main()