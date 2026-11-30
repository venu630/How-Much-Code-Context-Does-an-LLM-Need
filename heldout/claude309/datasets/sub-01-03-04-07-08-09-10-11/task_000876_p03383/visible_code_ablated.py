orda = ord('a')
p12 = 2 ** 12
a = None
ta = None
h = None
w = None
row_keys = None
col_keys = None
        
        
        for i in range(h):
            
             
            for j in range(w):
                    ss.append(ai[j])
            ss.sort()
            
            for ch in ss:
                
                
            arr.append(v)
        for j in range(last + 1, w):
            calc_row_keys( ,,j)
    [MASK]
    
    for ch in t:
        
    
    for code in range(26):
            
     
        
            for j in range(w):
                
                
                for sel_cols in row_keys.keys():
                        
                    
                        
                         
             
            for sel_cols in row_keys.keys():
                
                    
                     
             
         
         
        
        
        
            
        for i in range(h):
            
                 
                 
                rows.append((k,i))
                 
                rows2.append((k,i))
        rows.sort()
        rows2.sort()
        for i in range(len(rows)):
                 
            
            for i in range(len(rows)):
                     
         
         
        
        
        
            
        for j in range(w):
            
                 
                 
                cols.append((k,j))
                 
                cols2.append((k,j))
        cols.sort()
        cols2.sort()
        for j in range(len(cols)):
                 
            
            for j in range(len(cols)):
                     
        for i in range(len(rows)):
            
            
            for j in range(len(cols)):
                     
                     
     
    global row_keys,col_keys
    global ta
            
            
         
        
    for i in range(h):
        
        for j in range(w):
            ta[j].append(ai[j])
     
     
    calc_row_keys()
    calc_col_keys()
    
        for i in range(h):
            
            
            for sel_rows in col_keys.keys():
                    
                
                    
                     
        for sel_rows in col_keys.keys():
            
                
                 
     
    global a,h,w
    input()
    
    
     
    for _ in range(h):
        input()
        
        ai.frombytes(si.encode())
        for j in range(w):
            
        a.append(ai)
    print('YES' if solve() else 'NO')
    main()