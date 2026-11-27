    while ma > mi + eps:
        gt = time.time()
        mm = (ma+mi) / 2
        if gt - st > 35:
            return mm
        if isinstance(mm, float):
            tk = max(1, int(10**15 / mm))
            mm = fractions.Fraction(int(mm*tk), tk)
        if float(mm) == float(ma) or float(mm) == float(mi):
            return mm
        if f(mm):
            mi = mm
        else:
            ma = mm
