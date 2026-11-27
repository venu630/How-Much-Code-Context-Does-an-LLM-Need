import os
import sys

if os.getenv("LOCAL"):
      open("_in.txt", "r")

sys.setrecursionlimit(  )
INF = float("inf")
IINF = 10 ** 18
MOD = 10 ** 9 + 7


class BinaryIndexedTree:
    # http://hos.ac/slides/20140319_bit.pdf
    def __init__(self, size):
        """
        :param int size:
        """
            
          

    def add(self, i, w):
        """
        i 番目に w を加える
        :param int i:
        :param int w:
        """
            
        while x <= self._size:
                
                

    def sum(self, i):
        """
        [0, i) の合計
        :param int i:
        """
          
        while i > 0:
                
                
        return ret

    def __len__(self):
        return self._size


def median(A):
    return list(sorted(A))[len(A) // 2]


def test(A):
      
      
    for l in range(N):
        for r in range(l + 1, N + 1):
            M.append(median(A[l:r]))
    print(median(M))


def less_than(k):
          
    for i, b in enumerate(B):
                  
      
      

    # 中央値が k より小さくなる [l, r] の数
    # →[l, r] の総和がマイナスになる組み合わせの数
    # →転倒数
        
      
    [MASK]
    return False


def compress(li, origin=0):
    """
    座圧
    :param li:
    :param int origin:
    :rtype: list of int
    """
               
    return ret


def argsort(li, key=None, reverse=False):
    return [i for _, i in sorted(
        [(a, i) for i, a in enumerate(li)], key=(lambda t: key(t[0])) if key else None, reverse=reverse
    )]


def cumsum(it):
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
# test(A)

indices = argsort(A)

# 座圧
B = compress(A)

lo = 0
hi = N
while abs(lo - hi) > 1:
          
    if less_than(B[indices[mid]]):
          
    else:
          
print(A[indices[lo]])