    if count == h // 2:
        arr = array.array('l')
        col_keys[sel] = arr
        for j in range(w):
            aj = ta[j]
            ss = []
            for i in range(h):
                if sel & (2 ** i):
                    ss.append(aj[i])
            ss.sort()
            v = 0
            for ch in ss:
                v *= 26
                v += ch
            arr.append(v)
    else:
        for i in range(last + 1, h):
            calc_col_keys(sel | (2 ** i), count + 1, i)
