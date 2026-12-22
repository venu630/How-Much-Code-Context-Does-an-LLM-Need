    while True:
        good = False
        # print(equations(q))
        eqns = equations(q)
        if not eqns:
            break
        for e in equations(q):
            if len(e.vars) == 1:
                determined[e.vars[0]] = e.sum
                # print(e.vars, e.sum)
                q.cells[e.vars[0]] = e.sum
                good = True
                break
        if not good:
            return None
