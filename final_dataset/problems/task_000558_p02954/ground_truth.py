            while True:
                if S[i-1] == "L":
                    turn *= -1
                    i -= 1
                else:
                    target = i
                    if turn == -1:
                        target -= 1

                    if turn == 1:
                        result[target] += 1
                    else:
                        result[target] += 1
                    #print(f"L {ii} → {target}")
                    break
