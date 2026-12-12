import glob,bisect
f,=glob.glob('/input/*')
w=open(f'/output{f[6:-2]}out','w')
for s in[*open(f)][2::2]:
 d=[]
 for x in s.split():i=bisect.bisect(d,x:=int(x));d[i:i+1]=x+1,
 print(len(d),file=w)