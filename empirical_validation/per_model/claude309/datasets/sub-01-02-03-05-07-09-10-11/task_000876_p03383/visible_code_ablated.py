    if count == w // 2:
        arr=array.array('l')
        row_keys[sel]=arr
            ai=a[i]
            ss= []
                if sel & (2 ** j):
                    ss.append(ai[j])
            ss.sort()
            v=0
                v*=26
                v+=ch
            arr.append(v)
    else:
            calc_row_keys(sel| (2**j),count+1,j)
    [MASK]
    c=0
        c^=2**ch
    odd=0
        if c & (2 ** code):
            odd+=1
     
    if sel_cols is None:
        t0=2**w-1
        if w % 2:
                p2j=2**j
                t=t0-p2j
                    if sel_cols & p2j:
                        
                    sel_cols2=t-sel_cols
                    if sel_cols2 < sel_cols:
                        
                    if check_sym(sel_rows, sel_rows2, center_row, sel_cols, sel_cols2, j):
                         
             
        else:
                sel_cols2=t0-sel_cols
                if sel_cols2 < sel_cols:
                    
                if check_sym(sel_rows, sel_rows2, center_row, sel_cols, sel_cols2):
                     
             
    else:
        rows= []
        rows2= []
        keys=row_keys[sel_cols]
        keys2=row_keys[sel_cols2]
        sc=None
        if center_col is not None:
            sc=ta[center_col]
            p2i=2**i
            k=0if sc is None else sc[i]
            if p2i & sel_rows:
                k+= (keys[i]*p12+keys2[i])*32
                rows.append((k,i))
            elif p2i & sel_rows2:
                k+= (keys2[i]*p12+keys[i])*32
                rows2.append((k,i))
        rows.sort()
        rows2.sort()
            if rows[i][0] != rows2[i][0]:
                 
        if center_col is not None:
            sc=ta[center_col]
                if sc[rows[i][1]] != sc[rows2[i][1]]:
                     
        cols= []
        cols2= []
        keys=col_keys[sel_rows]
        keys2=col_keys[sel_rows2]
        sc=None
        if center_row is not None:
            sc=a[center_row]
            p2j=2**j
            k=0if sc is None else sc[j]
            if p2j & sel_cols:
                k+= (keys[j]*p12+keys2[j])*32
                cols.append((k,j))
            elif p2j & sel_cols2:
                k+= (keys2[j]*p12+keys[j])*32
                cols2.append((k,j))
        cols.sort()
        cols2.sort()
            if cols[j][0] != cols2[j][0]:
                 
        if center_row is not None:
            sc=a[center_row]
                if sc[cols[j][1]] != sc[cols2[j][1]]:
                     
            ai=a[rows[i][1]]
            ai2=a[rows2[i][1]]
                if ai[cols[j][1]] != ai2[cols2[j][1]]:
                     
                if ai[cols2[j][1]] != ai2[cols[j][1]]:
                     
     
    global row_keys,col_keys
    global ta
    if h == 1 or w == 1:
        if h == 1:
            a0=a[0]
        else:
            a0=''.join(s)
         
    ta= [array.array('b')for _ in range(w)]
        ai=a[i]
            ta[j].append(ai[j])
    row_keys= {}
    col_keys= {}
    calc_row_keys()
    calc_col_keys()
    t0=2**h-1
    if h % 2:
            p2i=2**i
            t=t0-p2i
                if sel_rows & p2i:
                    
                sel_rows2=t-sel_rows
                if sel_rows2 < sel_rows:
                    
                if check_sym(sel_rows, sel_rows2, i):
                     
    else:
            sel_rows2=t0-sel_rows
            if sel_rows2 < sel_rows:
                
            if check_sym(sel_rows, sel_rows2):
                 
     
    global a,h,w
    h,w=input().split()
    h=int(h)
    w=int(w)
    a= []
        si=input()
        ai=array.array('b')
        ai.frombytes(si.encode())
            ai[j]-=orda
        a.append(ai)
    print('YES' if solve() else 'NO')
if __name__ == '__main__':
    main()