    for _ in range(t):
        # n = int(input)
        n, k = map(int, input().split())
        nums = list(map(int, input().split()))

        prod = 1
        for i in range(k):
            prod *= nums[i]
        
        prev = prod
        start = 0
        for ind in range(k, n):
            new = (prev * nums[ind] * modInverse(nums[start], MOD))%MOD

            if new > prev:
                print("Yes")
            else:
                print("No")
            start += 1
            prev = new
