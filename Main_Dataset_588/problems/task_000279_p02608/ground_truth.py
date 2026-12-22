            for y in range(1, floor(sqrt(n))):
                v1 = v0 + y * y + y * x
                if v1 >= n:
                    break
                for z in range(1, floor(sqrt(n))):
                    v = v1 + z * z + y * z + z * x
                    if v == n:
                        ret += 1
                    elif v > n:
                        break
