    if lines_as_string is None:
        debug = False
        lines.append(input())
        tokens = lines[0].split(" ")
        h = int(tokens[0])
        w = int(tokens[1])
        for i in range(h):
            lines.append(input())
    else:
        debug = True
        lines = [e for e in lines_as_string.split("\n")][1:-1]
        tokens = lines[0].split(" ")
        h = int(tokens[0])
        w = int(tokens[1])
