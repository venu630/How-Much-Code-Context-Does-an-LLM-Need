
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
    def solve(q):
        determined = {}
        equations_list = equations(q)

        # Keep iterating until no more progress can be made
        changed = True
        while changed:
            changed = False
            for eq in equations_list:
                unknown_vars = [var for var in eq.vars if var not in determined]
                if len(unknown_vars) == 0:
                    continue
                if len(unknown_vars) == 1:
                    # Only one unknown variable left in this equation
                    var = unknown_vars[0]
                    # Calculate the value using the equation: sum of knowns + unknown = eq.sum
                    known_sum = sum(determined[v] for v in eq.vars if v in determined)
                    determined[var] = eq.sum - known_sum
                    changed = True

        # Check if all unknowns are determined
        all_unknowns = [(i, j) for i in range(q.row_count) for j in range(q.col_count) if q.cells[i, j] is None]
        if len(determined) == len(all_unknowns):
            # Verify consistency with all equations
            for eq in equations_list:
                total = sum(determined.get(v, q.cells[v[0], v[1]]) for v in eq.vars)
                if total != eq.sum:
                    return None
            return [determined[var] for var in all_unknowns]
        else:
            return None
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
