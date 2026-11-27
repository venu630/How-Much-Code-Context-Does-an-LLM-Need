#!/usr/bin/python3

import array
import os
import sys


def main():
      
      
    print(solve(S, T))


def solve(S, T):
      
      

                   
    for i in range(sn):
            
        for j in range(i, -1, -1):
            if sd[idx][j] != sn + 1:
                break
                
                   
    for i in range(tn):
            
        for j in range(i, -1, -1):
            if td[idx][j] != tn + 1:
                break
                
    #dprint('sd', sd)
    #dprint('td', td)

                
    for b in (0, 1):
        for i in range(sn + 1):
            sb[b][sd[b][i]].append(i)
        sb[b][  ].append(  )
                
    for b in (0, 1):
        for i in range(tn + 1):
            tb[b][td[b][i]].append(i)
        tb[b][  ].append(  )
    #dprint('sb', sb)
    #dprint('tb', tb)

         
          
             
      
    q.add((  ,   ))
      
    [MASK]

    #dprint('dists', dists)

      
        
      
    while (i, j) != (sn + 1, tn + 1):
        #dprint('->', i, j)
                    
                    
        if dists[ni][nj] == d - 1:
            ans.append('0')
        else:
            ans.append('1')
                        
                        
          
          
          

    return ''.join(ans)


###############################################################################
# AUXILIARY FUNCTIONS

DEBUG = 'DEBUG' in os.environ


def inp():
    return sys.stdin.readline().rstrip()


def read_int():
    return int(inp())


def read_ints():
    return [int(e) for e in inp().split()]


def dprint(*value, sep=' ', end='\n'):
    if DEBUG:
        print(*value, sep=sep, end=end)


if __name__ == '__main__':
    main()