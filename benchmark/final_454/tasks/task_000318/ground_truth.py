                    if y[j]:
                        v[i][-1] ^= 3
                        k = j+1
                        while x[k]:
                            x[k] ^= 1
                            k += 1
                        x[k] = 1
                        v[i].append(1)
                        p = 0
                    else:
                        v[i].append(0)
