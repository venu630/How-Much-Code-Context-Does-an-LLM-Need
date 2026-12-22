while True:
    M = int(input())
    if M==0:
        break
    
    cost = 1145141919

    for x1 in range(M//200+1):
        M1 = M - 200 * x1
        for x2 in range(M1//300+1):
            M2 = M1 - 300 * x2
            for x3 in range(M2//500+1):
                M3 = M2 - 500 * x3
                if M3 == 0:
                    f = 380*(x1%5) + 304*5*(x1//5) + 550*(x2%4) + 467.5*4*(x2//4) + 850*(x3%3) + 748*3*(x3//3)
                    if cost > f:
                        cost = f
                        #print(x1,x2,x3,f)

    print(int(cost))
