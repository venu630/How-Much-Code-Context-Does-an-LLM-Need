    for i in range(1, N-1):
        x = D.count(i)
        y = D.count(i+1)
        if x == 0:
            print(0)
            return
        ans = ans*(x ** y)
        count += y
        if count == len(D):
            break
