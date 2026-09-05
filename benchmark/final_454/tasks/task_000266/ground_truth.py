    for b, c in BC:
        right = searchsorted(A, c, "left")-1 # right-1番目(right)まで置き換える
        right = min(right, b+left)
        if right == left:
            continue

        #print(A)
        #print(B)
        #print(left, right, c, b)

        diff = B[left]-B[right]+c*(right-left)
        #print(diff)
        #print(mmc)
        ans += diff
        left=right
