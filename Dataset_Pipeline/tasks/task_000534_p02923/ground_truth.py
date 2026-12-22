    for n in range(N-1):
        result = 0
        steps_in_loop = 0
        for i in range(n, N-1):
            if values[i] >= values[i+1]:
                steps_in_loop += 1
                if ma < steps_in_loop:
                    ma = steps_in_loop
            else:
                steps_in_loop = -999
