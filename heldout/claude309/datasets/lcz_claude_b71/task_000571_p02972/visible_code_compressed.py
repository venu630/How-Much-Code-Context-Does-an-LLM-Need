# ... 



def main():
    N = iip(False)
    A = iip(True)

    result = [0] * (N+2)
    ans = []

    [MASK]


    print(sum(result))

    #print(result)
    for i, res in enumerate(result):
        if res == 1:
            ans.append(i)
    split_print_space(ans)


#####################################################ライブラリ集ここから

# ... 



 

def searchsorted(sorted_list, n, side):

    # ... 

    l = 0
    r = len(sorted_list)
 

    # ... 

            return l

# ... 





def conbination(n, r, mod, test=False):
    if n <=0:
        return 0
    if r == 0:
        return 1
    if r < 0:
        return 0
    if r == 1:
        return n
    ret = 1
    for i in range(n-r+1, n+1):
        ret *= i
        ret = ret % mod

    bunbo = 1
    for i in range(1, r+1):
        bunbo *= i
        bunbo = bunbo % mod

    ret = (ret * inv(bunbo, mod)) % mod
    if test:
        #print(f"{n}C{r} = {ret}")
        pass
    return ret

# ... 
