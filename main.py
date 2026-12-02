import json,os,sys,urllib.request
U=os.environ["MAKEFUN_ENV_URL"]
E=8
F=11
C=250000
I=100000
W=10000
R={1:(2,3),2:(0,1,2,3),3:(0,1),4:(0,1,2,3)}
S=[[-1]*4 for _ in range(32)]
J=[[-1]*4 for _ in range(32)]
for s in range(32):
 r=s//4;f=(s%4)*2+(r&1)
 for d,(df,dr) in enumerate(((-1,-1),(1,-1),(-1,1),(1,1))):
  r1,f1=r+dr,f+df
  if 0<=r1<8 and 0<=f1<8:
   S[s][d]=r1*4+(f1-(r1&1))//2
   r2,f2=r+2*dr,f+2*df
   if 0<=r2<8 and 0<=f2<8:J[s][d]=r2*4+(f2-(r2&1))//2
M=[-1,8,4,8,0,0,0,-1,1,5,5,2,4,7,7,3,6,10,10,7,11,14,14,10,15,16,16,16,0,0,0,-1]
K=[-6,0,3,-3,0,6,3,-3,0,6,9,3,6,12,9,3,3,9,12,6,3,9,6,0,-3,3,6,0,-3,3,0,-6]
T={}
N=0
class B(Exception):pass
def a(b,s,p,t,o,v):
 f=False
 for d in R[p]:
  m=S[s][d];j=J[s][d]
  if m>=0 and j>=0 and b[j]==0 and b[m] and (b[m]-1)//2!=v:
   f=True;n=b[:];n[s]=0;n[m]=0;q=p
   if p==1 and j>=28:q=2
   elif p==3 and j<4:q=4
   n[j]=q
   if q!=p:o.append((t+(j,),n))
   else:a(n,j,q,t+(j,),o,v)
 if not f and len(t)>1:o.append((t,b))
def g(b,v,z=False):
 o=[]
 for s,p in enumerate(b):
  if p and (p-1)//2==v:a(b,s,p,(s,),o,v)
 if o or z:return o
 for s,p in enumerate(b):
  if p and (p-1)//2==v:
   for d in R[p]:
    t=S[s][d]
    if t>=0 and b[t]==0:
     n=b[:];n[s]=0;q=p
     if p==1 and t>=28:q=2
     elif p==3 and t<4:q=4
     n[t]=q;o.append(((s,t),n))
 return o
def e(b):
 m=p=n=0
 for i,q in enumerate(b):
  if q==1:m+=100;p+=M[i];n+=1
  elif q==2:m+=130;p+=K[i];n+=1
  elif q==3:m-=100;p-=M[31-i];n+=1
  elif q==4:m-=130;p-=K[31-i];n+=1
 return m+p+m*(24-n)//96
def q(b,v,a,y,l):
 global N;N+=1
 if N>C:raise B
 t=e(b) if v==0 else -e(b)
 if t>=y:return y
 if t>a:a=t
 c=g(b,v,True)
 if not c:
  for s,p in enumerate(b):
   if p and (p-1)//2==v:
    for d in R[p]:
     t=S[s][d]
     if t>=0 and b[t]==0:return a
  return -W+l
 for _,n in c:
  w=-q(n,1-v,-y,-a,l+1)
  if w>=y:return y
  if w>a:a=w
 return a
def n(b,v,d,a,y,l):
 global N;N+=1
 if N>C:raise B
 k=(bytes(b),v);z=T.get(k)
 if z and z[0]>=d:
  s=z[2]
  if s>9872:s-=l
  elif s<-9872:s+=l
  if z[1]==0:return s
  if z[1]==1 and s>=y:return s
  if z[1]==-1 and s<=a:return s
 if d==0:return q(b,v,a,y,l)
 m=g(b,v)
 if not m:return -W+l
 if z and z[3]:
  for j,(t,_) in enumerate(m):
   if t==z[3]:m.insert(0,m.pop(j));break
 o=a;f=None
 for t,x in m:
  w=-n(x,1-v,d-1,-y,-a,l+1)
  if w>a:
   a=w;f=t
   if a>=y:break
 u=0 if o<a<y else (1 if a>=y else -1)
 s=a
 if s>9872:s+=l
 elif s<-9872:s-=l
 T[k]=(d,u,s,f)
 return a
def p(o):
 m={".":0,"b":1,"B":2,"w":3,"W":4}
 return [m[c] for c in o.split()[0]]
def i(x):
 f=ord(x[0])-97;r=int(x[1])-1
 return r*4+(f-(r&1))//2
def y(b,m):
 q=[i(m[j:j+2]) for j in range(0,len(m),2)]
 n=b[:];o=n[q[0]];n[q[0]]=0
 for x,c in zip(q,q[1:]):
  ra,fa=x//4,(x%4)*2+(x//4&1);rc,fc=c//4,(c%4)*2+(c//4&1)
  rm,fm=(ra+rc)//2,(fa+fc)//2
  n[rm*4+(fm-(rm&1))//2]=0
 t=q[-1]
 if o==1 and t>=28:o=2
 elif o==3 and t<4:o=4
 n[t]=o
 return n
def c(b,v,l):
 global N
 z=sum(1 for q in b if q)
 d=F if z<=8 else E
 f=l[0]
 for k in range(2,d+1):
  N=0
  try:
   u,w=None,-I
   for m in l:
    x=y(b,m)
    v2=-n(x,1-v,k-1,-I,I,1)
    if v2>w:w, u=v2,m
   f=u
  except B:break
 return f
def P(t,d):
 r=urllib.request.Request(U+t,data=json.dumps(d).encode(),headers={"content-type":"application/json"})
 try:
  with urllib.request.urlopen(r) as z:return json.load(z)
 except urllib.error.HTTPError as x:sys.exit(f"{t}: HTTP {x.code} {x.read().decode(errors='replace')}")
if __name__=="__main__":
 while True:
  G=P("/game",{})
  if G["status"]=="done":break
  while G["status"]=="your_move":
   b=p(G["position"]);v=0 if G["position"].split()[1]=="b" else 1
   G=P("/move",{"game":G["game"],"move":c(b,v,G["legal_moves"])})
  print(f"game {G['game']}: {G['outcome']} by {G['reason']}",file=sys.stderr)
 print(f"done: {G.get('wins')} won, {G.get('draws')} drawn, {G.get('losses')} lost",file=sys.stderr)
