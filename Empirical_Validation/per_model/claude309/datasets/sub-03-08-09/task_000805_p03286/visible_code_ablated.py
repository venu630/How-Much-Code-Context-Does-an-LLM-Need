mod = 10 ** 9 + 7
mod2 = 2 ** 61 + 1
from collections import deque
import heapq
from bisect import bisect_left, insort_left, bisect_right

_NUMINT_ALL = list(range(10))


      

    if ans in [True, False]:
        YesNo(ans)
    elif ans is not None:
        print(ans)


      

       
      
      
    [MASK]


    result.reverse()
      
      
    for i in result:
        if f:
            r.append(i)
        elif i == 1:
            r.append(i)
              

    print("".join([str(i) for i in r]))





    if num_only:
              input()
    else:
                    input()

    if len(ret) == 1 and not listed:
        return ret[0]
    return ret



      
    while True:
          
          
        if m == mx:
            return m

        for i in range(l):
            if A[i] % m == 0:
                  
            else:
                  



    if isinstance(l, list):
        l.sort(key=lambda x: x[index])
        return l
    else:
          
        return sorted(l, key=lambda x: x[index])



      
    for i in l:
        if i in d:
              
        else:
              
    return d



    if index >= len(l):                      
        if default == "exception":
            raise Exception("".join(["safegetに不正な値 ", index, "が渡されました。配列の長さは", len(l), "です"]))
        else:
            return default
    elif index < 0:
        if default == "exception":
            raise Exception("".join(["safegetに不正な値 ", index, "が渡されました。負の値は許可されていません"]))
        else:
            return default
    else:
        return l[index]



      
    for i in range(l):
        ret.append(iip(listed=listed, num_only=num_only))
    return ret



    return "".join(sorted(s))



    if isinstance(startcode, str):
          
    return [ord(i) - startcode for i in input()]



    if s:
        print("Yes")
    else:
        print("No")



    for i in s:
        print(i)



      
    for i in range(2 ** N):
          
        for j in range(N):
            a.append(  )
              
        ret.append(a)
    return ret


    print(" ".join([str(i) for i in s]))



    print("\n".join([str(i) for i in s]))



      
    for i in range(2, int(n ** 0.5) + 1):
        while n % i == 0:
              
            ret.append(i)
        if i > n:
            break
    if n != 1:
        ret.append(n)
    return ret



    if n <= 0:
        return 0
    if r == 0:
        return 1
    if r < 0:
        return 0
    if r == 1:
        return n
      
    for i in range(n - r + 1, n + 1):
          
            

      
    for i in range(1, r + 1):
          
            

           
    if test:
        pass
    return ret



    return power(n, mod - 2)



    if p == 0:
        return 1
    if p % 2 == 0:
        return (power(n, p // 2, mod_) ** 2) % mod_
    if p % 2 == 1:
        return (n * power(n, p - 1, mod_)) % mod_


if __name__ == "__main__":
    main()