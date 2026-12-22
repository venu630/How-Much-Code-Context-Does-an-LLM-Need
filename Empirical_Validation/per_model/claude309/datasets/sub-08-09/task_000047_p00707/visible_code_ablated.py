import sys
from collections import deque

W,H,C = None,None,None
mmax = None

def main():
    global W,H,C,mmax

    while True:
          input()
        if not W and not H:
            return
          
              
        for _ in range(H):
            C.append(list(input()))

          


        for i in reversed(range(H)):
            for j in reversed(range(W)):
                if mmax[i][j] != -1:
                    continue
                   
        
        print(num)


def bfs(y,x):
    global W,H,C,mmax

    if not C[y][x].isdigit():
        return 0

      
      
       
      

    queue.appendleft((C[y][x],(y,x)))
      

    [MASK]

    return num









def visualize(mmap):
    for row in mmap:
        print(" ".join(row))

            

if __name__ == '__main__':
    main()