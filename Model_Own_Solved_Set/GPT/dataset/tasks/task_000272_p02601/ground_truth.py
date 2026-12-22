    for _ in range(t):
        # n = int(input)
        r, g, b = map(int, input().split())
        k = int(input())
        #nums = list(map(int, input().split()))
        while g <= r and k:
            g <<= 1
            k -= 1
        while b <= g and k:
            b <<= 1
            k -= 1
        
        if k == 0 and (b<=r or g<=r or b<=g):
            print('No')
        else:
            print('Yes')
