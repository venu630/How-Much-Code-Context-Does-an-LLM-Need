
from collections import namedtuple
from pprint import pprint


Question = namedtuple("Question", ['all_sum', 'row_sums', 'col_sums', 'cells', 'row_count', 'col_count'])

def pp_q(q):
    print(q.row_count, q.col_count)
    for irow in range(q.row_count):
        for icol in range(q.col_count):
            print(q.cells[irow, icol], end="\t")
        print(q.row_sums[irow])
    for icol in range(q.col_count):
        print(q.col_sums[icol], end="\t")
    print(q.all_sum)


def solve(q):
    determined = {}
    eqs = equations(q)
    vars_set = set()
    for e in eqs:
        vars_set.update(e.vars)

    changed = True
    while changed:
        changed = False
        for e in eqs:
            unknown = [v for v in e.vars if v not in determined]
            if len(unknown) == 0:
                if e.sum != 0:
                    return None
            elif len(unknown) == 1:
                v = unknown[0]
                determined[v] = e.sum - sum(determined[x] for x in e.vars if x in determined)
                changed = True

    eqs = equations(q)
    for e in eqs:
        e_unknown = [v for v in e.vars if v not in determined]
        if len(e_unknown) == 0:
            if e.sum != 0:
                return None
        elif len(e_unknown) == 1:
            v = e_unknown[0]
            determined[v] = e.sum - sum(determined[x] for x in e.vars if x in determined)

    remaining = [v for v in vars_set if v not in determined]
    if not remaining:
        return [v for _, v in sorted(determined.items())]

    index = {v: i for i, v in enumerate(remaining)}
    m = len(remaining)
    A = []
    b = []
    for e in equations(q):
        row = [0] * m
        s = e.sum
        for v in e.vars:
            if v in determined:
                s -= determined[v]
            else:
                row[index[v]] += 1
        if any(row):
            A.append(row)
            b.append(s)

    n = len(A)
    if n == 0:
        return None

    # Gaussian elimination over rationals using integers
    from fractions import Fraction
    mat = [list(map(Fraction, A[i])) + [Fraction(b[i])] for i in range(n)]
    r = 0
    pivots = []
    for c in range(m):
        pivot = None
        for i in range(r, n):
            if mat[i][c] != 0:
                pivot = i
                break
        if pivot is None:
            continue
        mat[r], mat[pivot] = mat[pivot], mat[r]
        pv = mat[r][c]
        for j in range(c, m + 1):
            mat[r][j] /= pv
        for i in range(n):
            if i != r and mat[i][c] != 0:
                factor = mat[i][c]
                for j in range(c, m + 1):
                    mat[i][j] -= factor * mat[r][j]
        pivots.append(c)
        r += 1

    for i in range(n):
        if all(mat[i][j] == 0 for j in range(m)) and mat[i][m] != 0:
            return None

    if len(pivots) < m:
        return None

    sol = [Fraction(0)] * m
    for i, c in enumerate(pivots):
        sol[c] = mat[i][m]
    for v, i in index.items():
        x = sol[i]
        if x.denominator != 1:
            return None
        determined[v] = int(x)
    return [v for _, v in sorted(determined.items())]

def equations(q):
    Equation = namedtuple("Equation", ["vars", "sum"])
    equations = []
    for irow in range(q.row_count):
        s = int(q.row_sums[irow])
        eq_vars = []
        for icol in range(q.col_count):
            x = q.cells[irow, icol]
            if x is not None:
                s -= int(x)
            else:
                eq_vars.append((irow, icol))
        if not eq_vars: continue
        equations.append(Equation(eq_vars, s))

    for icol in range(q.col_count):
        s = int(q.col_sums[icol])
        eq_vars = []
        for irow in range(q.row_count):
            x = q.cells[irow, icol]
            if x is not None:
                s -= int(x)
            else:
                eq_vars.append((irow, icol))
        if not eq_vars: continue
        equations.append(Equation(eq_vars, s))
    return equations


# def solve_equation(variables, ):



def main():
    first = True
    while True:
        line = input()
        if line.strip() == '0':
            break
        product_count, store_count = map(int, line.split())

        cells = {}
        row_sums = {}
        col_sums = {}
        for i in range(product_count):
            row = [(None if x == '?' else int(x)) for x in input().split()]
            row_sums[i] = row[-1]
            for k in range(store_count):
                cells[i, k] = row[k]

        row = [(None if x == '?' else int(x)) for x in input().split()]
        for k in range(store_count):
            col_sums[k] = row[k]
        all_sum = row[-1]

        q = Question(all_sum, row_sums, col_sums, cells, product_count, store_count)
        a = solve(q)

        if not first:
            print()
        first = False

        if a is None:
            print("No")
        else:
            for x in a:
                print(x)
        
        input() # ???????£???°???
main()
