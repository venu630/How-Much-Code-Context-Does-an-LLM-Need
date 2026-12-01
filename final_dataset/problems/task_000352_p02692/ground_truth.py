                if i < n-1:
                    if s[i+1] == 'AC':
                        a += 1
                        b -= 1
                        ans.append('A')
                    else:
                        b += 1
                        a -= 1
                        ans.append('B')
                else:
                    b += 1
                    a -= 1
                    ans.append('B')
