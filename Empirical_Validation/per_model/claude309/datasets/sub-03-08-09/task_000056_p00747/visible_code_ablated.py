mod = 10 ** 9 + 7
mod2 = 2 ** 61 + 1
from collections import deque
import heapq
import time
from bisect import bisect_left, insort_left, bisect_right
import sys
import random
import itertools

input = sys.stdin.readline
_NUMINT_ALL = list(range(10))
_START_TIME = time.time()
INDEX_KETA = 10**12

      

    if ans is True or ans is False:
        YesNo(ans)
    elif ans is None:
        return

    if isinstance(ans, tuple):
        split_print_space(ans)
    else:
        print(ans)



    while True:
           
        if (w, h) == (0, 0):
            break

          
        for x in range(w):
            for y in range(h):
                   

        for i in range(h*2-1):
            [MASK]


           
          
        que.append((0, 0, 1))

          
        while True:
            if not que:
                print(0)
                break

                

            for x_target, y_target in edge[x, y]:
                if (x_target, y_target) == (w-1, h-1):
                    print(depth+1)
                      
                    break

                if (x_target, y_target) in old_route:
                    continue
                   
                que.append((x_target, y_target, ))

            if fin:
                break

















    return -(-a//b)



      input()
    try:
              
    except:
                    
        if len(ret) == 1 and listed is False:
            return ret[0]

    if len(ret) == 1 and not listed:
        return ret[0]
    return ret


    if isinstance(l, list):
           
      
    for i in range(l):
        ret.append(iip(listed=listed))
    return ret



      
    while True:
          
          
        if m == mx:
            return m

        for i in range(l):
            if A[i] % m == 0:
                  
            else:
                  


       
    if idx != len(sorted_list) and sorted_list[idx] == target:
        return idx
    else:
        return False


       
    if a == 9:
        sys.exit()

    time.sleep(    )
    sys.exit()



      
    for i in range(N-1):
            
          
          
        ret[a].append((b, c))
        ret[b].append((a, c))
    return ret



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



      
      
    if seido == 1:
              
    else:
              
    while r-l > seido:
        if seido == 1:
                  
        else:
                  
        if func(x) == target:
            if side == "left":
                
            else:
                


        elif func(x) > target:
              
        else:
              

    if side == "left" and func(r) == target:
        return r
    elif side != "left" and func(l) == target:
        return l
    elif side == "left":
        return l
    else:
        return r



    if not isinstance(list_, list):
          

      
      
          
    while r-l > 1:
          
        if list_[x] == target:
            return x
        elif list_[x] > target:
              
        else:
              

    if side == "left" or list_[x] == target:
        return l
    else:
        return r


          
            
            

        return self._size[self.root(a)]

          
          
        while True:
            if self.parent[cur] == cur:
                return cur
            else:
                  
                  
                  

          
          
        if ra == rb:
            return self

          
          
        return self

if __name__ == "__main__":
    main()