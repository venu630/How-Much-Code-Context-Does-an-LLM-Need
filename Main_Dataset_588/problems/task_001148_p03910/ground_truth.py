if int(math.sqrt(1+8*n))**2 == 1+8*n:
    for num in [i+1 for i in range(int(-1+math.sqrt(1+8*n))//2)]:
        print(num)
else:
    k = int((-1+math.sqrt(1+8*n))/2)
    tmp = k*(k+1)//2
    jud = n-tmp
    rem = k-jud+1
    ans = []
    for i in range(1,k+2):
        if i != rem:
            ans.append(i)
    for num in ans:
        print(num)