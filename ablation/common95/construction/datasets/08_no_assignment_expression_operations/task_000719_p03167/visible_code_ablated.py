#!/usr/bin/env python3
# vim: set fileencoding=utf-8

# pylint: disable=unused-import, invalid-name, missing-docstring, bad-continuation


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


def solve_matrix(values, h, w):
                
      
    for i in range(h):
        for j in range(w):
            if i + j != 0 and values[i][j] == ".":
                LOG.debug((i, j, values[i][j]))
                              
    LOG.debug("\n".join(map(str, dp)))
    return dp[h][w]


def solve(values, h, w):
        
      
    [MASK]
    LOG.debug((dp))
    return dp[w - 1]


def do_job():
    "Do the work"
    LOG.debug("Start working")
    # first line is number of test cases
        input()
      
    for _ in range(H):
        values.append(input())
    # result = solve_matrix(values, H, W)
        
    print(result)


def configure_log():
    "Configure the log output"
         
      
    handler.setFormatter(log_formatter)
    LOG.addHandler(handler)


LOG = None
# for interactive call: do not add multiple times the handler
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
            # uncachable -- for instance, passing a list as an argument.
            # Better to not cache than to blow up entirely.
            return self.func(*args)

    def __repr__(self):
        """Return the function's docstring."""
        return self.func.__doc__

    def __get__(self, obj, objtype):
        """Support instance methods."""
        return functools.partial(self.__call__, obj)