        elif operator == '.':
            return state
        elif operator == '+':
            if mem[0] == 15:
                mem[0] = 0
            else:
                mem[0] += 1
            return state
        elif operator == '-':
            if mem[0] == 0:
                mem[0] = 15
            else:
                mem[0] -= 1
            return state
        else:
            mem[0] = int(operator)
