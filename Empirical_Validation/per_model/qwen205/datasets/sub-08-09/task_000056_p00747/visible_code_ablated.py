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

def main():
      

    if ans is True or ans is False:
        YesNo(ans)
    elif ans is None:
        return

    if isinstance(ans, tuple):
        split_print_space(ans)
    else:
        print(ans)


def solve():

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

















def kiriage_warizan(a, b):
    return -(-a//b)


def iip(listed=False):  
      input()
    try:
              
    except:
                    
        if len(ret) == 1 and listed is False:
            return ret[0]

    if len(ret) == 1 and not listed:
        return ret[0]
    return ret

def iipt(l, listed=True, num_only=True):  
    if isinstance(l, list):
           
      
    for i in range(l):
        ret.append(iip(listed=listed))
    return ret


def saidai_kouyakusuu(A):  
      
    while True:
          
          
        if m == mx:
            return m

        for i in range(l):
            if A[i] % m == 0:
                  
            else:
                  


def index_sorted(sorted_list, target):
       
    if idx != len(sorted_list) and sorted_list[idx] == target:
        return idx
    else:
        return False


def time_debug_10percent():
       
    if a == 9:
        sys.exit()

def time_debug(t):
    time.sleep(    )
    sys.exit()


def make_graph_edge_flat(N):  
      
    for i in range(N-1):
            
          
          
        ret[a].append((b, c))
        ret[b].append((a, c))
    return ret


def sort_tuples(l, index):  
    if isinstance(l, list):
        l.sort(key=lambda x: x[index])
        return l
    else:
          
        return sorted(l, key=lambda x: x[index])


def count_elements(l):  
      
    for i in l:
        if i in d:
              
        else:
              
    return d


def safeget(l, index, default="exception"):  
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


def sortstr(s):  
    return "".join(sorted(s))


def iip_ord(startcode="a"):  
    if isinstance(startcode, str):
          
    return [ord(i) - startcode for i in input()]


def YesNo(s):  
    if s:
        print("Yes")
    else:
        print("No")


def fprint(s):  
    for i in s:
        print(i)


def bitall(N):  
      
    for i in range(2 ** N):
          
        for j in range(N):
            a.append(  )
              
        ret.append(a)
    return ret

def split_print_space(s):  
    print(" ".join([str(i) for i in s]))


def split_print_enter(s):  
    print("\n".join([str(i) for i in s]))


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
        pass
    return ret


def inv(n, mod):  
    return power(n, mod - 2)


def power(n, p, mod_=mod):  
    if p == 0:
        return 1
    if p % 2 == 0:
        return (power(n, p // 2, mod_) ** 2) % mod_
    if p % 2 == 1:
        return (n * power(n, p - 1, mod_)) % mod_


def nibutan_func(func, target, left, right, side="left", seido = 1): 
      
      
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


def nibutan_list(list_, target, side="left"):  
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


class UfTree():
    def __init__(self, maxnum):
          
            
            

    def size(self, a):
        return self._size[self.root(a)]

    def root(self, a):
          
          
        while True:
            if self.parent[cur] == cur:
                return cur
            else:
                  
                  
                  

    def unite(self, a, b):
          
          
        if ra == rb:
            return self

          
          
        return self

if __name__ == "__main__":
    main()