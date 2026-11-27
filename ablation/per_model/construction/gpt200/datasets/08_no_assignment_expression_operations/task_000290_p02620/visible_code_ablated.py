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
        
      
      
    # print([s[d*26+i] for d, i in enumerate(t)])
           
    [MASK]
    # print(t_score)
    return s_score - sum(t_score)


def main():
        read()
      
      
      
      
          
      
             

          
    for d, x in enumerate(t, start=1):
        t_days[x].append(d)
    for i in range(26):
        t_days[i].append()
    # print(t_days)

         
    # print(v)
      
    for d, q in dq:
          
          
          
            
          
          
           
           
        # print(bq, bqi, q, qi)

        # 削除することで増える分
              
              
              
                  
        # 追加することで減る分
              
              
              
                  

        # print((bqp * c[bq] // 2))
        # print((qp * c[q] // 2))
                    

        # print(days_bq, days_q)
        insort_left(days_q, d)
        del(days_bq[bqi])
        # print(days_bq, days_q)
          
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