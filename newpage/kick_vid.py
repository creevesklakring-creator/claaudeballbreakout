import sys,pickle,os,math,numpy as np,cairo
import kick_sim as K;from kit import *
LV=(20,30,40,50,60,70);SEED=int(os.environ.get('SEED',2))
f=f'v_log{SEED}.pkl'
if not os.path.exists(f):pickle.dump(K.train(SEED,LV,maxg=60),open(f,'wb'))
L=pickle.load(open(f,'rb'));N=len(L)
YD=.9144
# pick which real attempts to show
show=[]
l20=[q for q in L if q['d']==20];fg=next(q['att'] for q in l20 if q['good'])
early=l20[:fg-1]
def pick(c,n):
    r=[q['att'] for q in early if c(q)];return r[:n]
show=[1]+pick(lambda q:not q['hit'],1)+pick(lambda q:q['x']<-1.5,1)+pick(lambda q:q['down'] and q['hit'],2)+pick(lambda q:q['blocked'],1)
show=sorted(set(show));
nm=[q['att'] for q in early if q['att']>max(show) and q['x']>6][-1:];show+=nm+[fg]
for d in LV[1:]:
    q=[z for z in L if z['d']==d];b=[z['att'] for z in q if not z['good']];g=[z['att'] for z in q if z['good']]
    k={30:0,40:1,50:1,60:2,70:3}[d]
    dk=[z['att'] for z in q if z['doink'] and not z['good']]
    s=(dk[:1]+[x for x in b if x not in dk])[:k]
    # makes shown must come after the misses shown
    m=max(s) if s else 0;gg=[x for x in g if x>m]
    show+=sorted(s)+(gg[:1] if d<70 else [])
last=[z['att'] for z in L if z['good'] and z['d']==70][-1]
show=sorted(set(show+[last]))
R={}
for a in show:
    q=L[a-1];r=K.sim(np.array([q['g']]),q['d'],rec=True);assert bool(r['good'][0])==q['good'],a;R[a]=r
clip=[]   # (att, list of sim times, reason)
for a in show:
    q=L[a-1];r=R[a];F=r['F'];n=len(F);th=r['thit'][0] if q['hit'] else .75
    slow=.30 if a!=last else .2
    ts=[0]*(10 if a not in(1,last) else 24);t=0.
    D=q['d']*YD
    bx=np.array([z[0][0] for z in F]);by=np.array([z[0][1] for z in F])
    if q['good']:tend=np.argmax(bx>D)/60+.55
    elif not q['hit']:tend=1.5
    else:
        v=np.abs(np.diff(bx))*60;st=[i for i in range(int(th*60)+20,n-1) if v[i]<1.2];tend=min((st[0]/60 if st else 6),th+(2.3 if q['x']<8 else 3.6))
        cr=np.argmax(bx>D)
        if cr>0:tend=min(tend,cr/60+.7)
        if q['blocked']:tend=min(tend,th+1.5)
    while t<tend:
        ts.append(t);sp=slow if t<th+.07 else (1.0 if a!=last else .8)
        if a>fg and a!=last and t>th+.07 and not q['blocked']:sp=1.25
        t+=sp/FPS
    ts+=[tend]*(9 if not q['good'] else 16)
    clip.append((a,ts,th))
