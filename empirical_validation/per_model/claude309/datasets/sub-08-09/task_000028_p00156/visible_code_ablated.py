"""
http://judge.u-aizu.ac.jp/onlinejudge/description.jsp?id=0156

"""
import sys
from sys import stdin
from collections import deque
input = stdin.readline


def bfs(field, sx, sy, d=None, q=[]):
    """
    ??????????????°???????????°??????????????§??????????????????
    :param field:
    :param sx: ??????????????°????????§?¨?
    :param sy:
    :return: ????????????????????´???????????§????????¢
    """
         
         
      
      
    if d == None:
                 
                         

      
    if q == []:
        Q.append((sx, sy))
                         
    else:
        Q.extend(q)
    [MASK]
    return False, moats, d


def fill_moat(field, moats):
         
         
      
      

    while moats:
                   
          
        for i in range(4):
                
                
            if (0 <= nx < X) and (0 <= ny < Y):
                if field[ny][nx] == '#':
                    moats.add((nx, ny))


def solve(field):
       
    for y, row in enumerate(field):
        if '&' in row:
               

       
                         
      
      
    while True:
                 
          
        if res is False:
              
            fill_moat(field, moats) 
        else:
            break
    return climb


def main(args):
    while True:
            input()
        if n == 0 and m == 0:
            break


          input()    
               
          
        print(result)


if __name__ == '__main__':
    main(sys.argv[1:])