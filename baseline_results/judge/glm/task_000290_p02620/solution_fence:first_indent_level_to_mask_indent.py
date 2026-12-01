import sys
read = sys.stdin.buffer.read
readline = sys.stdin.buffer.readline
readlines = sys.stdin.buffer.readlines

from bisect import bisect
from bisect import bisect_right
from bisect import bisect_left
from bisect import insort
from bisect import insort_right
from bisect import insort_left 

def scores(c, s, t, t_days):
    last = [0] * 26
    D = len(t)
    t_score = []
    # print([s[d*26+i] for d, i in enumerate(t)])
    s_score = sum([s[d*26+i] for d, i in enumerate(t)])
        # last = 0
        # score = 0
        # for d in t_days[bq] + [D+1]:
        #     delta = d - last - 1
        #     # print(i, d, delta)
        #     score += delta * (delta + 1)
        #     last = d
        # # print(i, score)
        # score = score * c[bq] // 2
        # last = 0
        # score2 = 0
        # for d in t_days[q] + [D+1]:
        #     delta = d - last - 1
        #     # print(i, d, delta)
        #     score2 += delta * (delta + 1)
        #     last = d
        # # print(i, score)
        # score2 = score2 * c[q] // 2
        # v = v - score + score2
    # print(t_score)
    return s_score - sum(t_score)


def main():
    D, *cs = map(int, read().split())
    c = cs[:26]
    se = 26+26*D
    s = cs[26:se]
    te = se+D
    t = [x-1 for x in cs[se:te]]
    M = cs[te]
    dq = [(d, q-1) for d, q in zip(cs[te+1::2], cs[te+2::2])]

    t_days = [[0] for i in range(26)]
    for d, x in enumerate(t, start=1):
        t_days[x].append(d)
    for i in range(26):
        t_days[i].append(D+1)
    # print(t_days)

    v = scores(c, s, t, t_days)
    # print(v)
    ans = []
    for d, q in dq:
        dd = d-1
        bq = t[dd]
        t[dd] = q
        v += s[dd*26+q] - s[dd*26+bq]
        days_q = t_days[q]
        days_bq = t_days[bq]
        qi = bisect_left(days_q, d)
        bqi = bisect_left(days_bq, d)
        # print(bq, bqi, q, qi)

        # 削除することで増える分
        da = days_bq[bqi+1] - days_bq[bqi-1] - 1
        db1 = days_bq[bqi+1] - days_bq[bqi] - 1
        db2 = days_bq[bqi] - days_bq[bqi-1] - 1
        bqp = da * (da + 1) - (db1*(db1+1) + db2*(db2+1))
        # 追加することで減る分
        db = days_q[qi] - days_q[qi-1] - 1
        da1 = days_q[qi] - d - 1
        da2 = d - days_q[qi-1] - 1
        qp = db * (db + 1) - (da1*(da1+1) + da2*(da2+1))

        # print((bqp * c[bq] // 2))
        # print((qp * c[q] // 2))
        delta = (qp * c[q] // 2) - (bqp * c[bq] // 2)

        # print(days_bq, days_q)
        insort_left(days_q, d)
        del(days_bq[bqi])
        # print(days_bq, days_q)
        v += delta
        # print(v, delta)
        ans.append(v)
        # t_days[bq].remove(bq)

        # qの不満度が減る分



        # last = 0
        # score = 0
        # for d in t_days[q] + [D+1]:
        #     delta = d - last - 1
        #     # print(i, d, delta)
        #     score += delta * (delta + 1)
        #     last = d
        # # print(i, score)
        # score = score * c[q] // 2


    print(*ans, sep='\n')

if __name__ == '__main__':
    main()
