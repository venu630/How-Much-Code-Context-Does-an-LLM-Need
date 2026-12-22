        if s == "(":
            rank += 1
        elif s == ")":
            rank -= 1
        elif s in variables + ["T", "F"]:
            V.append(s)
            i += 1
        else:
            V.append(s)
            O.append([-rank, op[s], i])
            i += 1
