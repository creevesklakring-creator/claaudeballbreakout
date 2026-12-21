import json,sys,math,numpy as np,pandas as pd,cairo
from scipy import ndimage as ND
from kit import *
P='dl/package/'
def arcs(tp):
    s,t=tp['transform']['scale'],tp['transform']['translate'];o=[]
    for a in tp['arcs']:
        q=np.cumsum(np.array(a),0)*s+t;o.append(q)
    return o
A=json.load(open(P+'counties-albers-10m.json'));G=json.load(open(P+'counties-10m.json'))
aa,ga=arcs(A),arcs(G)
def rings(g,ar):
    ps=g.get('arcs',[]);ps=[ps] if g['type']=='Polygon' else ps
    return [np.concatenate([ar[i] if i>=0 else ar[~i][::-1] for i in r]) for p in ps for r in p]
ST={ # stadium lat,lon
'ARI':(33.53,-112.26),'ATL':(33.76,-84.40),'BAL':(39.28,-76.62),'BUF':(42.77,-78.79),'CAR':(35.23,-80.85),'CHI':(41.86,-87.62),'CIN':(39.10,-84.52),'CLE':(41.51,-81.70),'DAL':(32.75,-97.09),'DEN':(39.74,-105.02),'DET':(42.34,-83.05),'GB':(44.50,-88.06),'HOU':(29.68,-95.41),'IND':(39.76,-86.16),'JAX':(30.32,-81.64),'KC':(39.05,-94.48),'LV':(36.09,-115.18),'LA':(34.4,-118.6),'LAC':(33.5,-117.6),'MIA':(25.96,-80.24),'MIN':(44.97,-93.26),'NE':(42.09,-71.26),'NO':(29.95,-90.08),'NYG':(40.95,-74.4),'NYJ':(40.75,-73.6),'PHI':(39.90,-75.17),'PIT':(40.45,-80.02),'SEA':(47.60,-122.33),'SF':(37.40,-121.97),'TB':(27.98,-82.50),'TEN':(36.17,-86.77),'WAS':(38.91,-76.86)}
T=sorted(ST);ix={t:i for i,t in enumerate(T)}
COL=dict(ARI='#B3204D',ATL='#D32B3A',BAL='#4B34B0',BUF='#1F5FD6',CAR='#17A2E8',CHI='#E8641B',CIN='#FF7A1F',CLE='#8A4A22',DAL='#5E86C9',DEN='#F2701D',DET='#B9C2CC',GB='#2E7D4F',HOU='#C4283B',IND='#9DB7E0',JAX='#0E9AA7',KC='#E31837',LV='#4A5058',LA='#3155C6',LAC='#35B4F0',MIA='#12B5BD',MIN='#7440B8',NE='#3E5C8F',NO='#D3BC8D',NYG='#2B49A8',NYJ='#1F8A5B',PHI='#0E7A80',PIT='#FFC21A',SF='#C22B2B',SEA='#5FBF2A',TB='#D8343A',TEN='#6AB0F0',WAS='#8E2A33')
import sys as _s;_s.path.insert(0,REPO);from teams import NFL
LG={t:img(REPO+f"library/nfl/logos/{ {'LA':'lar'}.get(t,t.lower())}.png",300) for t in T};NM={t:NFL[{'LA':'lar'}.get(t,t.lower())][0] for t in T}
MW,MH=1040,650;k=MW/975
sf=cairo.ImageSurface(cairo.FORMAT_RGB24,MW,MH);c=cairo.Context(sf);c.set_antialias(cairo.ANTIALIAS_NONE)
gg={g['id']:g for g in G['objects']['counties']['geometries']};home=[0]
for n,g in enumerate(q for q in A['objects']['counties']['geometries'] if q['id'][:2] not in('02','15','60','66','69','72','78')):
    v=n+1;ll=max(rings(gg[g['id']],ga),key=len);lo,la=ll.mean(0)
    d=[ (math.cos(math.radians((la+ST[t][0])/2))*(lo-ST[t][1]))**2+(la-ST[t][0])**2 for t in T];home.append(int(np.argmin(d)))
    c.set_source_rgb(0,(v>>8)/255,(v&255)/255)
    for r in rings(g,aa):
        r=r*k;c.move_to(*r[0]);[c.line_to(*p) for p in r[1:]];c.close_path()
    c.fill()
