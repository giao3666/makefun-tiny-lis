import glob,bisect as b
for f in glob.glob('/input/*.in'):
 w=open(f'/output/{f[7:-2]}out','w')
 for s in[*open(f)][2::2]:
  d=[]
  for x in map(int,s.split()):i=b.bisect_left(d,x);d[i:i+1]=[x]
  print(len(d),file=w)