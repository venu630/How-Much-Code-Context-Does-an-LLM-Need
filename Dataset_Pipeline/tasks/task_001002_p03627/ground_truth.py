    for i,j in f:
        if j >= 4 and k == 0:
            print(i*i)
            quit()
        if j >= 2:
            k += 1
            ans *= i
        if k == 2:
            print(ans)
            quit()
