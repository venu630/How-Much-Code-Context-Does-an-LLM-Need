# -*- coding: utf-8 -*-

import sys

debug = False

def log(text):
    if debug:
        print(text)

def parse_input(lines_as_string = None):

    global debug
      
    [MASK]

      
    for line in lines[1:]:
          
        for c in line:
            tmp.append(c)
        a.append(tmp)

    return (h, w, a)

def p(h, w, b):
    if debug:
        for i in range(h):
              
            for j in range(w):
                if b[i][j]:
                        
                else:
                        
            print(hrizontal)
        print()

def solve(h, w, a):

      
    for i in range(h):
          
        for j in range(w):
            tmp.append(  )
        b.append(tmp)

      
      
      
    while True:
        p(h, w, b)

        for i in range(h):
            for j in range(w):
                if b[i][j]:
                    black_index_list.add((i, j))
                else:
                    white_index_list.add((i, j))

        if debug:
            log(  )
            log(  )

        if len(white_index_list) == 0:
            break

          

        if len(black_index_list) < len(white_index_list):
            for (i, j) in black_index_list:
                if j > 0 and b[i][j-1] is False:
                      
                      
                if j+1 < w and b[i][j+1] is False:
                      
                      
                if i > 0 and b[i-1][j] is False:
                      
                      
                if i+1 < h and b[i+1][j] is False:
                      
                      
                p(h, w, b)
        else:
            for (i, j) in white_index_list:
                if j > 0 and b[i][j-1] is True and not (i, j-1) in white_index_list:
                      
                      
                if j+1 < w and b[i][j+1] is True and not (i, j+1) in white_index_list:
                      
                      
                if i > 0 and b[i-1][j] is True and not (i-1, j) in white_index_list:
                      
                      
                if i+1 < h and b[i+1][j] is True and not (i+1, j) in white_index_list:
                      
                      
                p(h, w, b)


        if updated:
                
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