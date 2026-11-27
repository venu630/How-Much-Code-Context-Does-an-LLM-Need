
"""                         

    # ... 

    * Readability counts *
 

    # ... 



def ii(): return int(input())

# ... 


def mi(): return map(int,input().strip().split(" "))


def li(): return list(mi())

# ... 







def ntl(n):return [int(i) for i in str(n)]

# ... 



    
def isPrime(n) : # Check Prime Number or not 

    if (n <= 1) : return False
    if (n <= 3) : return True
    if (n % 2 == 0 or n % 3 == 0) : return False
    i = 5
    while(i * i <= n) : 
        if (n % i == 0 or n % (i + 2) == 0) : 
            return False
        i = i + 6
    return True
 


# For getting input from input.txt file 

#sys.stdin = open('input.txt', 'r')  
  

# Printing the Output to output.txt file 
#sys.stdout = open('output.txt', 'w') 



def main():
    
    
    s=si()
    a=s[0]+s[1]
    a=int(a)
    b=s[2]+s[3]
    b=int(b)
    
   
    
    [MASK]




# region fastio

BUFSIZE = 8192

# ... 








def print(*args, **kwargs):
    """Prints the values to a stream, or to sys.stdout by default."""
    sep, file = kwargs.pop("sep", b" "), kwargs.pop("file", sys.stdout)
    at_start = True
    for x in args:
        if not at_start:
            file.write(sep)
        file.write(str(x))
        at_start = False
    file.write(kwargs.pop("end", b"\n"))
    if kwargs.pop("flush", False):
        file.flush()


sys.stdin, sys.stdout = FastIO(sys.stdin), FastIO(sys.stdout)
input = lambda: sys.stdin.readline().rstrip(b"\r\n")

# endregion

if __name__ == "__main__":
    main()
    #dmain()