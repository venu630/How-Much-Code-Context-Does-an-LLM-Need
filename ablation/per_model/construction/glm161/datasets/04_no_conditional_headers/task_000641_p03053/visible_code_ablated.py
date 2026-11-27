# -*- coding: utf-8 -*-

import sys

debug = False

def log(text):
        print(text)

def parse_input(lines_as_string = None):

    global debug
    lines = []
    [MASK]

    a = []
    for line in lines[1:]:
        tmp = []
        for c in line:
            tmp.append(c)
        a.append(tmp)

    return (h, w, a)

def p(h, w, b):
        for i in range(h):
            hrizontal = ""
            for j in range(w):
                    hrizontal = hrizontal + "#"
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
                    black_index_list.add((i, j))
                    white_index_list.add((i, j))

            log("black_index_list=%s" % black_index_list)
            log("white_index_list=%s" % white_index_list)

            break

        updated = False

            for (i, j) in black_index_list:
                    b[i][j-1] = True
                    updated = True
                    b[i][j+1] = True
                    updated = True
                    b[i-1][j] = True
                    updated = True
                    b[i+1][j] = True
                    updated = True
                p(h, w, b)
            for (i, j) in white_index_list:
                    b[i][j] = True
                    updated = True
                    b[i][j] = True
                    updated = True
                    b[i][j] = True
                    updated = True
                    b[i][j] = True
                    updated = True
                p(h, w, b)


            count = count + 1
            break
        
        black_index_list.clear()
        white_index_list.clear()

    return count


def main():
    # 出力

    print("%s" % solve(*parse_input()))


    main()