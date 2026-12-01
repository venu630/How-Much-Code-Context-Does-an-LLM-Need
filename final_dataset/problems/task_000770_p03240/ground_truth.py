                if ch == -1:
                    ch = ins
                else:
                    if ch != ins:
                        if h != 0:
                            ok = False
                            break
                        if h == 0 and ins < ch:
                            ok = False
                            break
