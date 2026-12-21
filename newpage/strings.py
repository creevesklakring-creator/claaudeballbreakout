"""STRING STEAL: every team starts with the same strings tied to the rim. Run through a string = it is yours. 0 strings = out."""
import sys,math,numpy as np
from kit import *
sys.path.insert(0,REPO);from teams import NFL
import json,os,io
CFG=json.load(open(os.environ['CFG'])) if os.environ.get('CFG') else None
if CFG:
    T=list(CFG['balls']);C={t:v[1] for t,v in CFG['balls'].items()}
else:
    T='bal buf cin cle den hou ind jax kc lac lv mia ne nyj pit ten'.split()
    C={'bal':'#7B5CFF','buf':'#2F7BFF','cin':'#FF7A1F','cle':'#A8622E','den':'#FF9A3D','hou':'#E0334C','ind':'#7FB2FF','jax':'#12C2B0','kc':'#FF2F45','lac':'#38C6FF','lv':'#C9D0D8','mia':'#1FE0C8','ne':'#8898C8','nyj':'#2FBF71','pit':'#FFD21F','ten':'#5AA0FF'}
N=16;PEG=112;R0=455;CX,CY=540,930;SUB=2;MAXT=160;SPEED=10.5
RD=int(7.5*FPS);FIN=int(13*FPS)
ANG=np.arange(PEG)*2*math.pi/PEG-math.pi/2;P=np.stack([np.cos(ANG),np.sin(ANG)],1)*R0
def sim(seed,maxt=MAXT):
    g=np.random.default_rng(seed);ordr=g.permutation(N);own=np.repeat(ordr,PEG//N);ca=np.empty(N)
    for k,i in enumerate(ordr):ca[i]=ANG[k*7+3]
    al=np.ones(N,bool);p=np.stack([np.cos(ca),np.sin(ca)],1)*(R0-95);th=ca+math.pi+g.uniform(-1.1,1.1,N);SP=SPEED/SUB
    v=np.stack([np.cos(th),np.sin(th)],1)*SP;F=[];ev=[]
    last=np.full(PEG,-99);f=0;touch=np.zeros((PEG,N),bool);dead=25+RD
    while f<maxt*FPS:
        if f>25:
          na=al.sum();r=(36 if na>8 else 46 if na>4 else 58 if na>2 else 74)
          for _ in range(SUB):
            p=p+v*al[:,None];d=np.hypot(p[:,0],p[:,1])
            for i in np.where(al&(d>R0-r-6))[0]:
                n=p[i]/d[i];u=v[i]@n
                if u>0:v[i]-=2*u*n;ev.append((f,'w',i))
                p[i]=n*(R0-r-6)
            I=np.where(al)[0]
            for a in range(len(I)):
                for b in range(a+1,len(I)):
                    i,j=I[a],I[b];q=p[j]-p[i];h=np.hypot(*q)
                    if h<2*r:
                        n=q/(h+1e-9);p[i]-=n*(2*r-h)/2;p[j]+=n*(2*r-h)/2;u=(v[j]-v[i])@n
                        if u<0:
                            v[i]+=u*n;v[j]-=u*n;ev.append((f,'c',i))
                            for z in(i,j):v[z]*=SP/(np.hypot(*v[z])+1e-9)
            A=p[own];B=P-A;L=(B**2).sum(1)
            # a steal = a ball running INTO a string (not already touching it). All steals resolve at once, nearest ball wins.
            W_=p[None]-A[:,None];t=np.clip((W_*B[:,None]).sum(2)/L[:,None],0,1);D=np.hypot(*np.moveaxis(W_-B[:,None]*t[...,None],2,0))
            D[:,~al]=1e9;D[np.arange(PEG),own]=1e9;now=D<r;new=now&~touch
            touch=now
            ks=np.where(new.any(1))[0]
            if len(ks):
                own=own.copy();old=own.copy()
                for k in ks:
                    j=int(np.argmin(np.where(new[k],D[k],1e9)));ev.append((f,'s',k,j,old[k]));own[k]=j;last[k]=f
                A=p[own];B=P-A;W_=p[None]-A[:,None];t=np.clip((W_*B[:,None]).sum(2)/(B**2).sum(1)[:,None],0,1)
                D=np.hypot(*np.moveaxis(W_-B[:,None]*t[...,None],2,0));T2=D<r;touch[ks]=T2[ks]   # strings that just moved start fresh
          if f>=dead:
            cnt=np.bincount(own,minlength=N);m=cnt[al].min();lo=np.where(al&(cnt==m))[0]
            if len(lo)<al.sum():          # everyone tied for fewest is out; if ALL are tied, play on
                al=al.copy();al[lo]=False;own=own.copy()
                for i in lo:ev.append((f,'x',i))
                if al.any():
                    for k in np.where(~al[own])[0]:own[k]=int(np.argmin(np.where(al,np.hypot(*(p-P[k]).T),1e9)));last[k]=f
                ev.append((f,'b',0));dead=f+(FIN if al.sum()==2 else RD)
        else:r=34
        F.append((p.copy(),own.copy(),al.copy(),r,last.copy(),dead));f+=1
        if al.sum()==1:return F,ev,int(np.where(al)[0][0])
    return None
def svg(t):
    import cairosvg
    x=open(REPO+f'library/logos/simple/{t}.svg').read().replace('<path','<path fill="'+CFG['balls'][t][2]+'"')
    return img(io.BytesIO(cairosvg.svg2png(bytestring=x.encode(),output_width=300)),200)
LG=[svg(t) if CFG else img(REPO+f'library/nfl/logos/{t}.png',200) for t in T]
def nm(i):return CFG['balls'][T[i]][0] if CFG else NFL[T[i]][0]
TITLE=CFG['title'] if CFG else 'WHICH AFC TEAM STEALS THEM ALL?';WT='WINS!' if CFG else 'WIN!';K=[rgb(C[t]) for t in T]
INT=0;OUT=5*FPS
def draw(F,f,win):
    p,own,al,r,last,dead=F[min(f,len(F)-1)];sf,c=new();c.set_source_rgb(.03,.035,.06);c.paint();done=f>=len(F)
    text(c,W/2,225,TITLE,62,(1,.83,.2),maxw=880)
    text(c,W/2,290,'Run through a string to steal it. Fewest at the buzzer = out.',34,(.88,.93,1),maxw=880)
    n=al.sum();
    if done:text(c,W/2,390,nm(win)+' '+WT,92,K[win],stroke=8,maxw=880)
    else:
        sec=(dead-f)/FPS;tie=sec<=0;cn=np.bincount(own,minlength=N);mn=cn[al].min();lo=np.where(al&(cn==mn))[0]
        text(c,120,385,'TIED!' if tie else 'OUT IN',40,(.75,.8,.9),al='l')
        if not tie:text(c,275,385,str(math.ceil(sec)),92,(1,.35,.35) if sec<3.01 else (1,1,1),al='l')
        if len(lo)<n:text(c,590,385,f'IN DANGER: {len(lo)}',42,(1,.35,.35))
        text(c,960,385,f'{n} LEFT',50,al='r')
    c.arc(CX,CY,R0+16,0,7);c.set_source_rgb(.055,.065,.11);c.fill()
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    for k in range(PEG):
        i=own[k];h=max(0,1-(f-last[k])/9);x,y=P[k]+(CX,CY);bx,by=p[i]+(CX,CY)
        for w,a in((9,.16),(2.6+4*h,.95)):
            c.set_line_width(w);c.set_source_rgba(*[q+(1-q)*h*.8 for q in K[i]],a);c.move_to(x,y)
            if h>0:   # plucked string wobble
                nx,ny=-(by-y),(bx-x);m=14*h*math.sin((f-last[k])*2.4)/(math.hypot(nx,ny)+1);c.curve_to(x+(bx-x)/3+nx*m,y+(by-y)/3+ny*m,x+2*(bx-x)/3+nx*m,y+2*(by-y)/3+ny*m,bx,by)
            else:c.line_to(bx,by)
            c.stroke()
        c.set_source_rgb(*K[i]);c.arc(x,y,7,0,7);c.fill()
    for i in np.where(al)[0]:
        x,y=p[i]+(CX,CY);c.set_source_rgba(*K[i],.25);c.arc(x,y,r+9,0,7);c.fill();c.set_source_rgb(*((rgb(CFG['balls'][T[i]][3])) if CFG else (.96,.97,1)));c.arc(x,y,r,0,7);c.fill_preserve();c.set_source_rgb(*K[i]);c.set_line_width(6);c.stroke();put(c,LG[i],x,y,r*(1.15 if CFG else 1.5))
        if not done and dead-f<3*FPS and i in lo and (f//5)%2==0:c.set_source_rgb(1,.2,.2);c.set_line_width(9);c.arc(x,y,r+10,0,7);c.stroke()
    cnt=np.bincount(own,minlength=N);o=np.argsort(-cnt)[:3];x=170
    for z,i in enumerate(o):
        if cnt[i]:
            if CFG:c.set_source_rgb(*rgb(CFG['balls'][T[i]][3]));c.arc(190+z*265,1480,42,0,7);c.fill()
            put(c,LG[i],190+z*265,1480,56 if CFG else 76);text(c,245+z*265,1480,str(cnt[i]),58,K[i],al='l')
    return sf
def main(out,seed,st=None):
    F,ev,win=sim(seed);tot=len(F)+OUT;print(seed,T[win],tot/FPS)
    if st:
        for f in st:draw(F,f,win).write_to_png(f's{f}.png')
        return
    v=Vid(out);sn=[]
    for e in ev:
        t=e[0]/FPS
        if e[1]=='s':sn.append((t,f'n{int((math.sin(ANG[e[2]])*-.5+.5)*15)}',.16))
        if e[1]=='w':sn.append((t,'tock',.12))
        if e[1]=='c':sn.append((t,'pop',.2))
        if e[1]=='x':sn+=[(t,'boom',.5),(t,'slap',.4)]
    sn+=[(len(F)/FPS,'good',1),(len(F)/FPS,'big',.9)]
    for b in sorted({q[5] for q in F}):
        for q in(3,2,1):sn.append(((b-q*FPS)/FPS,'tock',1.2))
    for f in range(tot):v.add(draw(F,f,win))
    v.close(sn)
if sys.argv[1]=='find':
    a,b=map(int,sys.argv[2:])
    for s in range(a,b):
        r=sim(s)
        if not r:print(s,'tie');continue
        F,ev,w=r;lz=int([e for e in ev if e[1]=='x'][-1][2]);d=np.array([(q[1]==w).sum()-(q[1]==lz).sum() for q in F if q[2].sum()==2])
        print(s,T[w],T[lz],round(len(F)/FPS+5),'left',list(dict.fromkeys(int(q[2].sum()) for q in F)),'margin',d[-1],'2s before',d[-60],'leadchg',int((np.diff(np.sign(d[d!=0]))!=0).sum()),flush=True)
elif sys.argv[1]=='still':main('x',int(sys.argv[2]),list(map(int,sys.argv[3:])))
else:main(sys.argv[1],int(sys.argv[2]))
