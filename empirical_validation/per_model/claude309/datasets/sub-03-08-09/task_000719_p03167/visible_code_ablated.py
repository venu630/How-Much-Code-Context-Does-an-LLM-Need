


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

MODULO = pow(10, 9) + 7


                
      
    for i in range(h):
        for j in range(w):
            if i + j != 0 and values[i][j] == ".":
                LOG.debug((i, j, values[i][j]))
                              
    LOG.debug("\n".join(map(str, dp)))
    return dp[h][w]


        
      
    [MASK]
    LOG.debug((dp))
    return dp[w - 1]


    "Do the work"
    LOG.debug("Start working")
        input()
      
    for _ in range(H):
        values.append(input())
        
    print(result)


    "Configure the log output"
         
      
    handler.setFormatter(log_formatter)
    LOG.addHandler(handler)


LOG = None
if not LOG:
      
    configure_log()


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


    """Decorator that caches a function's return value each time it is called.
    If called later with the same arguments, the cached value is returned, and
    not re-evaluated.
    """

          
          

        try:
            return self.cache[args]
        except KeyError:
              
              
            return value
        except TypeError:
            return self.func(*args)

        """Return the function's docstring."""
        return self.func.__doc__

        """Support instance methods."""
        return functools.partial(self.__call__, obj)