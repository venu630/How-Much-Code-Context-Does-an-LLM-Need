sys.setrecursionlimit(10 ** 6)

INF = float('inf')

           

    data.sort(key=lambda x:x[col],reverse=revese)
     

    M = -1*float('inf')
    for i in range(len(data)):
        m = max(data[i])
        M = max(M,m)
     

    m = float('inf')
    for i in range(len(data)):
        M = min(data[i])
        m = min(m,M)
     

    l = bisect_left(ls,x)
    r = bisect_right(ls,x)
     

         

         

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


n = I()
a = RI()

ls = []
for i in range(n):
    if i%2==1:
        ls.append(a[i])
    else:
        ls.insert(0,a[i])


if n%2==1:
    myoutput(ls)
else:
    ls.reverse()
    myoutput(ls)