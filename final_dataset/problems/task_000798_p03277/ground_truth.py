    while left + 1 != right:        # [left, right)
        # if counter == 10:
        #     break
        counter += 1
        xi = left + (right-left)//2
        x = cand[xi]
        t = [+1 if x <= av else -1 for av in a]
        S = list(accumulate(t))
        invs = ordered(S)
        # print("x: {}".format(x), "[{},{})".format(left, right))
        # print("t: {}".format(t))
        # print("S: {}".format(S), "=> ", invs)
        # print("ceil", math.ceil((N*(N+1)/2)/2))
        if invs >= math.ceil((N+1)*N/2/2):
            if left == xi:
                break
            left = xi
        else:
            right = xi
