    if n%2:
        print("Yes")
        for i,j in ans:
            print(i,j)
    else:
        for i in range(n):
            if p[i]&n:
                break
        ans.append((n-1,n))
        ans.append((p[i],2*n))
        print("Yes")
        for i,j in ans:
            print(i,j)
