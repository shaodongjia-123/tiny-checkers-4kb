import json,os,urllib.request as uq
S=[[-1]*4 for _ in range(32)]
MP=[];KP=[]
for q in range(32):
 r,f=q>>2,((q&3)<<1)|(q>>2&1)
 v=r*5+(f in(3,4))*3+(r==0)*5-(f in(0,7))*2
 MP.append(v);KP.append(14-abs(2*r-7)-abs(2*f-7))
 for d,(dr,df) in enumerate([(1,-1),(1,1),(-1,-1),(-1,1)]):
  r1,f1=r+dr,f+df
  if 0<=r1<8 and 0<=f1<8:S[q][d]=r1*4+(f1>>1)
DF={(0,0):(0,1),(1,0):(2,3)}
def bits(m):
 while m:
  l=m&-m;yield l.bit_length()-1;m^=l
def gen(b,w,k,sd):
 us,tm=(b,w)if sd==0 else(w,b);oc=us|tm;cp=[]
 for q in bits(us):
  kg=(k>>q)&1;jp(sd,q,q,kg,DF.get((sd,kg),(0,1,2,3)),oc,tm,0,cp)
 if cp:return cp
 mv=[];cr=7 if sd==0 else 0
 for q in bits(us):
  kg=(k>>q)&1
  for d in DF.get((sd,kg),(0,1,2,3)):
   t=S[q][d]
   if t>=0 and not(oc>>t)&1:mv.append((q,t,0,1 if not kg and(t>>2)==cr else 0))
 return mv
def jp(sd,st,q,kg,ds,oc,tm,tk,out):
 ny=0
 for d in ds:
  md=S[q][d]
  if md<0:continue
  ln=S[md][d]
  if ln<0 or(oc>>ln)&1 or not(tm>>md)&1:continue
  ny=1;t=tk|(1<<md)
  if not kg and(ln>>2)==(7 if sd==0 else 0):out.append((st,ln,t,1))
  else:jp(sd,st,ln,kg,ds,oc&~(1<<md),tm&~(1<<md),t,out)
 if not ny and tk:out.append((st,q,tk,0))
def ap(b,w,k,sd,mv):
 s,e,cp,cr=mv;us,tm=(b,w)if sd==0 else(w,b);kg=(k>>s)&1
 us=us&~(1<<s)|1<<e
 if cp:tm&=~cp;k&=~cp
 k&=~(1<<s)
 if kg or cr:k|=1<<e
 return(us,tm,k,cp>0)if sd==0 else(tm,us,k,cp>0)
KV=175
def pv(m,k,sg):
 s=t=0
 for o in bits(m):
  q=31-o if sg<0 else o
  if(k>>o)&1:s+=KV+KP[q];t+=KV
  else:s+=100+MP[q];t+=100
 return s,t
I=10**9
NB=18000;ND=0;TT={};KL={};HH={}
class AB(Exception):pass
def sr(b,w,k,sd,nc,dp,al,be,pl):
 global ND
 ND+=1
 if ND>NB:raise AB
 if nc>=40:return 0
 mv=gen(b,w,k,sd)
 if not mv:return -100000+pl
 ic=mv[0][2]>0
 if dp<=0 and not ic:
  s1,t1=pv(b,k,1);s2,t2=pv(w,k,-1);e=s1-s2+(t1-t2)*(24-b.bit_count()-w.bit_count())//96
  return e if sd==0 else -e
 key=(b,w,k,sd,nc);en=TT.get(key);tm=None
 if en:
  ed,ef,es,tm=en
  if ed>=dp:
   if ef==1:al=max(al,es)
   if ef==2:be=min(be,es)
   if ef==0 or al>=be:return es
 def ok(m2):return 10**7 if m2==tm else 1000+100*m2[2].bit_count()+200*(m2[2]&k).bit_count()if ic else 500 if KL.get(pl)and m2 in KL[pl]else HH.get((sd,m2[0],m2[1]),0)
 mv.sort(key=ok,reverse=True)
 bs=-I;bmv=mv[0];a=al;ft=1
 for m2 in mv:
  nb,nw,nk,cp=ap(b,w,k,sd,m2);nd=max(dp-1,0);nn=0 if cp else nc+1
  if ft:
   v=-sr(nb,nw,nk,1-sd,nn,nd,-be,-a,pl+1);ft=0
  else:
   v=-sr(nb,nw,nk,1-sd,nn,nd,-a-1,-a,pl+1)
   if a<v<be:v=-sr(nb,nw,nk,1-sd,nn,nd,-be,-a,pl+1)
  if v>bs:bs=v;bmv=m2
  if v>a:a=v
  if a>=be:
   if not ic:
    kl=KL.setdefault(pl,[])
    if m2 not in kl:kl[:0]=[m2];del kl[2:]
    hk=(sd,m2[0],m2[1]);HH[hk]=HH.get(hk,0)+dp*dp
   break
 TT[key]=(dp,0 if al<bs<be else 1 if bs>=be else 2,bs,bmv)
 return bs
def bm(b,w,k,sd,nc):
 global ND
 if len(TT)>300000:TT.clear()
 mv=gen(b,w,k,sd)
 if len(mv)==1:return mv[0]
 bs=mv[0];ND=0;dp=1
 try:
  while dp<=40:
   cur=None;cvv=-I;a=-I
   for m2 in mv:
    nb,nw,nk,cp=ap(b,w,k,sd,m2)
    v=-sr(nb,nw,nk,1-sd,0 if cp else nc+1,dp-1,-I,-a if a>-I else I,1)
    if v>cvv:cvv=v;cur=m2
    if v>a:a=v
   if cur:bs=cur
   mv.remove(bs);mv[:0]=[bs];dp+=1
 except AB:pass
 return bs
def ps(p):
 x=p.split();b=w=k=0
 for i,c in enumerate(x[0]):
  if c in"bB":b|=1<<i
  if c in"wW":w|=1<<i
  if c in"BW":k|=1<<i
 return b,w,k,0 if x[1]=="b" else 1,int(x[2])
def ch(p,lg):
 b,w,k,sd,nc=ps(p);s,e,cp,cr=bm(b,w,k,sd,nc)
 for cand in lg:
  pts=[(ord(cand[i+1])-49)*4+(ord(cand[i])-97)//2 for i in range(0,len(cand),2)]
  if pts[0]!=s or pts[-1]!=e:continue
  cm=0
  for a,c in zip(pts,pts[1:]):
   if abs((c>>2)-(a>>2))==2:cm|=1<<[x for x in S[a]if x>=0 and x in S[c]][0]
  if cm==cp:return cand
 return lg[0]
U=os.environ["MAKEFUN_ENV_URL"]
def post(p,bo):return json.load(uq.urlopen(uq.Request(U+p,data=json.dumps(bo).encode(),headers={"content-type":"application/json"})))
while 1:
 g=post("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  g=post("/move",{"game":g["game"],"move":ch(g["position"],g["legal_moves"])})
