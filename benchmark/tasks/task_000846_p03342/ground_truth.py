while(True):
    if(right == n-1):
        break
    #
    right+=1
    xor ^= a[right]
    total += a[right]
    while(total!=xor):
        xor ^= a[left]
        total -= a[left]
        left+=1
    ans += right - left + 1
