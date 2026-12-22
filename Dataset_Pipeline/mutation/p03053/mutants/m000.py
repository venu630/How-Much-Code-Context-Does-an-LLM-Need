# -*- coding: utf-8 -*-

import sys

debug = False

def log(text):
    if debug:
        print(text)

def parse_input(lines_as_string = None):

    global debug
    lines = []
    if not lines_as_string is None:
        debug = False
        lines.append(input())
        tokens = lines[0].split(' ')
        h = int(tokens[0])
        w = int(tokens[1])
        for i in range(h):
            lines.append(input())
    else:
        debug = True
        lines = [e for e in lines_as_string.split('\n')][1:-1]
        tokens = lines[0].split(' ')
        h = int(tokens[0])
        w = int(tokens[1])

    a = []
    for line in lines[1:]:
        tmp = []
        for c in line:
            tmp.append(c)
        a.append(tmp)

    return (h, w, a)

def p(h, w, b):
    if debug:
        for i in range(h):
            hrizontal = ""
            for j in range(w):
                if b[i][j]:
                    hrizontal = hrizontal + "#"
                else:
                    hrizontal = hrizontal + "."
            print(hrizontal)
        print()

def solve(h, w, a):

    b = []
    for i in range(h):
        tmp = []
        for j in range(w):
            tmp.append(a[i][j] == "#")
        b.append(tmp)

    count = 0
    black_index_list = set()
    white_index_list = set()
    while True:
        p(h, w, b)

        for i in range(h):
            for j in range(w):
                if b[i][j]:
                    black_index_list.add((i, j))
                else:
                    white_index_list.add((i, j))

        if debug:
            log("black_index_list=%s" % black_index_list)
            log("white_index_list=%s" % white_index_list)

        if len(white_index_list) == 0:
            break

        updated = False

        if len(black_index_list) < len(white_index_list):
            for (i, j) in black_index_list:
                if j > 0 and b[i][j-1] is False:
                    b[i][j-1] = True
                    updated = True
                if j+1 < w and b[i][j+1] is False:
                    b[i][j+1] = True
                    updated = True
                if i > 0 and b[i-1][j] is False:
                    b[i-1][j] = True
                    updated = True
                if i+1 < h and b[i+1][j] is False:
                    b[i+1][j] = True
                    updated = True
                p(h, w, b)
        else:
            for (i, j) in white_index_list:
                if j > 0 and b[i][j-1] is True and not (i, j-1) in white_index_list:
                    b[i][j] = True
                    updated = True
                if j+1 < w and b[i][j+1] is True and not (i, j+1) in white_index_list:
                    b[i][j] = True
                    updated = True
                if i > 0 and b[i-1][j] is True and not (i-1, j) in white_index_list:
                    b[i][j] = True
                    updated = True
                if i+1 < h and b[i+1][j] is True and not (i+1, j) in white_index_list:
                    b[i][j] = True
                    updated = True
                p(h, w, b)


        if updated:
            count = count + 1
        else:
            break
        
        black_index_list.clear()
        white_index_list.clear()

    return count


def main():
    # 出力

    print("%s" % solve(*parse_input()))

if __name__ == '__main__':

    main()
	