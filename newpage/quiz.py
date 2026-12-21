import sys,math
from kit import *
L=lambda t:img(REPO+f'library/nfl/logos/{t}.png',400);F=lambda p:img(REPO+f'library/nfl/players/{p}.png',600)
Q=[('ROOKIE','RB','2016',['ten','bal'],'DERRICK HENRY','bal_derrick-henry'),('STARTER','QB','2018',['cle','car','lar','tb'],'BAKER MAYFIELD','tb_baker-mayfield'),
('PRO BOWL','TE','2019',['det','min'],'T.J. HOCKENSON','min_tj-hockenson'),('PRO BOWL','QB','2018',['nyj','car','sf','min','sea'],'SAM DARNOLD','sea_sam-darnold'),
('ALL-PRO','QB','2012',['was','min','atl','lv','min'],'KIRK COUSINS','min_kirk-cousins'),('HALL OF FAME','TE','2015',['bal','lv','nyg','mia','car'],'DARREN WALLER','car_darren-waller')]
LG={t:L(t) for q in Q for t in q[3]};FC=[F(q[5]) for q in Q]
LC=[(.3,1,.5),(.3,1,.5),(1,.83,.2),(1,.83,.2),(1,.5,.2),(1,.3,.35)]
INT=int(2.2*FPS);CD=5*FPS;RV=int(2.7*FPS);OUT=5*FPS;GAP=int(.75*FPS)
def bg(c,j):
    g=cairo.LinearGradient(0,0,0,H);g.add_color_stop_rgb(0,.05,.06,.12);g.add_color_stop_rgb(1,.02,.12,.09);c.set_source(g);c.paint()
    c.set_source_rgba(1,1,1,.035)
    for k in range(-2,16):y=k*150+(j*1.2)%150;c.rectangle(0,y,W,5);c.fill()
    text(c,W/2,225,'GUESS THE PLAYER',72,(1,.83,.2));text(c,W/2,290,'by his NFL teams, in order',38,(.85,.92,1))
def slots(n):
    s={2:240,4:200,5:200}[n];row=[n] if n==2 else [2,2] if n==4 else [3,2];o=[];i=0
    for r,m in enumerate(row):
        gap=310 if m==3 else 400
        for k in range(m):o.append((W/2+(k-(m-1)/2)*gap,(700 if len(row)==1 else 640+r*262),s))
    return o
def round_(c,i,j):
    lv,pos,yr,T,nm,_=Q[i];n=len(T);sl=slots(n);t0=n*GAP+8
    for k in range(6):
        c.set_source_rgba(*(LC[k] if k<=i else (.35,.4,.5)),1 if k<=i else .5);rr(c,190+k*118,340,106,14,7);c.fill()
    text(c,W/2,405,f'ROUND {i+1}: {lv}',44,LC[i])
    text(c,W/2,475,f'{pos}, NFL since {yr}',40,(.85,.92,1))
    rev=j>=t0+CD
    for k,(t,(x,y,s)) in enumerate(zip(T,sl)):
        a=(j-k*GAP)/6
        if a<=0:continue
        z=min(1,a);z=z*(1+.25*math.sin(math.pi*z));c.set_source_rgba(1,1,1,.94);c.arc(x,y,s*.56*z,0,7);c.fill();put(c,LG[t],x,y,s*.82*z)
        text(c,x-s*.46,y-s*.46,str(k+1),40,(1,.83,.2),stroke=7)
    if t0<=j<t0+CD:
        u=(j-t0)/CD;x0,wd=140,800;rr(c,x0,1090,wd,46,23);c.set_source_rgba(1,1,1,.13);c.fill()
        rr(c,x0,1090,max(46,wd*(1-u)),46,23);c.set_source_rgb(*((.3,1,.5) if u<.5 else (1,.83,.2) if u<.8 else (1,.3,.35)));c.fill()
        text(c,W/2,1240,str(math.ceil(5*(1-u))),130*(1+.15*(1-((j-t0)%FPS)/FPS)))
    if rev:
        a=min(1,(j-t0-CD+1)/7);c.save();c.arc(W/2,1240,215*a,0,7);c.set_source_rgb(.12,.2,.34);c.fill_preserve();c.set_source_rgb(*LC[i]);c.set_line_width(10);c.stroke_preserve();c.clip();put(c,FC[i],W/2,1262,440*a);c.restore()
        text(c,W/2,1500,nm,72,stroke=8,maxw=860)
def main(out,st=None):
    v=Vid(out) if not st else None;sn=[(0,'boom',.7)];fr=0
    plan=[('i',0,j) for j in range(INT)]
    for i,q in enumerate(Q):
        n=len(q[3]);plan+=[('r',i,j) for j in range(n*GAP+8+CD+RV)]
    plan+=[('o',0,j) for j in range(OUT)]
    print(len(plan)/FPS)
    for k,i,j in plan:
        t=fr/FPS
        if k=='r':
            n=len(Q[i][3]);t0=n*GAP+8
            if j%GAP==0 and j//GAP<n:sn.append((t,f'n{2+j//GAP*2}',.9))
            if t0<=j<t0+CD and (j-t0)%FPS==0:sn.append((t,'tock' if (j-t0)<3*FPS else 'tick',.8))
            if j==t0+CD:sn+=[(t,'good',.8),(t,'cheer',.35)]
        if v or fr in st:
            sf,c=new();bg(c,fr)
            if k=='i':
                text(c,W/2,620,'6 PLAYERS',130*min(1,.7+j/20));text(c,W/2,760,'5 SECONDS EACH',84,(.3,.9,1));text(c,W/2,980,'Nobody gets number 6.',56,(1,.4,.4))
            elif k=='r':round_(c,i,j)
            else:
                text(c,W/2,520,'YOUR SCORE?',110)
                for z,(a,b) in enumerate((('0-2','Rookie'),('3-4','Pro Bowl'),('5','All-Pro'),('6','Hall of Fame'))):text(c,330,700+z*110,a,70,(1,.83,.2));text(c,470,700+z*110,b,64,al='l')
                text(c,W/2,1230,'Comment it. Be honest.',56,(.3,.9,1))
            if v:v.add(sf)
            else:sf.write_to_png(f'q{fr}.png')
        fr+=1
    if v:v.close(sn)
main('x',set(map(int,sys.argv[2:]))) if sys.argv[1]=='still' else main(sys.argv[1])
