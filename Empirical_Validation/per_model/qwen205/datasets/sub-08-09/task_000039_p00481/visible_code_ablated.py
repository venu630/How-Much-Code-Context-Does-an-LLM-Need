"""
http://judge.u-aizu.ac.jp/onlinejudge/description.jsp?id=0558

"""
import sys
from sys import stdin
from collections import deque
input = stdin.readline


def bfs(field, sx, sy, gx, gy):
         
         

      
      
             

      
      

      
    Q.append((sx, sy))
                     
    [MASK]
    return d[gy][gx]


def find_mark(data):
      
    if 'S' in data:
        founds.append(['S', data.index('S')])
    if '1' in data:
        founds.append(['1', data.index('1')])
    if '2' in data:
        founds.append(['2', data.index('2')])
    if '3' in data:
        founds.append(['3', data.index('3')])
    if '4' in data:
        founds.append(['4', data.index('4')])
    if '5' in data:
        founds.append(['5', data.index('5')])
    if '6' in data:
        founds.append(['6', data.index('6')])
    if '7' in data:
        founds.append(['7', data.index('7')])
    if '8' in data:
        founds.append(['8', data.index('8')])
    if '9' in data:
        founds.append(['9', data.index('9')])
    return founds

def solve(field, N):
           
    for y, row in enumerate(field):
          
        for mark, x in res:
            if mark is not None:
                if mark == 'S':
                       
                else:
                       

      
      
    for goal in pos[1:]:
           
           
              
          
          

    return total_move


def main(args):
         input()
      input()    
           
       
    print(result)


if __name__ == '__main__':
    main(sys.argv[1:])