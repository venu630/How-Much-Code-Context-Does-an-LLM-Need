        while True:
            if j == len(intervals):
                break
            r, l, a = intervals[j]
            if r > i:
                break
            assert r == i
            asum += a
            st.operate_range(l, r, a)
            j += 1
