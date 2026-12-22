    while True:
        N = int(input())
        if N == 0:
            break
        data = [int(x) for x in input().split()]

        m = sum(data) / N
    
        t = 0
        for i in data:
            t += (i-m)**2

        print(math.sqrt(t/N))
