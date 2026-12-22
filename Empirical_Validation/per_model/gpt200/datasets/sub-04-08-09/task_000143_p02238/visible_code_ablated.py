"""
http://judge.u-aizu.ac.jp/onlinejudge/description.jsp?id=ALDS1_11_B
"""
import itertools
import time
import logging

def input_from_txt(number=1):
    import requests
        
      
      
      
      
    for i in range(n):
           
        Ss.append(S)
    return (n, Ss)

def input_array():
      input()
      
    for i in range(n):
           input()
        Ss.append(S)
    return (n, Ss)

def show_matrix(n, Ss):
    for i in range(n):
          
          
          
          
        for j in range(1, 1+n):
            row.append(1)
            row.append(0)
        logging.info(" ".join(map(str, row)))

class Verticies:
    def __init__(self, id, value, degree, adjs:list):
          
          
          
           
           
          

    def visit(self, ts):
        logging.debug(    )
              
            logging.debug(         )
            logging.info(       )
            
            logging.debug(      )
        return ts

    def all_visit(self, ts):
              
            logging.info(       )
             
        return ts

    def is_visited(self):
        logging.debug (          )
        return (not self.d == 0)

    def adjs_all_visited(self):
              
        logging.debug(   )
        logging.debug(   )
          
        logging.debug(   )
        return completed

    def adjs_all_stamped(self):
                
        logging.debug(         )
        logging.debug(   )
          
        logging.debug(   )
        return completed

    def get_adjs_info(self):
        return zip([v.id for v in self.adjs], [v.f for v in self.adjs])




def instanciate_vertex(V:list):
      
    for v in V:
          
          
          
             
          
    for id, vertices in vertex.items():
               
    return sorted(list(vertex.values()), key=lambda v: v.id)


ANSWER={}
def dfs(v: Verticies, ts, stack:list):
    logging.info(           )
          

          
        logging.warn(       )
            
         
        stack.pop()
        logging.info(           )

    for next_v in v.adjs:
            stack.append(next_v)
            break

    return ts

def dfs_all(vertex:list):
      
      
      
    [MASK]


    logging.getLogger().setLevel(logging.ERROR)
      
           
        show_matrix(n, Ss)
        logging.getLogger().setLevel(logging.INFO)
           

      
    logging.debug(vertex)
    dfs_all(vertex)
    from collections import OrderedDict
    for id, d, f in OrderedDict(sorted(ANSWER.items())).values():
        print("%s %s %s" % (id, d, f))
