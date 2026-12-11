import glob,bisect as b
f,=glob.glob('/input/*')
w=open(f'/output{f[6:-2]}out','w')
for s in[*open(f)][2::2]:
 d=[]
 for x in s.split():i=b.bisect_left(d,x:=int(x));d[i:i+1]=x,
 print(len(d),file=w)