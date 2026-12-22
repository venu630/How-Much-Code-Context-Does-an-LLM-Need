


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


             
                  
    for i, (v, p) in enumerate(s_values, start=1):
        [MASK]
    return max(dp[i][nb - i] for i in range(nb + 1))


    "Do the work"
    LOG.debug("Start working")
      input()
       input()
       
    print(result)


    "Formats and print result"
    if result is None:
          
    print("Case #{}: {}".format(testcase + 1, result))


    "Configure the log output"
      
               
    
    if log_file:
          
    else:
          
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