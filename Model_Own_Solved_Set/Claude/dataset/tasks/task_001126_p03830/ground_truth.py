        if n < 4:
            return {1:1,n:1}
        else:
            d = defaultdict(lambda : 0)
            i = 2
            m = n
            while i**2 <= n:
                if m%i == 0:
                    while m%i == 0:
                        d[i] += 1
                        m //= i
                i += 1
            d[m] += 1
            return d
