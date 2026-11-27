# -*- coding: utf-8 -*-

import sys

debug = False

# ... 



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

# ... 


 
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
 

    # ... 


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