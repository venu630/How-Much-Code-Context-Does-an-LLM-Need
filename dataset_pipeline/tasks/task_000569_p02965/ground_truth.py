    if n <= 1000000000:
        print(0,0,1,0,0,n)
    else:
        b = math.ceil(n**0.5)
        if b**2 == n:
            print(0,0,b,0,0,n//b)
            return
        x = b
        m = b*x-n
        if m < 0:
            b += 1
            x += 1
            m = b*x-n
        n = m
        for a in range(int(n**0.5)+1)[::-1]:
            if n%a == 0:
                print(0,0,x,n//a,a,b)
                return
