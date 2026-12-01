            if dp[i][0] + 1 < dp[k][0]:
                c, s = dp[i]
                s = s[:]
                s.append(j)
                tmp[k] = [c + 1, s]
            elif dp[i][0] + 1 == dp[k][0]:
                c, s = dp[i]
                s1 = s[:]
                s2 = dp[k][1]
                for c1, c2 in zip(s1, s2):
                    if c1 > c2:
                        break
                else:
                    tmp[k] = [c + 1, s1]
