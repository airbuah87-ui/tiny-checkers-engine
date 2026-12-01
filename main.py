import json,os,urllib.request as R
E=os.environ.get("MAKEFUN_ENV_URL")or exit("no env")
M=100000
V=150
DS=((1,-1),(1,1),(-1,-1),(-1,1))
A=[-1]*128
for x in range(128):
 s=x>>2;d=x&3;r=s>>2;f=(s&3)*2+(r&1);u,v=DS[d]
 a,b=r+u,f+v;A[x]=a*4+(b>>1)if 0<=a<8 and 0<=b<8 else-1
C=((0,1),(2,3),(0,1,2,3))
D=(0xF0000000,15)
F=[ord(c)-97 for c in"`ieiaaa`bffcehhdgkkhlookpqqqaaa`"]
H=[ord(c)-97 for c in"[ad^agd^agjdgmjddjmgdjga^dga^da["]
def P(a,b,c,k):return a|(b<<5)|(c<<10)|(k<<42)
def g(b,w,k,s):
 u=b if s==0 else w;t=w if s==0 else b;o=b|w;m=[];x=u
 while x:
  l=x&-x;z=l.bit_length()-1;x^=l;j(z,z,(k>>z)&1,o&~(1<<z),t,0,m,s)
 if m:return m
 x=u
 while x:
  l=x&-x;z=l.bit_length()-1;x^=l;y=(k>>z)&1
  for d in C[2 if y else s]:
   t=A[z*4+d]
   if t>=0 and not(o>>t)&1:m.append(P(z,t,0,(D[s]>>t)&1))
 return m
def j(s,a,k,o,t,c,m,e):
 y=0
 for d in C[2 if k else e]:
  n=A[s*4+d];l=A[n*4+d]if n>=0 else-1
  if l<0 or(o>>l)&1:continue
  if not(t>>n)&1:continue
  y=1;v=c|(1<<n)
  if not k and(D[e]>>l)&1:m.append(P(a,l,v,1))
  else:j(l,a,k,o&~(1<<n),t&~(1<<n),v,m,e)
 if not y and c:m.append(P(a,s,c,0))
def v(b,w,k,s):
 a=0;c=0
 for x,q in((b,1),(w,-1)):
  while x:
   l=x&-x;z=l.bit_length()-1;x^=l;u=z if q>0 else 31-z
   if(k>>z)&1:a+=q*V;c+=q*H[u]
   else:a+=q*100;c+=q*F[u]
 n=(b|w).bit_count();d=a+c+a*(24-n)//72
 return d if s==0 else-d
def y(m):
 f=m&31;t=(m>>5)&31;c=(m>>10)&0xFFFFFFFF;k=m>>42;e=S[3];U.append((S[0],S[1],S[2],S[4]));h=(S[2]>>f)&1
 if e==0:S[1]&=~c;S[0]=S[0]&~(1<<f)|(1<<t)
 else:S[0]&=~c;S[1]=S[1]&~(1<<f)|(1<<t)
 S[2]=S[2]&~c&~(1<<f)|((1<<t)if h or k else 0);S[4]=0 if c else S[4]+1;S[3]^=1
def x():
 S[0],S[1],S[2],S[4]=U.pop();S[3]^=1
def Q(d,a,b,p):
 global n,o
 n+=1
 if L>0 and n>=L:o=1;return 0
 if S[4]>=40:return 0
 m=g(S[0],S[1],S[2],S[3])
 if not m:return-M+p
 if Z+p>=400:return 0
 c=(m[0]>>10)!=0
 if d<=0 and not c:return v(S[0],S[1],S[2],S[3])
 if d<0:d=0
 e=S[0]|S[1]<<32|S[2]<<64|S[3]<<96
 t=T.get(e);u=t[3] if t else-1
 if t and t[0]>=d:
  q=t[1]
  if t[2]==1 or(t[2]==2 and q>=b)or(t[2]==3 and q<=a):return q
 z=[]
 for i in m:
  if i==u:q=1<<28
  elif i>>10:
   c=(i>>10)&0xFFFFFFFF;q=(1<<24)+c.bit_count()*100+(c&S[2]).bit_count()*300+(i>>42)*50
  elif i>>42:q=1<<20
  else:
   l=I[p];q=(1<<18)if i==l[0]else(1<<18)-1 if i==l[1]else J[S[3]*1024+(i&31)*32+((i>>5)&31)]
  z.append((-q,i))
 z.sort()
 a0=a;w=-M-1;h=z[0][1]
 for _,i in z:
  y(i);q=-Q(d-1,-b,-a,p+1);x()
  if o:return 0
  if q>w:w=q;h=i
  if q>a:a=q
  if a>=b:
   if not(i>>10)and not(i>>42):
    l=I[p]
    if l[0]!=i:l[1]=l[0];l[0]=i
    J[S[3]*1024+(i&31)*32+((i>>5)&31)]+=d*d+1
   break
 T[e]=(d,w,3 if w<=a0 else 2 if w>=b else 1,h)
 return w
def t(b,w,k,s,z,p,legal):
 global S,U,Z,L,n,o,T,I,J
 Z=p
 if len(legal)==1:return legal[0]
 r=[]
 for u in legal:
  v=[(ord(u[i+1])-49)*4+((ord(u[i])-97)>>1)for i in range(0,len(u),2)];c=0
  for a,e in zip(v,v[1:]):
   if abs((a>>2)-(e>>2))==2:
    f,h=a>>2,(a&3)*2+((a>>2)&1);l,q=e>>2,(e&3)*2+((e>>2)&1);c|=1<<((f+l)//2*4+(((h+q)//2)>>1))
  a=v[0];e=v[-1];r.append((P(a,e,c,(D[s]>>e)&1),u))
 T={};I=[[0,0]for _ in range(400)];J=[0]*2048;S=[b,w,k,s,z];U=[]
 d=[i for i,_ in r];h=d[0]
 for g in range(1,17):
  L=0 if g==1 else 6500;n=0;o=0;a=-M-1;w=[]
  for i in d:
   y(i);q=-Q(g-1,-M-1,-a,1);x()
   if o:break
   w.append((q,i))
   if q>a:a=q
  if o:break
  w.sort(key=lambda e:-e[0]);d=[i for _,i in w];h=d[0]
  if w[0][0]>=M-128:break
 return[u for i,u in r if i==h][0]
def w(p,b):
 try:return json.load(R.urlopen(R.Request(E+p,data=json.dumps(b).encode(),headers={"content-type":"application/json"})))
 except R.HTTPError as e:exit(e)
while True:
 G=w("/game",{})
 if G["status"]=="done":break
 while G["status"]=="your_move":
  z=G["position"].split();b=c=k=0
  for i,e in enumerate(z[0]):
   if e in'bB':b|=1<<i
   elif e in'wW':c|=1<<i
   if e.isupper():k|=1<<i
  h=t(b,c,k,0 if z[1]=='b' else 1,int(z[2]),G["plies"],G["legal_moves"])
  G=w("/move",{"game":G["game"],"move":h})
 print(G['game'],G['outcome'],G['reason'])
print("done",G.get('wins'),G.get('draws'),G.get('losses'))
