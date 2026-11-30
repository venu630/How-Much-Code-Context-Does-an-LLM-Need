sys.setrecursionlimit(10**6)
         
    data.sort(key=lambda x:x[col],reverse=reverse_flag)
     
    M=-1*float("inf")
        m=max(data[i])
        M=max(M,m)
     
    m=float("inf")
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
    print("Yes")
    print(b)
    d= [ [0]*a for _ in range(b)]
        d[i-1][i-1]=i
        d[i][i-1]=i
    c=b
                d[i][j]=c
                d[j+1][i]=c
                c+=1
        print(a,end=" ")
        myoutput(d[i],space=True)
    print("No")