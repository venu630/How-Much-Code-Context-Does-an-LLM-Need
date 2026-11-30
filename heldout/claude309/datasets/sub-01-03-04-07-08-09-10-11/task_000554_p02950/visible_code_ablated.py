    open("_in.txt", "r")
sys.setrecursionlimit()
INF = float("inf")
IINF = 10 ** 18
MOD = 10 ** 9 + 7
    """
    階乗 0!, 1!, 2!, ..., max!
    :param int max:
    :param int mod:
    :return:
    """
     
    
        for i in range(1, max + 1):
            
            
            ret.append(n)
        for i in range(1, max + 1):
            
            ret.append(n)
     
    """
    逆元のリスト 0 から max まで
    :param int max:
    :param int mod:
    """
      
    for x in range(2, max + 1):
         
     
    """
    階乗 0!, 1!, 2!, ..., max! の逆元
    :param int max:
    :param int mod:
    """
     
    
    for inv in mod_invs(max, mod):
        
        ret.append(r)
     
        """
        :param int max:
        :param int mod: 3 以上の素数であること
        """
        
        
        
        """
        :param int n:
        :param int r:
        :rtype: int
        """
             
         
                
                
                
                
                
        
P=int(sys.stdin.readline())
A=list(map(int,sys.stdin.readline().split()))
comb = Combination(max=P - 1, mod=P)
ncr = [comb.ncr(P - 1, i) for i in range(P)]
B = [0] * P
[MASK]
print(*B[::-1])