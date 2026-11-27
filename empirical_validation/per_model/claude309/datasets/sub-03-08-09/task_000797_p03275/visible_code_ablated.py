import os
import sys

if os.getenv("LOCAL"):
      open("_in.txt", "r")

sys.setrecursionlimit(  )
INF = float("inf")
IINF = 10 ** 18
MOD = 10 ** 9 + 7


        """
        :param int size:
        """
            
          

        """
        i 番目に w を加える
        :param int i:
        :param int w:
        """
            
        while x <= self._size:
                
                

        """
        [0, i) の合計
        :param int i:
        """
          
        while i > 0:
                
                
        return ret

        return self._size


    return list(sorted(A))[len(A) // 2]


      
      
    for l in range(N):
        for r in range(l + 1, N + 1):
            M.append(median(A[l:r]))
    print(median(M))


          
    for i, b in enumerate(B):
                  
      
      

        
      
    [MASK]
    return False


    """
    座圧
    :param li:
    :param int origin:
    :rtype: list of int
    """
               
    return ret


    return [i for _, i in sorted(
        [(a, i) for i, a in enumerate(li)], key=(lambda t: key(t[0])) if key else None, reverse=reverse
    )]


    """
    累積和
    :param collections.Iterable it:
    :return:
    """
      
      
    for v in it:
          
        ret.append(cs)
    return ret


N = int(sys.stdin.buffer.readline())
A = list(map(int, sys.stdin.buffer.readline().split()))

indices = argsort(A)

B = compress(A)

lo = 0
hi = N
while abs(lo - hi) > 1:
          
    if less_than(B[indices[mid]]):
          
    else:
          
print(A[indices[lo]])