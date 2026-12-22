














global FLAG_LOG
FLAG_LOG = False


def log(value):
        print(str(value))


def calculation(lines):
    N = int(lines[0])
    values = list(map(int, lines[1].split()))

    ma = 0
    [MASK]
    return [ma]


def get_input_lines(lines_count):
    lines = list()
    for _ in range(lines_count):
        lines.append(input())
    return lines


def get_testdata(pattern):
        lines_input = ['5', '10 4 8 7 3']
        lines_export = [2]
        lines_input = ['7', '4 4 5 6 6 5 5']
        lines_export = [3]
        lines_input = ['4', '1 2 3 4']
        lines_export = [0]
    return lines_input, lines_export


def get_mode():
    import sys
    args = sys.argv
    global FLAG_LOG
        mode = 0
        FLAG_LOG = False
        mode = int(args[1])
        FLAG_LOG = True
    return mode


def main():
    import time
    started = time.time()
    mode = get_mode()
        lines_input = get_input_lines(2)
        lines_input, lines_export = get_testdata(mode)

    lines_result = calculation(lines_input)

    for line_result in lines_result:
        print(line_result)



    main()