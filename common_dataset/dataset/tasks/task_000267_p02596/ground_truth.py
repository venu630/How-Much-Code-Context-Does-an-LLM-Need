    if k%2 == 0:
        print(-1)
    else:
        pass
    
        rem = 7%k

        for i in range(1, 10**7):
            if rem == 0:
                print(i)
                break

            rem = 10*rem + 7
            rem %= k
