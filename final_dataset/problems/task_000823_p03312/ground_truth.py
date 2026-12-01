    if p == 1:
        l_max = bit.sum(p)
        l_min = l_sum-l_max
    elif p == i+1:
        l_min = bit.sum(p-1)
        l_max = l_sum-l_min
    else:
        max1 = bit.sum(p)
        min1 = l_sum-max1
        max2 = min1+A[p-1]
        min2 = max1-A[p-1]
        if max1-min1 < max2-min2:
            l_max = max1
            l_min = min1
        else:
            l_max = max2
            l_min = min2
