"""
http://judge.u-aizu.ac.jp/onlinejudge/description.jsp?id=ALDS1_11_B
"""
import itertools
import time
import logging

    import requests
        
      
      
      
      
    for i in range(n):
           
        Ss.append(S)
    return (n, Ss)

      input()
      
    for i in range(n):
           input()
        Ss.append(S)
    return (n, Ss)

    for i in range(n):
          
          
          
          
        for j in range(1, 1+n):
            if j in adjs: row.append(1)
            else: row.append(0)
        logging.info(" ".join(map(str, row)))

          
          
          
           
           
          

        logging.debug(    )
        if not self.is_visited():
              
            logging.debug(         )
            logging.info(       )
            
            logging.debug(      )
        return ts

        if self.adjs_all_visited() and not self.adjs_all_stamped():
              
            logging.info(       )
             
        return ts

        logging.debug (          )
        return (not self.d == 0)

              
        logging.debug(   )
        logging.debug(   )
          
        logging.debug(   )
        return completed

                
        logging.debug(         )
        logging.debug(   )
          
        logging.debug(   )
        return completed

        return zip([v.id for v in self.adjs], [v.f for v in self.adjs])




      
    for v in V:
          
          
          
             
          
    for id, vertices in vertex.items():
               
    return sorted(list(vertex.values()), key=lambda v: v.id)


ANSWER={}
    logging.info(           )
    if not v.is_visited():
          

    if len(v.adjs) == 0 or (v.adjs_all_visited()):
          
        logging.warn(       )
            
         
        stack.pop()
    else:
        logging.info(           )

    for next_v in v.adjs:
        if not next_v.is_visited():
            stack.append(next_v)
            break

    return ts

      
      
      
    [MASK]


if __name__ == '__main__':
    logging.getLogger().setLevel(logging.ERROR)
      
    if mode == "test":
           
        show_matrix(n, Ss)
        logging.getLogger().setLevel(logging.INFO)
    else:
           

      
    logging.debug(vertex)
    dfs_all(vertex)
    from collections import OrderedDict
    for id, d, f in OrderedDict(sorted(ANSWER.items())).values():
        print("%s %s %s" % (id, d, f))
