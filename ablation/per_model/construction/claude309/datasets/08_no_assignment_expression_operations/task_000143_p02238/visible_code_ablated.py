#-*- coding: utf-8 -*-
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
            if j in adjs: row.append(1)
            else: row.append(0)
        logging.info(" ".join(map(str, row)))

class Verticies:
    def __init__(self, id, value, degree, adjs:list):
          
          
          
           # timesamp
           # timesamp
          

    def visit(self, ts):
        logging.debug(    )
        if not self.is_visited():
              
            logging.debug(         )
            logging.info(       )
            
            logging.debug(      )
        return ts

    def all_visit(self, ts):
        if self.adjs_all_visited() and not self.adjs_all_stamped():
              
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
          
          
          
             
          
    # switch from string to Instance
    for id, vertices in vertex.items():
               
    # sort by young id ascendence
    return sorted(list(vertex.values()), key=lambda v: v.id)


ANSWER={}
def dfs(v: Verticies, ts, stack:list):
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
    # ts = v.visit(ts)
    # ts = v.all_visit(ts)

    return ts

def dfs_all(vertex:list):
      
    #stack.append(vertex[0])
      
      
    [MASK]
        #time.sleep(1)


if __name__ == '__main__':
    logging.getLogger().setLevel(logging.ERROR)
    #mode = "test"
      
    if mode == "test":
           
        show_matrix(n, Ss)
        logging.getLogger().setLevel(logging.INFO)
        #logging.getLogger().setLevel(logging.DEBUG)
    else:
           

      
    logging.debug(vertex)
    dfs_all(vertex)
    from collections import OrderedDict
    for id, d, f in OrderedDict(sorted(ANSWER.items())).values():
        print("%s %s %s" % (id, d, f))
    #dfs_all(vertex)