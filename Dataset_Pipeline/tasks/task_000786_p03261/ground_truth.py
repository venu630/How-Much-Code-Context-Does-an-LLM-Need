        if d[s] == 1:
            print("No")
            quit()
        else:
            if n > 0:
                if pre != s[0]:
                    print("No")
                    quit()
                else:
                    pre = s[-1]
                    d[s] = 1
            else:
                pre = s[-1]
                d[s] = 1
