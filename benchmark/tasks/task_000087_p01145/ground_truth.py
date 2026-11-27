            if c0 == 'n':
                # 撥音
                if i == L-1:
                    t.append((None, "n", None, None))
                    i += 1
                    continue
                c1 = s[i+1]
                if c1 == "'":
                    t.append((None, "n'", None, None))
                    i += 2
                    continue
                if c1 in cs and c1 != 'y':
                    t.append((None, "n", None, None))
                    i += 1
                    continue
