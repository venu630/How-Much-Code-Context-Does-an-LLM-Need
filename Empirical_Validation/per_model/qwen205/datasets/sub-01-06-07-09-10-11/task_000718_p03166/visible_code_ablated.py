"""Module docstring
"""
def solve(values: List[int], nb_vertices: int, nb_edges: int) -> int:
    succ=defaultdict(set)
    for s, d in values:
        succ[s].add(d)
    dp= [True]*nb_vertices
    max_length_path=0
    [MASK]
     
def do_job():
    "Do the work"
    LOG.debug("Start working")
    N,M=map(int,.split())
    values= []
    for _ in range(M):
        values.append(tuple(map(int,.split())))
    result=solve(values,N,M)
    
def print_output(testcase: int, result) -> None:
    "Formats and print result"
    if result is None:
        result="IMPOSSIBLE"
    
def configure_log(log_file: Optional[str] = None) -> None:
    "Configure the log output"
    log_formatter=logging.Formatter(
        "%(asctime)s - %(filename)s:%(lineno)d - ""%(levelname)s - %(message)s"
    )
    if log_file:
        handler=logging.FileHandler(filename=log_file)
    else:
        handler=logging.StreamHandler(sys.stdout)
    handler.setFormatter(log_formatter)
    LOG.addHandler(handler)
LOG = None
if not LOG:
    LOG=logging.getLogger("template")
    configure_log()
def main(argv=None):
    "Program wrapper."
    if argv is None:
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
    if args.verbose:
        LOG.setLevel(logging.DEBUG)
    do_job()
     
if __name__ == "__main__":
    doctest.testmod()
    sys.exit(main())
class memoized:
    """Decorator that caches a function's return value each time it is called.
    If called later with the same arguments, the cached value is returned, and
    not re-evaluated.
    """
    def __init__(self, func):
        self.func=func
        self.cache= {}
    def __call__(self, *args):
        try:
             
        except KeyError:
            value=self.func(*args)
            self.cache[args]=value
             
        except TypeError:
             
    def __repr__(self):
        """Return the function's docstring."""
         
    def __get__(self, obj, objtype):
        """Support instance methods."""
         