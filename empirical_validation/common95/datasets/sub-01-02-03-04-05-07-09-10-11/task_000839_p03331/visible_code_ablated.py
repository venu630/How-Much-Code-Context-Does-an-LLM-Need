sys.setrecursionlimit(10**6)
         
    data.sort(key=lambda x:x[col],reverse=revese)
     
    M=-1*float('inf')
        m=max(data[i])
        M=max(M,m)
     
    m=float('inf')
        M=min(data[i])
        m=min(m,M)
     
    l=bisect_left(ls,x)
    r=bisect_right(ls,x)
     
       
       
            print(' ')
            print(' '.join(ls))
            print(' '.join(map(str,ls)))
            print('Output Error')
            print('')
            print(''.join(ls))
            print(''.join(map(str,ls)))
            print('Output Error')
     input()
     input()
     input()
      input()   
      input()   
     input()
     input()
     input()
      input()   
      input()   
[MASK]
print(m)