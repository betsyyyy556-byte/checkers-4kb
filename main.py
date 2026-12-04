import json,os
from urllib.request import Request,urlopen
R=[s//4 for s in range(32)]
F=[(s&3)*2+(s>>2&1) for s in range(32)]
S=[-1]*128;J=[-1]*128
for s in range(32):
 for d,(a,b) in enumerate(((1,-1),(1,1),(-1,-1),(-1,1))):
  r,c=R[s]+a,F[s]+b
  if 0<=r<8 and 0<=c<8:S[s*4+d]=r*4+(c-(r&1))//2
  r+=a;c+=b
  if 0<=r<8 and 0<=c<8:J[s*4+d]=r*4+(c-(r&1))//2
A=[0,0,2,4,7,11,16,0]
M=[0]*32;P=[0]*32
for s in range(32):
 r,f=R[s],F[s];v=A[r]
 if 2<=r<=5 and 2<=f<=5:v+=3
 if f in(0,7):v-=1
 if r==0:v+=8 if f in(2,6)else 4*(f==4)
 M[s]=v;P[s]=3*(min(f,7-f)+min(r,7-r))-6
T={};H=[0]*2048;L=[0]*256;N=Z=C=0;U=20000;D=14
class X(Exception):pass
def v(c,G):
 w=0
 while c:
  b=c&-c;s=b.bit_length()-1;c^=b;w+=130 if(G>>s)&1 else 100
 return w
def e(B,W,G):
 m=p=n=0
 b=B
 while b:
  x=b&-b;s=x.bit_length()-1;b^=x;n+=1
  if(G>>s)&1:m+=130;p+=P[s]
  else:m+=100;p+=M[s]
 b=W
 while b:
  x=b&-b;s=x.bit_length()-1;b^=x;n+=1;t=31-s
  if(G>>s)&1:m-=130;p-=P[t]
  else:m-=100;p-=M[t]
 return m+p+m*(24-n)//96
def f(u,c,h,t,o,d,k,w,z):
 a=0
 for i in d:
  n=S[u*4+i];l=J[u*4+i]
  if l<0 or(o>>l)&1:continue
  if n<0 or not(t>>n)&1:continue
  a=1;g=c|1<<n;h.append(l)
  if not k and(1<<l)&w:z.append((h[0],l,g,1,tuple(h)))
  else:f(l,g,h,t&~(1<<n),o&~(1<<n),d,k,w,z)
  h.pop()
 if not a and c:z.append((h[0],h[-1],c,0,tuple(h)))
def g(B,W,G,s):
 u=B if s==0 else W;t=W if s==0 else B;o=B|W;z=[];w=0xF0000000 if s==0 else 15;m=u
 while m:
  b=m&-m;q=b.bit_length()-1;m^=b;k=(G>>q)&1;d=(0,1,2,3)if k else((0,1)if s==0 else(2,3));f(q,0,[q],t,o^1<<q,d,k,w,z)
 if z:z.sort(key=lambda y:-v(y[2],G));return z
 y=[];m=u
 while m:
  b=m&-m;q=b.bit_length()-1;m^=b;k=(G>>q)&1;d=(0,1,2,3)if k else((0,1)if s==0 else(2,3))
  for i in d:
   t=S[q*4+i]
   if t>=0 and not(o>>t)&1:y.append((q,t,0,1 if not k and(1<<t)&w else 0,(q,t)))
 return y
def j(B,W,G,s,y):
 f,t,c,w,_=y;h=1<<f;j=1<<t
 if s==0:B=B^h|j;W&=~c
 else:W=W^h|j;B&=~c
 G&=~c
 if(G>>f)&1:G=G^h|j
 elif w:G|=j
 return B,W,G
def o(y,G,t,p,s):
 f,q,c,w,_=y
 if t and(f,q,c)==t:return 1000000
 if c:return 500000+v(c,G)*10+(50 if w else 0)
 if w:return 400000
 if L[p] and(f,q,c)==L[p]:return 300000
 return H[s*1024+f*32+q]
def h(B,W,G,s,d,a,b,q,p):
 global N
 N+=1
 if Z and N>=Z:raise X()
 if q>=40:return 0
 y=g(B,W,G,s)
 if not y:return -100000+p
 c=y[0][2]!=0
 if d<=0 and not c:
  x=e(B,W,G);return x if s==0 else-x
 k=B|W<<32|G<<64|s<<96|q<<97;n=T.get(k);t=None
 if n and n[0]>=d:
  r,l=n[1],n[2]
  if l==1:return r
  if l==2 and r>=b:return r
  if l==3 and r<=a:return r
  t=n[3]
 y.sort(key=lambda z:-o(z,G,t,p,s));a0=a;e2=-100001;w=y[0]
 for z in y:
  B2,W2,G2=j(B,W,G,s,z);nq=0 if z[2] else q+1;r=-h(B2,W2,G2,1-s,d-1,-b,-a,nq,p+1)
  if r>e2:e2=r;w=z
  if r>a:a=r
  if a>=b:
   if not z[2] and not z[3]:L[p]=(z[0],z[1],z[2]);H[s*1024+z[0]*32+z[1]]+=d*d+1
   break
 T[k]=(d,e2,3 if e2<=a0 else 2 if e2>=b else 1,(w[0],w[1],w[2]))
 return e2
def r(B,W,G,s,q):
 global N,Z,C
 y=g(B,W,G,s)
 if len(y)==1:return y[0]
 N=0;o=[(z,0)for z in y];b=y[0];c=0
 for d in range(1,D+1):
  Z=0 if d==1 else U if C<12000000 else 8000
  try:
   a=-100001
   for i,(z,_)in enumerate(o):
    B2,W2,G2=j(B,W,G,s,z);nq=0 if z[2] else q+1;r2=-h(B2,W2,G2,1-s,d-1,-100001,-a,nq,1);o[i]=(z,r2)
    if r2>a:a=r2
  except X:break
  o.sort(key=lambda z:-z[1]);b,c=o[0]
  if c>=100000-128:break
 C+=N;return b
def n(s):return"abcdefgh"[F[s]]+str(R[s]+1)
def main():
 u=os.environ.get("MAKEFUN_ENV_URL")
 if not u:raise SystemExit("MAKEFUN_ENV_URL is not set")
 def p(a,b):
  q=Request(u+a,data=json.dumps(b).encode(),headers={"content-type":"application/json"})
  try:
   with urlopen(q)as r:return json.load(r)
  except Exception as e:raise SystemExit(e)
 while 1:
  g=p("/game",{})
  if g["status"]=="done":break
  while g["status"]=="your_move":
   z=g["position"].split();B=W=G=0
   for i,h in enumerate(z[0]):
    if h=='b':B|=1<<i
    elif h=='B':B|=1<<i;G|=1<<i
    elif h=='w':W|=1<<i
    elif h=='W':W|=1<<i;G|=1<<i
   y=r(B,W,G,0 if z[1]=='b' else 1,int(z[2])if len(z)>2 else 0)
   g=p("/move",{"game":g["game"],"move":"".join(n(s)for s in y[4])})
main()