sf.flush();b=np.ndarray((MH,MW,4),np.uint8,sf.get_data());cid=b[...,1].astype(int)*256+b[...,0];home=np.array(home);reg=np.where(cid>0,home[cid],-1)   # which home region each pixel is in
area=np.array([(reg==i).sum() for i in range(32)]);area=area/area.sum()
g=pd.read_csv('dl/games.csv',low_memory=False);g=g[(g.season==2026)&g.home_score.notna()].sort_values(['gameday','gametime'],kind='stable')
own=list(range(32));wk={}
for _,r in g.iterrows():
    wk.setdefault(r.week,[])
    if r.home_score==r.away_score:continue
    h=r.home_score>r.away_score;w,l=(r.home_team,r.away_team) if h else (r.away_team,r.home_team);ws,ls=(r.home_score,r.away_score) if h else (r.away_score,r.home_score)
    rg=[i for i in range(32) if own[i]==ix[l]]
    if rg:
        for i in rg:own[i]=ix[w]
        wk[r.week].append((w,l,int(ws),int(ls),rg))
sh=lambda o:np.bincount(o,weights=area,minlength=32)
TL=[];INT=int(3.4*FPS);OUT=int(6.5*FPS)
for w,e in wk.items():
    d=(.30 if len(e)>10 else .5 if len(e)>6 else .85 if len(e)>3 else 1.35)
    for j,x in enumerate(e):
        q=d if not(w==15 and len(x[4])>10) else 4.2
        if len(x[4])>=6 and w<15:q=max(q,1.5)
        TL.append([w,x,q])
s=sum(t[2] for t in TL);print('raw',s,[(w,len(e)) for w,e in wk.items()],[ (t[1][0],t[1][1],len(t[1][4])) for t in TL if len(t[1][4])>=6])
BUD=66;fix=[t for t in TL if t[2]==4.2];ks=(BUD-4.2*len(fix))/(s-4.2*len(fix))
for t in TL:t[2]=max(5,int(t[2]*FPS*(ks if t[2]!=4.2 else 1)))
print('total',(sum(t[2] for t in TL)+INT+OUT)/FPS)
cols=np.array([rgb(COL[t]) for t in T])
def base(o):
    ow=np.where(reg>=0,np.array(o)[reg],-1);im=np.zeros((MH,MW,4),np.uint8);C=(cols[:,::-1]*255*.9).astype(np.uint8)
    m=ow>=0;im[m,:3]=C[ow[m]];im[m,3]=255
    e=np.zeros_like(m);e[:,1:]|=ow[:,1:]!=ow[:,:-1];e[1:]|=ow[1:]!=ow[:-1];e=ND.binary_dilation(e,iterations=1)
    er=np.zeros_like(m);er[:,1:]|=reg[:,1:]!=reg[:,:-1];er[1:]|=reg[1:]!=reg[:-1];er&=~e&m
    im[er,:3]=(im[er,:3]*.72).astype(np.uint8);im[e]=(255,255,255,255)
    lg=[]
    for i in set(o):
        lb,n=ND.label((ow==i)[::3,::3])
        for z in range(1,n+1):
            q=lb==z
            if q.sum()<130:continue
            dt=ND.distance_transform_edt(np.pad(q,1))[1:-1,1:-1];y,x=np.unravel_index(dt.argmax(),dt.shape);lg.append((T[i],x*3,y*3,float(np.clip(dt.max()*3*1.5,34,210))))
    KEEP2[0]=im;return cairo.ImageSurface.create_for_data(im,cairo.FORMAT_ARGB32,MW,MH),lg
