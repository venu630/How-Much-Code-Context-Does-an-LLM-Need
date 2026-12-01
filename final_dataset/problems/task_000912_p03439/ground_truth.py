        if lc == res:
            if (mid - ln - 1) % 2 == 0:
                rn = mid
                rc = res
            else:
                ln = mid
                lc = mid
        else:
            if (mid - ln - 1) % 2 == 1:
                rn = mid
                rc = res
            else:
                ln = mid
                lc = res
