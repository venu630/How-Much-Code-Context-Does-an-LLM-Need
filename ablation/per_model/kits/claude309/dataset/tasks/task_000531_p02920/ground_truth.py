            for i in range(1<<N):
                s = S[i]
                if used[i]:
                    cur.append(s)
                elif cur and cur[0] > s:
                    cur.popleft()
                    used[i] = True
                    rem -= 1
                    if rem == 0:
                        break
