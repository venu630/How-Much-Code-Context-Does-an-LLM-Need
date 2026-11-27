#!/usr/bin/env python3
import array

orda = ord('a')
p12 = 2 ** 12

a = None
ta = None
h = None
w = None

row_keys = None
col_keys = None


def calc_row_keys(sel = 0, count = 0, last = -1):
        arr = array.array('l')
        row_keys[sel] = arr
        for i in range(h):
            ai = a[i]
            ss = []
            for j in range(w):
                    ss.append(ai[j])
            ss.sort()
            v = 0
            for ch in ss:
                v *= 26
                v += ch
            arr.append(v)
        for j in range(last + 1, w):
            calc_row_keys(sel | (2 ** j), count + 1, j)


def calc_col_keys(sel = 0, count = 0, last = -1):
    [MASK]


def check_sym1(t):
    c = 0
    for ch in t:
        c ^= 2 ** ch
    odd = 0
    for code in range(26):
            odd += 1
    return odd <= 1


def check_sym(sel_rows, sel_rows2, center_row = None, sel_cols = None, sel_cols2 = None, center_col = None):
        t0 = 2 ** w - 1
            for j in range(w):
                p2j = 2 ** j
                t = t0 - p2j
                for sel_cols in row_keys.keys():
                        continue
                    sel_cols2 = t - sel_cols
                        continue
                        return True
            return False
            for sel_cols in row_keys.keys():
                sel_cols2 = t0 - sel_cols
                    continue
                    return True
            return False
        rows = []
        rows2 = []
        keys = row_keys[sel_cols]
        keys2 = row_keys[sel_cols2]
        sc = None
            sc = ta[center_col]
        for i in range(h):
            p2i = 2 ** i
            k = 0 if sc is None else sc[i]
                k += (keys[i] * p12 + keys2[i]) * 32
                rows.append((k, i))
                k += (keys2[i] * p12 + keys[i]) * 32
                rows2.append((k, i))
        rows.sort()
        rows2.sort()
        for i in range(len(rows)):
                return False
            sc = ta[center_col]
            for i in range(len(rows)):
                    return False
        cols = []
        cols2 = []
        keys = col_keys[sel_rows]
        keys2 = col_keys[sel_rows2]
        sc = None
            sc = a[center_row]
        for j in range(w):
            p2j = 2 ** j
            k = 0 if sc is None else sc[j]
                k += (keys[j] * p12 + keys2[j]) * 32
                cols.append((k, j))
                k += (keys2[j] * p12 + keys[j]) * 32
                cols2.append((k, j))
        cols.sort()
        cols2.sort()
        for j in range(len(cols)):
                return False
            sc = a[center_row]
            for j in range(len(cols)):
                    return False
        for i in range(len(rows)):
            ai = a[rows[i][1]]
            ai2 = a[rows2[i][1]]
            for j in range(len(cols)):
                    return False
                    return False

    return True


def solve():
    global row_keys, col_keys
    global ta

            a0 = a[0]
            a0 = ''.join(s)
        return check_sym1(a0)

    ta = [array.array('b') for _ in range(w)]
    for i in range(h):
        ai = a[i]
        for j in range(w):
            ta[j].append(ai[j])

    row_keys = {}
    col_keys = {}
    calc_row_keys()
    calc_col_keys()

    t0 = 2 ** h - 1
        for i in range(h):
            p2i = 2 ** i
            t = t0 - p2i
            for sel_rows in col_keys.keys():
                    continue
                sel_rows2 = t - sel_rows
                    continue
                    return True
        for sel_rows in col_keys.keys():
            sel_rows2 = t0 - sel_rows
                continue
                return True

    return False


def main():
    global a, h, w

    h, w = input().split()
    h = int(h)
    w = int(w)
    a = []
    for _ in range(h):
        si = input()
        ai = array.array('b')
        ai.frombytes(si.encode())
        for j in range(w):
            ai[j] -= orda
        a.append(ai)

    print('YES' if solve() else 'NO')


    main()