FF=9;OUT=int(4.5*FPS)
tot=sum(len(c[1])+FF for c in clip)+OUT
print('N',N,'first good',fg,'show',show,'sec',tot/FPS)
carry=np.array([max(0,min(q['carry']/YD,q['d']+4)) if q['hit'] else 0 for q in L])
stars=np.random.default_rng(1).random((420,3))
AY0,AY1=440,1150;GY=1050
def scene(c,q,r,t,cam,th,lab):
    F=r['F'];i=min(len(F)-1,int(t*60));u=min(1,t*60-i) if i<len(F)-1 else 0;A=F[i];Bn=F[min(i+1,len(F)-1)]
    B=A[0]*(1-u)+Bn[0]*u;phi=A[1]*(1-u)+Bn[1]*u;a=A[2]*(1-u)+Bn[2]*u;b=A[3]*(1-u)+Bn[3]*u;hit=A[4]
    D=q['d']*YD
    sc_t=np.clip(560/(max(B[1],0)+2.7),24,205) if hit and t>th+.05 else 205
    if q['x']<0 and hit:sc_t=np.clip(sc_t,90,205)
    cx_t=B[0]+(1.2 if sc_t<150 else .0) if hit and t>th+.03 else -.1
    if hit and B[0]>D-14:cx_t=min(max(cx_t,D-5),D+1.5);sc_t=min(sc_t,48)
    if cam is None:cam=[cx_t,sc_t]
    cam[0]+=(cx_t-cam[0])*(.28 if hit else 1);cam[1]*=(sc_t/cam[1])**.13
    s=cam[1];X=lambda x:520+(x-cam[0])*s;Y=lambda y:GY-y*s
    c.save();c.rectangle(0,AY0,W,AY1-AY0);c.clip()
    g=cairo.LinearGradient(0,AY0,0,GY);g.add_color_stop_rgb(0,.03,.05,.12);g.add_color_stop_rgb(1,.10,.17,.32);c.set_source(g);c.paint()
    for sx,sy,m in stars:   # crowd lights, slow parallax
        x=(sx*1500-cam[0]*9)%1500-200;c.set_source_rgba(.75,.85,1,.10+.25*m);c.rectangle(x,GY-200-sy*170,5,5);c.fill()
    c.set_source_rgb(.09,.13,.22);c.rectangle(0,GY-200,W,34);c.fill();c.set_source_rgb(.06,.09,.16);c.rectangle(0,GY-166,W,170);c.fill()
    c.set_source_rgb(.13,.42,.20);c.rectangle(0,GY,W,200);c.fill()
    y0=int((cam[0]-560/s)/YD//5*5)-5
    for yd in range(y0,y0+int(1200/s/YD)+15,5):
        x=X(yd*YD);
        if (yd//5)%2==0:c.set_source_rgb(.15,.47,.23);c.rectangle(x,GY,5*YD*s,200);c.fill()
        c.set_source_rgba(1,1,1,.7);c.rectangle(x-2,GY,4,100);c.fill()
    for yd in range(y0-y0%10,y0+int(1200/s/YD)+15,10):
        if yd>0:text(c,X(yd*YD),GY+62,str(yd),34,stroke=4)
    # defenders' hands
    wx=X(7*YD)
    if -100<wx<W+100:
        for dx in(-.0,):
            c.set_line_cap(cairo.LINE_CAP_ROUND);c.set_source_rgb(.85,.22,.25);c.set_line_width(max(5,.2*s))
            c.move_to(wx,Y(.95));c.line_to(wx,Y(1.75));c.stroke();c.set_line_width(max(4,.12*s))
            for k in(-.13,.13):
                c.move_to(wx+k*s,Y(.05));c.line_to(wx,Y(.95));c.stroke();c.move_to(wx,Y(1.7));c.line_to(wx+k*s*.8,Y(2.85));c.stroke()
            c.arc(wx,Y(2.0),max(5,.15*s),0,7);c.fill()
    # posts
    gx=X(D);c.set_source_rgb(1,.83,.15);c.set_line_width(max(7,.12*s));c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.move_to(gx+1.6*s,Y(0));c.line_to(gx+1.6*s,Y(2.2));c.curve_to(gx+1.6*s,Y(3.05),gx+1*s,Y(3.05),gx,Y(3.05));c.line_to(gx,Y(13));c.stroke()
    # tee
    c.set_source_rgb(1,.5,.1);tw=max(3,.05*s)
    if X(0)>-50:c.move_to(X(-.11),Y(0));c.line_to(X(.11),Y(0));c.line_to(X(.03),Y(.13));c.line_to(X(-.03),Y(.13));c.close_path();c.fill()
    # kicker: same joints the physics uses
    px=float(r['px'][0]);hx=px+K.L*math.sin(phi);hy=K.L*math.cos(phi)+.03
    kx=hx+K.L1*math.sin(a);ky=hy-K.L1*math.cos(a);fx=kx+K.L2*math.sin(a+b);fy=ky-K.L2*math.cos(a+b);fy=max(fy,.05);ky=max(ky,.06)
    tl=phi*.75 if abs(phi)<1.2 else phi*.98;sx,sy=hx+.55*math.sin(tl),max(.12,hy+.55*math.cos(tl));hdx,hdy=sx+.24*math.sin(tl),max(.16,sy+.24*math.cos(tl))
    def limb(p,w,col):
        c.set_line_join(cairo.LINE_JOIN_ROUND);c.set_line_cap(cairo.LINE_CAP_ROUND);c.set_line_width(max(3,w*s));c.set_source_rgb(*col)
        c.move_to(X(p[0][0]),Y(p[0][1]))
        for z in p[1:]:c.line_to(X(z[0]),Y(z[1]))
        c.stroke()
    C1=(.20,.85,1);C2=(.10,.52,.68)
    arm=lambda sg:[(sx,sy),(sx+.28*math.sin(-a*.8*sg+.3),max(.05,sy-.28*math.cos(a*.8*sg))),(sx+.5*math.sin(-a*.9*sg+.7),max(.05,sy-.46*math.cos(a*.9*sg+.2)))]
    limb(arm(-1),.09,C2);limb([(px,.05),((px+hx)/2+.03,(.05+hy)/2),(hx,hy)],.13,C2);limb([(px-.03,.05),(px+.14,.05)],.09,(.9,.9,.95))
    limb([(hx,hy),(sx,sy)],.23,C1);limb([(hx,hy),(kx,ky),(fx,fy)],.13,C1);limb([(fx-.02,fy),(fx+.1*math.cos(a+b),fy+.1*math.sin(a+b))],.1,(1,1,1));limb(arm(1),.09,C1)
    c.set_source_rgb(*C1);c.arc(X(hdx),Y(hdy),max(5,.17*s),0,7);c.fill();c.set_source_rgb(.02,.06,.12);c.arc(X(hdx+.07),Y(hdy+.02),max(2,.055*s),0,7);c.fill()
    # trail + ball
    for j in range(max(0,i-34),i,2):
        if F[j][4]:c.set_source_rgba(1,.75,.3,.5*(1-(i-j)/36));c.arc(X(F[j][0][0]),Y(F[j][0][1]),max(3,.06*s),0,7);c.fill()
    br=max(15,.16*s);c.save();c.translate(X(B[0]),Y(B[1]));c.rotate(math.pi/2+(t-th)*13*(1 if B[0]>0 else -1)*(1 if hit else 0));c.scale(br*1.05,br*.68);c.arc(0,0,1,0,7);c.restore();c.set_source_rgb(.60,.30,.12);c.fill_preserve();c.set_source_rgb(1,1,1);c.set_line_width(2.5);c.stroke()
    if lab:
        tx,col=lab;text(c,520,AY0+95,tx,92,col,stroke=8)
    c.restore();return cam
def ui(c,att,d,upto):
    c.set_source_rgb(.035,.045,.075);c.rectangle(0,0,W,AY0);c.fill();c.rectangle(0,AY1,W,H-AY1);c.fill()
    text(c,W/2,225,'AI LEARNS TO KICK A FIELD GOAL',60,(1,.83,.2),maxw=880)
    text(c,W/2,288,'Over the hands. Over the bar. Nobody taught it how.',34,(.85,.9,1),maxw=860)
    text(c,110,375,f'TRY {att:,}',72,al='l');text(c,960,375,f'{d} YARDS',72,(.3,.9,1),al='r')
    x0,x1,y0,y1=130,930,1235,1465
    text(c,x0-20,1190,'YARDS PER TRY (STOPS AT THE POSTS)',30,(.75,.8,.9),al='l');
    for yd in(0,35,70):
        y=y1-(y1-y0)*yd/75;c.set_source_rgba(1,1,1,.16);c.rectangle(x0,y,x1-x0,2);c.fill();text(c,x0-14,y,str(yd),24,(.6,.66,.78),al='r')
    k=max(1,len(L))
    for j in range(upto):
        q=L[j];x=x0+(x1-x0)*(j+.5)/k;y=y1-(y1-y0)*carry[j]/75
        c.set_source_rgba(*((.25,.95,.45) if q['good'] else (.95,.36,.36)),.75);c.arc(x,y,4.5,0,7);c.fill()
    if upto:
        x=x0+(x1-x0)*(upto-.5)/k;c.set_source_rgba(1,1,1,.6);c.rectangle(x-1,y0-8,2,y1-y0+8);c.fill()
    mk=sum(q['good'] for q in L[:upto]);c.set_source_rgb(.25,.95,.45);c.arc(x0+10,1508,9,0,7);c.fill();text(c,x0+30,1508,f'GOOD  {mk}',30,al='l');c.set_source_rgb(.95,.36,.36);c.arc(x0+230,1508,9,0,7);c.fill();text(c,x0+250,1508,f'MISSED  {upto-mk}',30,al='l')
def label(q,t,th,r):
    D=q['d']*YD;F=r['F'];i=min(len(F)-1,int(t*60));bx=F[i][0][0]
    if q['good']:return('IT\'S GOOD!',(.3,1,.5)) if bx>D else None
    if not q['hit']:return('WHIFF',(1,.4,.4)) if t>.8 else None
    if q['blocked']:return('BLOCKED',(1,.4,.4)) if t>th+.25 and bx<7*YD and any(z[0][0]>7*YD-.4 for z in F[:i+1]) else None
    if q['doink'] and bx>D-.6:return('DOINK',(1,.4,.4))
    if t>th+1.1:return('WRONG WAY',(1,.4,.4)) if q['x']<-1 else ('NOPE',(1,.4,.4)) if q['x']<8 else ('SHORT',(1,.4,.4)) if (bx<D and F[i][0][1]<.6) or bx>D else None
def main(out,stills=None):
    v=Vid(out) if stills is None else None;snd=[];fr=0;prev=0
    for a,ts,th in clip:
        q=L[a-1];r=R[a];
        for j in range(FF):   # counter spins through the tries we skip
            n=int(prev+(a-1-prev)*(j+1)/FF)
            if v:
                sf,c=new();scene(c,q,r,0,None,th,None);ui(c,max(1,n) if j<FF-1 else a,q['d'],n);v.add(sf)
                if a-prev>1 and j%2==0:snd.append((fr/FPS,'tick',.35))
            fr+=1
        cam=None;pt=-1;lab0=None;hs=False;fell=False
        for t in ts:
            i=min(len(r['F'])-1,int(t*60));lab=label(q,t,th,r)
            if v or fr in stills:
                sf,c=new();cam=scene(c,q,r,t,cam,th,lab);ui(c,a,q['d'],a if lab else a-1)
                if v:v.add(sf)
                else:sf.write_to_png(f'k{fr}.png')
            else:cam=None
            if q['hit'] and t>=th and not hs:hs=True;snd+=[(fr/FPS,'thud',1),(fr/FPS,'whoosh',.5)]
            if r['F'][i][5] and not fell:fell=True;snd.append((fr/FPS,'oof',.7))
            if lab and not lab0:
                snd+= [(fr/FPS,'good',.9),(fr/FPS,'cheer',.7 if a!=last else 0),(fr/FPS,'big',1.1 if a==last else 0)] if q['good'] else [(fr/FPS,{'BLOCKED':'slap','DOINK':'doink'}.get(lab[0],'bad'),.8)]
            lab0=lab0 or lab;fr+=1
        prev=a
    qa,qb=L[0],L[last-1]
    for j in range(OUT):
        if v or fr in stills:
            sf,c=new();c.set_source_rgb(.035,.045,.075);c.paint();u=min(1,j/9)
            text(c,W/2,330,'IT TAUGHT ITSELF IN',56,(.85,.9,1));text(c,W/2,460,f'{last:,} TRIES',150*(.8+.2*u),(1,.83,.2),maxw=880)
            text(c,W/2,680,'TRY 1',48,(.95,.4,.4));text(c,W/2,760,f"{max(0,carry[0]):.0f} yards",84)
            text(c,W/2,920,f'TRY {last:,}',48,(.3,1,.5));text(c,W/2,1000,'70 yards, good',84)
            text(c,W/2,1230,'WHAT SHOULD IT LEARN NEXT?',56,(.3,.9,1),maxw=860)
            if v:v.add(sf)
            else:sf.write_to_png(f'k{fr}.png')
        fr+=1
    if v:v.close(snd)
if __name__=='__main__':
    if sys.argv[1]=='plan':print([(c[0],round(len(c[1])/FPS,1),L[c[0]-1]['d'],L[c[0]-1]['good'],round(L[c[0]-1]['x'],1)) for c in clip])
    elif sys.argv[1]=='still':main('x',set(map(int,sys.argv[2:])))
    else:main(sys.argv[1])
