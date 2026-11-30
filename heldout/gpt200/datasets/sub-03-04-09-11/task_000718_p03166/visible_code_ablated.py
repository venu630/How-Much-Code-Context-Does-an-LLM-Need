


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


    succ=defaultdict(set)
    for s, d in values:
        succ[s].add(d)
    dp= [True]*nb_vertices
    max_length_path=0
    [MASK]
    return max_length_path


    "Do the work"
    LOG.debug("Start working")
    N,M=map(int,input().split())
    values= []
    for _ in range(M):
        values.append(tuple(map(int,input().split())))
    result=solve(values,N,M)
    print(result)


    "Formats and print result"
        result="IMPOSSIBLE"
    print("Case #{}: {}".format(testcase + 1, result))


    "Configure the log output"
    log_formatter=logging.Formatter(
        "%(asctime)s - %(filename)s:%(lineno)d - ""%(levelname)s - %(message)s"
    )
        handler=logging.FileHandler(filename=log_file)
        handler=logging.StreamHandler(sys.stdout)
    handler.setFormatter(log_formatter)
    LOG.addHandler(handler)


LOG = None
    LOG=logging.getLogger("template")
    configure_log()


    "Program wrapper."
        argv=sys.argv[1:]
    parser=ArgumentParser()
    parser.add_argument(
        "-v",
        "--verbose",
        dest="verbose",
        action="store_true",
        default=False,
        help="run as verbose mode",
    )
    args=parser.parse_args(argv)
        LOG.setLevel(logging.DEBUG)
    do_job()
    return 0


    import doctest

    doctest.testmod()
    sys.exit(main())


    """Decorator that caches a function's return value each time it is called.
    If called later with the same arguments, the cached value is returned, and
    not re-evaluated.
    """

        self.func=func
        self.cache= {}

        try:
            return self.cache[args]
        except KeyError:
            value=self.func(*args)
            self.cache[args]=value
            return value
        except TypeError:
            return self.func(*args)

        """Return the function's docstring."""
        return self.func.__doc__

        """Support instance methods."""
        return functools.partial(self.__call__,obj)