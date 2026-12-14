# Tiny maze shortest path: BFS from S, fewest bytes.
# Reads T mazes (R C then R rows) from stdin or
# /input files, prints steps S->E or -1 per maze.
# Revision: one queue, distance dict, no imports
# beyond sys so the compressed repo stays tiny.
import sys,os,glob
def solve(g):
 s=e=None
 for i,r in enumerate(g):
  for j,c in enumerate(r):
   if c=='S':s=(i,j)
   if c=='E':e=(i,j)
 d={s:0};q=[s]
 for x,y in q:
  if(x,y)==e:return d[e]
  for a,b in((1,0),(-1,0),(0,1),(0,-1)):
   n=(x+a,y+b)
   if n not in d and 0<=n[0]<len(g) and 0<=n[1]<len(g[0]) and g[n[0]][n[1]]!='#':
    d[n]=d[x,y]+1;q.append(n)
 return-1
def run(t):
 w=t.split();i=1;o=[]
 for _ in range(int(w[0])):
  r=int(w[i]);i+=2;o.append(str(solve(w[i:i+r])));i+=r
 return'\n'.join(o)
inp=sorted(glob.glob(os.environ.get('MAKEFUN_INPUT_DIR','/input')+'/*.in'))
out=os.environ.get('MAKEFUN_OUTPUT_DIR','/output')
if inp:
 os.makedirs(out,exist_ok=True)
 for f in inp:
  n=os.path.basename(f)[:-3]
  open(out+'/'+n+'.out','w').write(run(open(f).read())+'\n')
else:print(run(sys.stdin.read()))
