        while True :
            index = 1
            for j in range(nf) :
                c = c_array[j]
                if c == 0 :
                    continue
                prime, dummy = fac[j]
                for k in range(c) :
                    index *= prime
            done = False
            for j in range(nf) :
                c_array[j] += 1
                if c_array[j] <= n_array[j] :
                    break
                c_array[j] = 0
            else :
                break
            w -= W[index]
