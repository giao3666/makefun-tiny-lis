import glob,bisect
f,=glob.glob('/input/*')
q=open(f'/output{f[6:-2]}out','w')
for s in[*open(f)][2::2]:
 a=[]
 for x in s.split():i=bisect.bisect(a,x:=int(x));a[i:i+1]=x+1,
 print(len(a),file=q)