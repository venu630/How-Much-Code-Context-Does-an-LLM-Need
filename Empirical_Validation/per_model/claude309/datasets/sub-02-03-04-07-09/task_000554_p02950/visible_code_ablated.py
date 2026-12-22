import os
import sys

    sys.stdin = open("_in.txt", "r")

sys.setrecursionlimit(10 ** 9)




    """
    階乗 0!, 1!, 2!, ..., max!
    :param int max:
    :param int mod:
    :return:
    """
    ret = [1]
    n = 1
        for i in range(1, max + 1):
            n *= i
            n %= mod
            ret.append(n)
        for i in range(1, max + 1):
            n *= i
            ret.append(n)
     


    """
    逆元のリスト 0 から max まで
    :param int max:
    :param int mod:
    """
    invs = [1] * (max + 1)
    for x in range(2, max + 1):
        invs[x] = (-(mod // x) * invs[mod % x]) % mod
     


    """
    階乗 0!, 1!, 2!, ..., max! の逆元
    :param int max:
    :param int mod:
    """
    ret = []
    r = 1
    for inv in mod_invs(max, mod):
        r = r * inv % mod
        ret.append(r)
     


        """
        :param int max:
        :param int mod: 3 以上の素数であること
        """
        self._factorials = get_factorials(max, mod)
        self._finvs = factorial_invs(max, mod)
        self._mod = mod

        """
        :param int n:
        :param int r:
        :rtype: int
        """
             
         
                
                 
                 
                   
                 
        


  sys.stdin.readline()
   sys.stdin.readline()



[MASK]
print(*B[::-1])