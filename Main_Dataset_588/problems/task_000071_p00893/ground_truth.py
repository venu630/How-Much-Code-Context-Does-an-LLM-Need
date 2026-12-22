        while 1:
            p, q, v = expr()
            R.append((r, 0, p, q, v))
            c = q
            while S[cur] == ' ':
                cur += 1 # " "
                p, q, v = expr()
                R.append((r, c, p, q, v))
                c += q
            r += p
            if S[cur] == "]":
                break
            cur += 1 # ";"
