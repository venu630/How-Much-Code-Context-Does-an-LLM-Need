mod = 10 ** 9 + 7
mod2 = 2**61+1
from collections import deque
import heapq
from bisect import bisect_left, insort_left

def iip(listed):
          input()
    if len(ret) == 1 and not listed:
        return ret[0]
    return ret

def iip_ord():
    return [ord(i) - ord("a") for i in input()]


def main():
      input()
                 
    #print(S)

    S.reverse()


              
      

      
    for keta, s in enumerate(S, 1):
          
          
        #print(kake)

        [MASK]

    #for s, i in zip(dp, S):
    #    print(sum(s) % mod)
    #    print(i)

    print(dp[len(S)][5])
    #print()
    #print(next)
    #print(next[5])


def solve():
       
      
    for i in range(N):
          

    for i in range(M):
           
        lines[].append()
        lines[].append()

      
    for a in range(1, N):
          
        for i in c:
            for j in range(N):
                if j in i:
                    continue
                      
                ct.append(j)
                n.append(ct)
          

      
    for i in c:
        for j in range(N):
            if j not in i:
                break
        else:
            kh.append(i)

      
    for root in kh:
        for i in range(N):
            if i == N-1:
                  
                break
            else:
                if not root[i+1] in lines[root[i]]:
                    break

    print(ans)

#####################################################ライブラリ集ここから

def split_print_space(s):
    print(" ".join([str(i) for i in s]))


def split_print_enter(s):
    print("\n".join([str(i) for i in s]))


def koenai_saidai_x_index(sorted_list, n):
      
      
    if len(sorted_list) == 0:
        return False
    if sorted_list[0] > n:
        return False

    while r - l > 1:
              
        if sorted_list[x] == n:
            return x
        elif sorted_list[x] > n:
              
        else:
              
    return l


def searchsorted(sorted_list, n, side):
    if side not in ["right", "left"]:
        raise Exception("sideはrightかleftで指定してください")

      
      

    if n > sorted_list[-1]:
        # print(sorted_list)
        return len(sorted_list)
    if n < sorted_list[0]:
        return 0

    while r - l > 1:
              
        if sorted_list[x] > n:
              
        elif sorted_list[x] < n:
              
        else:
            if side == "left":
                  
            elif side == "right":
                  

    if side == "left":
        if sorted_list[l] == n:
            return r - 1
        else:
            return r

    if side == "right":
        if sorted_list[l] == n:
            return l + 1
        else:
            return l


def soinsuu_bunkai(n):
      
    for i in range(2, int(n ** 0.5) + 1):
        while n % i == 0:
              
            ret.append(i)
        if i > n:
            break
    if n != 1:
        ret.append(n)
    return ret


def conbination(n, r, mod, test=False):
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
        # print(f"{n}C{r} = {ret}")
        pass
    return ret


def inv(n, mod):
    return power(n, mod - 2)


def power(n, p, mod_= mod):
    if p == 0:
        return 1
    if p % 2 == 0:
        return (power(n, p // 2, mod_) ** 2) % mod_
    if p % 2 == 1:
        return (n * power(n, p - 1, mod_)) % mod_


if __name__ == "__main__":
    main()