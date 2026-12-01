        for i in fa:
            j = k//i
            s = 0
            for m in power:
                if m > i:break
                n = i-m
                if f[n]:
                    s += 1
                    break
            for m in power:
                if m > j:break
                n = i-m
                if f[n]:
                    s += 1
                    break
            if s == 2:
                ans = "C"
                break
