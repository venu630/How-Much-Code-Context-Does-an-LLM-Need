        while tmp < np.sqrt(a) + 1:
            n = 0
            p = [tmp]
            while a % tmp == 0:
                a = int(a / tmp)
                # p.append(tmp)
                n += 1
            if n != 0:
                p.append(n)
                ans.append(p)
            tmp += 1
