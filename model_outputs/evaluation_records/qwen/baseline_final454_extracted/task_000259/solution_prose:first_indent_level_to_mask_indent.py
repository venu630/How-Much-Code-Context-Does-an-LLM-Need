mod = 10 ** 9 + 7
mod2 = 2**61+1
from collections import deque
import heapq
from bisect import bisect_left, insort_left, bisect_right

def iip(listed=True):
    ret = [int(i) for i in input().split()]
    if len(ret) == 1 and not listed:
        return ret[0]
    return ret

def iip_ord():
    return [ord(i) - ord("a") for i in input()]


def main():
    ans = solve()
    if ans is not None:
        print(ans)

def solve():
    N, M = iip(False)
    A = [iip(False) for i in range(M)]

    dp = [0 for i in range(N+1)]
    dp[0] = 1
    dp[1] = 1

    for i in A:
        dp[i] = False

    for i in range(2, N+1):
        if dp[i] == False:
            continue
        # If position i is not forbidden, we can place 0 or 1
        # But we cannot have "11", so:
        # - If we place 0 at position i, we can come from any valid sequence of length i-1
        # - If we place 1 at position i, the previous must be 0, so we can only come from sequences ending with 0 at position i-1
        # However, our dp[i] represents total valid sequences up to position i
        # Let's redefine: dp[i] = number of valid sequences for first i positions
        # But the current dp setup has dp[0]=1 (empty), dp[1]=1 (only "0" allowed? Wait, but "1" should be allowed unless forbidden)
        
        # Actually, looking at initialization: dp[0]=1, dp[1]=1 suggests only one option for first position
        # But position 1 can be 0 or 1 unless forbidden. So dp[1] should be 2 if not forbidden, 1 if forbidden.
        # The current code sets dp[1]=1 initially, then sets dp[i]=False for forbidden positions.
        # This suggests the dp recurrence needs to account for the constraint.
        
        # Let's reinterpret: dp[i] = number of valid sequences of length i
        # Base: dp[0] = 1 (empty sequence)
        # For i=1: if position 1 is forbidden, dp[1]=0; else dp[1]=1? But "1" should be allowed unless forbidden.
        # Wait, the problem says "must not have a 1 at any of the specified forbidden positions"
        # So for position 1, if it's not forbidden, we can have "0" or "1" -> 2 options.
        # But the code sets dp[1]=1 initially, which is suspicious.
        
        # Re-examining: The code sets dp[0]=1, dp[1]=1, then sets dp[i]=False for each forbidden position.
        # This suggests the dp recurrence is meant to be:
        # dp[i] = dp[i-1] + dp[i-2] (like Fibonacci), because:
        # - If position i is 0, then sequences of length i-1 can be any valid sequence: dp[i-1]
        # - If position i is 1, then position i-1 must be 0, so sequences of length i-2 followed by "01": dp[i-2]
        # So total dp[i] = dp[i-1] + dp[i-2]
        # But we need to handle forbidden positions: if position i is forbidden, dp[i] = 0 (or False)
        # However, the current code sets dp[i] = False for forbidden positions, but then the recurrence would need to skip those.
        
        # The issue: the code sets dp[i] = False for forbidden positions, but then the recurrence should not use those.
        # So the recurrence should be:
        # if dp[i] is False (forbidden), skip or set to 0
        # else: dp[i] = dp[i-1] + dp[i-2]
        
        # But wait: if position i is forbidden, we cannot have 1 at position i, but we can have 0.
        # So dp[i] should not be 0 if forbidden; rather, the constraint is:
        # - If position i is forbidden, then the i-th bit must be 0.
        # - So the recurrence becomes:
        #   if position i is forbidden: dp[i] = dp[i-1] (only 0 can be placed, so same as sequences of length i-1)
        #   else: dp[i] = dp[i-1] + dp[i-2] (0 or 1, but 1 requires previous is 0)
        
        # However, the current code sets dp[i] = False for forbidden positions, which is confusing.
        # Let's look at the initialization: dp[0]=1, dp[1]=1.
        # For i=1: if position 1 is not forbidden, dp[1] should be 2 (0 or 1), but it's set to 1.
        # This suggests the dp definition might be different.
        
        # Alternative interpretation: dp[i] = number of valid sequences of length i where the i-th bit is 0.
        # But then we'd need another array for sequences ending with 1.
        
        # Given the context and common problems, this is likely a Fibonacci-like DP where:
        # dp[i] = number of valid sequences of length i with no

        #print(dp)
    print(dp[-1] % mod)


#####################################################ライブラリ集ここから

def YesNo(s):
    if s:
        print("Yes")
    else:
        print("No")


def fprint(s):
    for i in s:
        print(i)

def split_print_space(s):
    print(" ".join([str(i) for i in s]))


def split_print_enter(s):
    print("\n".join([str(i) for i in s]))


def koenai_saidai_x_index(sorted_list, n):
    l = 0
    r = len(sorted_list)
    if len(sorted_list) == 0:
        return False
    if sorted_list[0] > n:
        return False

    while r - l > 1:
        x = (l + r) // 2
        if sorted_list[x] == n:
            return x
        elif sorted_list[x] > n:
            r = x
        else:
            l = x
    return l


def searchsorted(sorted_list, n, side):
    if side not in ["right", "left"]:
        raise Exception("sideはrightかleftで指定してください")

    l = 0
    r = len(sorted_list)

    if n > sorted_list[-1]:
        # print(sorted_list)
        return len(sorted_list)
    if n < sorted_list[0]:
        return 0

    while r - l > 1:
        x = (l + r) // 2
        if sorted_list[x] > n:
            r = x
        elif sorted_list[x] < n:
            l = x
        else:
            if side == "left":
                r = x
            elif side == "right":
                l = x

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
    ret = []
    for i in range(2, int(n ** 0.5) + 1):
        while n % i == 0:
            n //= i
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
    ret = 1
    for i in range(n - r + 1, n + 1):
        ret *= i
        ret = ret % mod

    bunbo = 1
    for i in range(1, r + 1):
        bunbo *= i
        bunbo = bunbo % mod

    ret = (ret * inv(bunbo, mod)) % mod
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
