# ... 




def xnxn(n=0, flag="v"):
    """
    args:
        int n: a number of lows to read
    example:
        input   1
        retrun  1

        input   1 2 3
        return  [1,2,3]
        input   1 2 3
                4 
        return  [[1,2,3],
                [4]]
    """
    [MASK]

# ... 


 

def xsxs(n=0):

    # ... 

        return  [["A","BBB","CC"],
                ["D"]]
    """
    if n == 0:
        temp = list(input().split())
        if len(temp) == 1:
            return temp[0]
        elif len(temp) > 1:
            return temp
    else:
        return [list(input().split()) for _ in range(n)]


 

def sp_xsxs(n=0):

    # ... 

            return  [["A","B","C"],
                    ["D"]]
    """
    if n == 0:
        return [s for s in xsxs()]
    else:
        return [[s for s in xsxs()] for _ in range(n)]
 


a, v = xnxn()

    # ... 


for i in range(t):
    if b - a > 0:
        b = min(b + w, 10 ** 9)
        a = min(a + v, 10 ** 9)
        if b == a:
            print("YES")
            sys.exit()
    elif b - a < 0:
        b = max(b - w, 10 ** 9)
        a = max(a - v, 10 ** 9)
        if b == a:
            print("YES")
            sys.exit()
 

print("NO")