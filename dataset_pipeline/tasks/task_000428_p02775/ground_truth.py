        if flag:
            if int(S[i])>=5:
                ans += 9-int(S[i])
            else:
                if (i<N-1 and index4[i]==0):
                    ans += 9-int(S[i])
                else:
                    ans += int(S[i])
                    flag = False
            continue
