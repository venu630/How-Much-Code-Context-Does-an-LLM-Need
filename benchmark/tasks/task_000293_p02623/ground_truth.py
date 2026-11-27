    while i < len(cost_a) or j < len(cost_b):
        tmp = []
        if i == len(cost_a) or cost_b[j] < cost_a[i]:
            if c < B[j]:
                break
            c -= B[j]
            j += 1
        elif j == len(cost_b) or cost_a[i] < cost_b[j]:
            if c < A[i]:
                break
            c -= A[i]
            i += 1
        else:
            print('????', i, j)
        num += 1
