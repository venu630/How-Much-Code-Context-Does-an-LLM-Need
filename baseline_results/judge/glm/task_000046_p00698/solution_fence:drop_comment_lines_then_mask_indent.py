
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
    equations_list = []
    var_to_eqs = {}

    for irow in range(q.row_count):
        target = q.row_sums[irow]
        vars_in_eq = []
        for icol in range(q.col_count):
            if q.cells[irow, icol] is None:
                vars_in_eq.append((irow, icol))
        if vars_in_eq:
            eq_id = len(equations_list)
            equations_list.append((set(vars_in_eq), target))
            for var in vars_in_eq:
                if var not in var_to_eqs:
                    var_to_eqs[var] = set()
                var_to_eqs[var].add(eq_id)

    for icol in range(q.col_count):
        target = q.col_sums[icol]
        vars_in_eq = []
        for irow in range(q.row_count):
            if q.cells[irow, icol] is None:
                vars_in_eq.append((irow, icol))
        if vars_in_eq:
            eq_id = len(equations_list)
            equations_list.append((set(vars_in_eq), target))
            for var in vars_in_eq:
                if var not in var_to_eqs:
                    var_to_eqs[var] = set()
                var_to_eqs[var].add(eq_id)

    from collections import deque
    queue = deque()

    for i, (vars_set, target_sum) in enumerate(equations_list):
        if len(vars_set) == 1:
            queue.append(i)

    solved_vars = set()

    while queue:
        eq_idx = queue.popleft()
        vars_set, target_sum = equations_list[eq_idx]

        unsolved_vars = vars_set - solved_vars
        if not unsolved_vars or len(unsolved_vars) != 1:
            continue

        var = unsolved_vars.pop()
        value = target_sum
        determined[var] = value
        solved_vars.add(var)

        for other_eq_idx in var_to_eqs[var]:
            if other_eq_idx == eq_idx:
                continue

            other_vars_set, other_target_sum = equations_list[other_eq_idx]
            if var in other_vars_set:
                equations_list[other_eq_idx] = (other_vars_set, other_target_sum - value)
                new_vars_set = other_vars_set - {var}
                equations_list[other_eq_idx] = (new_vars_set, other_target_sum - value)

                if len(new_vars_set) == 1:
                    queue.append(other_eq_idx)

    unknown_vars_count = sum(1 for i in range(q.row_count) for j in range(q.col_count) if q.cells[i, j] is None)

    if len(determined) != unknown_vars_count:
        return None

    result = []
    for i in range(q.row_count):
        for j in range(q.col_count):
            if q.cells[i, j] is None:
                result.append(determined[(i, j)])
    return result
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
