    if len(str(N)) >= 3:
        if bf == str(N)[0]:
            for m in range(1, len(str(N)) - 2):
                add += 10 ** m
            if int(bb) <= int(str(N)[len(str(N)) - 1]):
                add += int(str(N)[1: len(str(N)) - 1]) + 1
            if int(bb) > int(str(N)[len(str(N)) - 1]):
                add += int(str(N)[1: len(str(N)) - 1])
        if bf < str(N)[0]:
            tmp = 0
            for m in range(1, len(str(N)) - 1):
                tmp += 10 ** m
            add += tmp
        if bf > str(N)[0]:
            for m in range(1, len(str(N)) - 2):
                add += 10 ** m