KEEP2=[None]
MX,MY=20,560
def frame(o,bs,w,ev,u,barv,msg=None):
    sf,c=new();c.set_source_rgb(.035,.045,.08);c.paint()
    text(c,W/2,225,'BEAT A TEAM, TAKE ALL ITS LAND',62,(1,.83,.2),maxw=880);text(c,W/2,288,'Real 2026 NFL results. Every team starts with its own area.',34,(.85,.9,1),maxw=880)
    c.set_source_surface(bs[0],MX,MY);c.paint()
    if ev and u<.6:
        m=np.isin(reg,ev[4])&(reg>=0);a=np.zeros((MH,MW,4),np.uint8);z=int(255*.85*(1-u/.6));a[m]=z;fs=cairo.ImageSurface.create_for_data(a,cairo.FORMAT_ARGB32,MW,MH);c.set_source_surface(fs,MX,MY);c.paint();fs.finish()
    for t,x,y,s in bs[1]:put(c,LG[t],MX+x,MY+y,s)
    if msg:text(c,W/2,400,msg[0],58,maxw=900);text(c,W/2,480,msg[1],42,(.3,.9,1),maxw=900)
    else:
        rr(c,60,345,240,130,26);c.set_source_rgb(.13,.17,.28);c.fill();text(c,180,378,'WEEK',34,(.7,.78,.9));text(c,180,434,str(w),68)
        if ev:
            put(c,LG[ev[0]],390,410,120);text(c,470,385,f'{NM[ev[0]]} {ev[2]}, {NM[ev[1]]} {ev[3]}',44,al='l',maxw=490);n=len(ev[4]);text(c,470,440,f'+{n} area'+('s' if n>1 else ''),40,(.3,1,.5),al='l')
    text(c,90,1240,'MOST LAND',32,(.7,.78,.9),al='l')
    for j,i in enumerate(np.argsort(-barv)[:4]):
        if barv[i]<.002:continue
        y=1300+j*66;t=T[i];put(c,LG[t],120,y,54);rr(c,165,y-22,max(14,barv[i]*640),44,10);c.set_source_rgb(*cols[i]);c.fill();text(c,180+max(14,barv[i]*640),y,f'{barv[i]*100:.0f}%',38,al='l')
    return sf
def main(out,stills=None):
    v=Vid(out) if not stills else None;o=list(range(32));bs=base(o);bar=sh(o);fr=0;snd=[];pw=0
    def emit(*a,**k):
        nonlocal fr
        if v or fr in stills:
            s=frame(*a,**k)
            if v:v.add(s)
            else:s.write_to_png(f'l{fr}.png')
        fr+=1
    snd.append((0,'boom',.7))
    for j in range(INT):emit(o,bs,1,None,1,bar,msg=('32 TEAMS. ONE MAP.','Who owns America after 15 weeks?'))
    ni=0
    for w,ev,n in TL:
        o=list(o)
        for i in ev[4]:o[i]=ix[ev[0]]
        bs=base(o);tg=sh(o);big=len(ev[4])
        snd.append((fr/FPS,f'n{ni%10}',.6));ni+=1
        if big>=6:snd+=[(fr/FPS,'boom',1),(fr/FPS,'cheer' if big<20 else 'big',.8)]
        if w!=pw:snd.append((fr/FPS,'thud',.5));pw=w
        for j in range(n):
            bar=bar+(tg-bar)*.25;emit(o,bs,w,ev,j/max(n,14),bar)
    snd.append((fr/FPS,'good',.8));L_=sh(o);top=np.argsort(-L_)[:2]
    for j in range(OUT):emit(o,bs,15,None,1,L_,msg=('ONLY 2 TEAMS LEFT','Bills at Broncos on Christmas, 74% of the map at stake') if j<OUT*.62 else ('CAN DENVER TAKE IT?','Comment who owns the map after Week 16'))
    print(fr/FPS)
    if v:v.close(snd)
if __name__=='__main__':
    if sys.argv[1]=='still':main('x',set(map(int,sys.argv[2:])))
    else:main(sys.argv[1])
