import os
import sys

    sys.stdin = open("_in.txt", "r")

sys.setrecursionlimit(10 ** 9)


        """
        :param int size:
        """
        self._bit = [0] * size
        self._size = size

        """
        i 番目に w を加える
        :param int i:
        :param int w:
        """
        x = i + 1
        while x <= self._size:
            self._bit[x - 1] += w
            x += x & -x

        """
        [0, i) の合計
        :param int i:
        """
        ret = 0
        while i > 0:
            ret += self._bit[i - 1]
            i -= i & -i
         

         


       


    N = len(A)
    M = []
    for l in range(N):
        for r in range(l + 1, N + 1):
            M.append(median(A[l:r]))
    print(median(M))


    arr = [0] * (N + 1)
    for i, b in enumerate(B):
        arr[i + 1] = 1 if b >= k else -1
    cum = cumsum(arr)
    idx = argsort(cum)

    bit = BinaryIndexedTree(size=len(cum) + 1)
    count = 0
    [MASK]
     


    """
    座圧
    :param li:
    :param int origin:
    :rtype: list of int
    """
    *ret, = map({v: i + origin for i, v in enumerate(sorted(set(li)))}.__getitem__, li)
     


          
                      
    


    """
    累積和
    :param collections.Iterable it:
    :return:
    """
    cs = 0
    ret = []
    for v in it:
        cs += v
        ret.append(cs)
     


  sys.stdin.buffer.readline()
   sys.stdin.buffer.readline()



while abs(lo - hi) > 1:
    mid = (lo + hi) // 2
        hi = mid
        lo = mid
print(A[indices[lo]])