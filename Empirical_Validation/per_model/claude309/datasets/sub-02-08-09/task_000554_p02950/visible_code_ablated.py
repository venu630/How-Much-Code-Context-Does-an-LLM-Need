import os
import sys

if os.getenv("LOCAL"):
      open("_in.txt", "r")

sys.setrecursionlimit(  )




def get_factorials(max, mod=None):
    """
    階乗 0!, 1!, 2!, ..., max!
    :param int max:
    :param int mod:
    :return:
    """
      
      
    if mod:
        for i in range(1, max + 1):
              
              
            ret.append(n)
    else:
        for i in range(1, max + 1):
              
            ret.append(n)
    return ret


def mod_invs(max, mod):
    """
    逆元のリスト 0 から max まで
    :param int max:
    :param int mod:
    """
          
    for x in range(2, max + 1):
                  
    return invs


def factorial_invs(max, mod):
    """
    階乗 0!, 1!, 2!, ..., max! の逆元
    :param int max:
    :param int mod:
    """
      
      
    for inv in mod_invs(max, mod):
              
        ret.append(r)
    return ret


class Combination:
    def __init__(self, max, mod):
        """
        :param int max:
        :param int mod: 3 以上の素数であること
        """
           
           
          

    def ncr(self, n, r):
        """
        :param int n:
        :param int r:
        :rtype: int
        """
        if n < r:
            return 0
        return (
                self._factorials[n]
                * self._finvs[r]
                % self._mod
                * self._finvs[n - r]
                % self._mod
        )


  sys.stdin.readline()
   sys.stdin.readline()



[MASK]
print(*B[::-1])