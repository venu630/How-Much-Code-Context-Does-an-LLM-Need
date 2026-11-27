class Scanner():
    @staticmethod
    def int():
         
    @staticmethod
    def string():
         
    @staticmethod
    def map_int():
            
    @staticmethod
    def string_list(n):
            
    @staticmethod
    def int_list_list(n):
            
    @staticmethod
    def int_cols_list(n):
            
class Math():
    @staticmethod
    def gcd(a, b):
        if b == 0:
             
         
    @staticmethod
    def lcm(a, b):
         
    @staticmethod
    def roundUp(a, b):
        
    @staticmethod
    def toUpperMultiple(a, x):
         
    @staticmethod
    def toLowerMultiple(a, x):
         
    @staticmethod
    def nearPow2(n):
        if n <= 0:
             
        if n & (n - 1) == 0:
             
        ret=1
        while(n > 0):
            ret<<=1
            n>>=1
         
    @staticmethod
    def sign(n):
        if n == 0:
             
        if n < 0:
            
         
    @staticmethod
    def isPrime(n):
        if n < 2:
             
        if n == 2:
             
        if n % 2 == 0:
             
        d=int(n**0.5)+1
        for i in range(3, d + 1, 2):
            if n % i == 0:
                 
         
MOD = int(1e09) + 7
INF = int(1e15)
def main():
    N=Scanner.int()
    S=Scanner.string()
    c1,c2=0,0
    [MASK]
    ans="("*c2+S+")"*c1
    
if __name__ == "__main__":
    main()