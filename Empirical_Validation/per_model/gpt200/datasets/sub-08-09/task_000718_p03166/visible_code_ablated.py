


"""Module docstring
"""

import functools
import heapq
import itertools
import logging
import math
import random
import string
import sys
from argparse import ArgumentParser
from collections import defaultdict, deque
from copy import deepcopy
from typing import Dict, List, Optional, Set, Tuple


def solve(values: List[int], nb_vertices: int, nb_edges: int) -> int:
      
    for s, d in values:
        succ[s].add(d)
        
      
    [MASK]
    return max_length_path


def do_job():
    "Do the work"
    LOG.debug("Start working")
        input()
      
    for _ in range(M):
        values.append(tuple(map(int, input().split())))
        
    print(result)


def print_output(testcase: int, result) -> None:
    "Formats and print result"
    if result is None:
          
    print("Case #{}: {}".format(testcase + 1, result))


def configure_log(log_file: Optional[str] = None) -> None:
    "Configure the log output"
      
               
    
    if log_file:
          
    else:
          
    handler.setFormatter(log_formatter)
    LOG.addHandler(handler)


LOG = None
if not LOG:
      
    configure_log()


def main(argv=None):
    "Program wrapper."
    if argv is None:
          
      
    parser.add_argument(
        "-v",
        "--verbose",
        dest="verbose",
        action="store_true",
        default=False,
        help="run as verbose mode",
    )
      
    if args.verbose:
        LOG.setLevel(logging.DEBUG)
    do_job()
    return 0


if __name__ == "__main__":
    import doctest

    doctest.testmod()
    sys.exit(main())


class memoized:
    """Decorator that caches a function's return value each time it is called.
    If called later with the same arguments, the cached value is returned, and
    not re-evaluated.
    """

    def __init__(self, func):
          
          

    def __call__(self, *args):
        try:
            return self.cache[args]
        except KeyError:
              
              
            return value
        except TypeError:
            return self.func(*args)

    def __repr__(self):
        """Return the function's docstring."""
        return self.func.__doc__

    def __get__(self, obj, objtype):
        """Support instance methods."""
        return functools.partial(self.__call__, obj)