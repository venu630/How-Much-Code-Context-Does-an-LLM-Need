sys.setrecursionlimit(10**6)
         
    data.sort(key=lambda x:x[col],reverse=revese)
     
    M=-1*float('inf')
    for i in range(len(data)):
        m=max(data[i])
        M=max(M,m)
     
    m=float('inf')
    for i in range(len(data)):
        M=min(data[i])
        m=min(m,M)
     
    l=bisect_left(ls,x)
    r=bisect_right(ls,x)
     
       
       
    [MASK]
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
for i in range(n):
        ls.append(a[i])
        ls.insert(0,a[i])
    myoutput(ls)
    ls.reverse()
    myoutput(ls)