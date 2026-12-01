import sys,os,runpy,collections
prog=os.path.abspath(sys.argv[1]); s,e=int(sys.argv[2]),int(sys.argv[3])
calls=collections.Counter(); lines=collections.Counter(); hit=set(); linenos=collections.Counter()
def loc(frame,event,arg):
    if event=='line' and frame.f_code.co_filename==prog:
        lines[frame.f_code.co_name]+=1; linenos[frame.f_lineno]+=1
        if s<=frame.f_lineno<=e: hit.add(frame.f_lineno)
    return loc
def glob_(frame,event,arg):
    if event=='call':
        if frame.f_code.co_filename==prog: calls[frame.f_code.co_name]+=1
        return loc
    return None
sys.argv=[prog]; sys.settrace(glob_)
try: runpy.run_path(prog, run_name='__main__')
except BaseException as ex: sys.stderr.write('EXC %r\n'%ex)
sys.settrace(None)
sys.stderr.write('CALLS %s\n'%calls.most_common(15)); sys.stderr.write('LINES %s\n'%lines.most_common(15)); sys.stderr.write('HIT %s\n'%sorted(hit)); sys.stderr.write('LINENOS %s\n'%sorted(linenos)[:80])
