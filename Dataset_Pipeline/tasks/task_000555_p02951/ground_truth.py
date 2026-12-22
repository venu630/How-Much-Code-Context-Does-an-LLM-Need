        if not S[target]:
            while True:
                if not S[target-1]:
                    target -= 1
                else:
                    if ii % 2 == target % 2:
                        result[target] += 1
                    else:
                        result[target-1] += 1
                    break
