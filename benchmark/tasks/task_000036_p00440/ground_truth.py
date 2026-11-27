                if v2 - v1 == 1:
                    tmp += 1 * sgn(tmp)
                    if abs(tmp) > abs(ans):
                        ans = tmp
                elif v2 - v1 == 2:
                    if tmp > 0:
                        tmp = -tmp - 2
                    else:
                        tmp = -3
                else:
                    tmp = 1
