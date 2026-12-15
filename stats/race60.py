import sys,os,json,math,subprocess,wave,numpy as np,pandas as pd,cairo
from scipy.ndimage import gaussian_filter1d
W,H,FPS=1080,1920,60
"""Beastly Stats bar chart race. FORMAT IS LOCKED (Carter, Dec 15 2026: never change it). Only data and config change.
Usage: python3 stats/race60.py CONFIG still 2 20 40 60 76 | python3 stats/race60.py CONFIG out.mp4   (run from repo root)
CSV: first column = period (number), other columns = entities, blank = not started yet. Config keys: see stats/RUNBOOK_STATS.md"""
CFG=json.load(open(sys.argv[1])); RACE=CFG.get('race_seconds',74.); HOLD=5.0; N=10
D=pd.read_csv(CFG['csv']); per=D.iloc[:,0].astype(float).values; names=list(D.columns[1:]); P=len(names)
assert (np.diff(per)>0).all(),'periods must increase'; assert P>=N,'need at least 10 entities'
cum=D.iloc[:,1:].astype(float).interpolate(limit_area='inside').ffill().fillna(0).values.T/CFG.get('divide',1)
DUR=RACE+HOLD; F=int(DUR*FPS); tt=np.arange(F)/FPS; pos=np.interp(tt,[0,RACE],[per[0],per[-1]])
val=np.stack([np.interp(pos,per,c) for c in cum]); val=gaussian_filter1d(val,12,axis=1,mode='nearest')
val[:,int((RACE+1)*FPS):]=cum[:,-1:]
PRE,SUF,DEC=CFG.get('prefix',''),CFG.get('suffix',''),CFG.get('decimals',0)
fmt=lambda v:f"{PRE}{v:,.{DEC}f}{SUF}"
tick=lambda v:f"{PRE}{v:,.{0 if v>=1 and v==int(v) else 1}f}{SUF}"
lab=lambda p:str(int(math.ceil(p-1e-6)-1)) if CFG.get('label_mode')=='cumulative' else str(int(math.floor(p+1e-6)))
order=np.argsort(-(val+np.linspace(1e-6,0,P)[:,None]),axis=0,kind='stable'); rank=np.empty_like(order)
for f in range(F): rank[order[:,f],f]=np.arange(P)
tgt=np.minimum(rank,N+1).astype(float); y=tgt.copy(); v=np.zeros(P); k=13.0
for f in range(1,F):
    v+=(k*k*(tgt[:,f]-y[:,f-1])-2*k*v)/FPS; y[:,f]=y[:,f-1]+v/FPS
from PIL import Image
rgb=lambda h:np.array([int(h.lstrip('#')[i:i+2],16)/255 for i in (0,2,4)])
PAL=['1F5CB0','B0203F','2F7050','5F35A0','E0500F','007C88','B88A10','C8102E','3F8F2A','2456C4','8A4B1F','A0347E','0080C6','7C858C']
# looks: {"Name": [[from_period, "hexcolor", "path/to/icon.png or null"], ...]}; missing names get a palette color
LK=[CFG.get('looks',{}).get(n) or [[per[0],PAL[i%len(PAL)],None]] for i,n in enumerate(names)]
ICONS={}
def icon(path):
    if path not in ICONS:
        im=Image.open(path).convert('RGBA'); im=im.crop(im.getbbox()); im.thumbnail((60,60),Image.LANCZOS)
        a=np.array(im).astype(float); a[...,:3]*=a[...,3:]/255; a=a[...,[2,1,0,3]].round().astype(np.uint8).copy(order='C')
        ICONS[path]=(cairo.ImageSurface.create_for_data(a,cairo.FORMAT_ARGB32,im.width,im.height,im.width*4),im.width,im.height,a)
    return ICONS[path]
HASICON=any(e[2] for l in LK for e in l); FADE=(per[-1]-per[0])/RACE*.25
def look(p,x):
    l=LK[p]; j=max([i for i,e in enumerate(l) if e[0]<=x] or [0])
    return (l[j],l[j],1.) if j==0 else (l[j-1],l[j],min(1,(x-l[j][0])/FADE))
X0,X1,Y0,RH,BH=(140 if HASICON else 60),CFG.get('bar_right',905),492,91,74
bg=cairo.ImageSurface(cairo.FORMAT_RGB24,W,H); c=cairo.Context(bg)
g=cairo.LinearGradient(0,0,0,H); g.add_color_stop_rgb(0,.055,.07,.10); g.add_color_stop_rgb(1,.02,.025,.04); c.set_source(g); c.paint()
def font(c,s,fam='Inter Display',b=True): c.select_font_face(fam,0,1 if b else 0); c.set_font_size(s)
def center(c,s,yy,size,col,a=1,fam='Inter Display'):
    font(c,size,fam); e=c.text_extents(s)
    if e.x_advance>960: size*=960/e.x_advance; font(c,size,fam); e=c.text_extents(s)
    c.move_to(W/2-e.x_advance/2,yy); c.set_source_rgba(*col,a); c.show_text(s)
def rr(c,x,yy,w,h,r):
    r=min(r,w/2); c.new_sub_path(); c.arc(x+w-r,yy+r,r,-math.pi/2,0); c.arc(x+w-r,yy+h-r,r,0,math.pi/2); c.arc(x+r,yy+h-r,r,math.pi/2,math.pi); c.arc(x+r,yy+r,r,math.pi,1.5*math.pi); c.close_path()
def frame(f):
    s=cairo.ImageSurface(cairo.FORMAT_RGB24,W,H); c=cairo.Context(s); c.set_source_surface(bg); c.paint()
    center(c,CFG['title'],290,98,(1,1,1)); center(c,CFG['subtitle'],384,84,(1,.78,.2))
    top=max(val[:,f].max(),1e-9)
    for step in [m*10.**e for e in range(-2,10) for m in (1,2,5)]:
        a=min(1,max(0,(top/step-2.2)/.2))*min(1,max(0,(5.9-top/step)/.4))
        if a<=0: continue
        for k in range(1,int(top/step)+1):
            x=X0+(X1-X0)*k*step/top
            c.set_source_rgba(1,1,1,.11*a); c.set_line_width(2); c.move_to(x,Y0-14); c.line_to(x,Y0+N*RH); c.stroke()
            font(c,27); e=c.text_extents(tick(k*step)); c.move_to(x-e.x_advance/2,Y0-26); c.set_source_rgba(.72,.77,.85,a); c.show_text(tick(k*step))
    c.save(); c.rectangle(0,Y0-10,W,N*RH+10); c.clip()
    vis=[p for p in range(P) if y[p,f]<N and val[p,f]>top*.002]
    moving=lambda p:abs(y[p,f]-tgt[p,f])>.03
    for p in sorted(vis,key=lambda p:(-tgt[p,f])):
        yy=Y0+y[p,f]*RH; w=max(6,(X1-X0)*val[p,f]/top); al=min(1,max(0,(N-y[p,f])*1.6))
        o,n,m=look(p,pos[f]); col=rgb(o[1])*(1-m)+rgb(n[1])*m
        c.push_group()
        rr(c,X0,yy,w,BH,10); c.set_source_rgb(*col); c.fill()
        # logo chip
        cx,cy=X0-48,yy+BH/2; chip=bool(o[2] or n[2])
        if chip: c.arc(cx,cy,39,0,7); c.set_source_rgb(.95,.96,.97); c.fill()
        for t,a in ((o,1-m),(n,m)):
            if a>0 and t[2]:
                L=icon(t[2]); c.set_source_surface(L[0],cx-L[1]/2,cy-L[2]/2); c.paint_with_alpha(a)
        font(c,38); e=c.text_extents(names[p]); nr=max(X0+w-18,X0+18+e.x_advance); base=yy+BH/2+14
        c.move_to(nr-e.x_advance,base); c.set_source_rgb(1,1,1); c.show_text(names[p])
        font(c,42); c.move_to(max(X0+w,nr)+16,base+1); c.show_text(fmt(val[p,f]))
        c.pop_group_to_source(); c.paint_with_alpha(al)
    c.restore()
    t=f/FPS; season=lab(pos[f])
    q=min(1,max(0,(t-RACE-.5)/.5))
    center(c,str(season),1572,190,(1,1,1))
    if q<1: center(c,CFG.get('note',''),1640,32,(.62,.67,.75),1-q)
    if q>0: center(c,CFG['end_line'],1642,46,(1,.78,.2),q)
    return s
def render(a,b,out):
    p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr0','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-crf','21','-preset','veryfast','-pix_fmt','yuv420p','-threads','1',out],stdin=subprocess.PIPE)
    for f in range(a,b): s=frame(f); s.flush(); p.stdin.write(s.get_data())
    p.stdin.close(); assert p.wait()==0
def events():
    ev=[]; lead=None; last=-99
    for f in range(FPS,int(RACE*FPS)):
        if order[0,f]!=order[0,f-1]: 
            L=names[order[0,f]]; ev.append((f/FPS,'lead',L))
        for r in range(1,N):
            if order[r,f]!=order[r,f-1] and rank[order[r,f],f-1]>r: ev.append((f/FPS,'pass',r))
    return ev
def audio(out):
    SR=44100; A=np.zeros(int(DUR*SR)+SR); rng=np.random.default_rng(1)
    def add(t,x): i=int(t*SR); A[i:i+len(x)]+=x[:len(A)-i]
    tm=lambda s:np.arange(int(s*SR))/SR
    def kick(g): t=tm(.35); return g*np.sin(2*np.pi*(48*t+9*(1-np.exp(-t*28))))*np.exp(-t*11)
    def wood(fr,g): t=tm(.12); return g*np.sin(2*np.pi*fr*t)*np.exp(-t*45)*np.minimum(1,t*900)
    def hat(g): t=tm(.05); return g*np.diff(rng.normal(size=len(t)+1))*np.exp(-t*90)
    b=.6875; n=0
    while n*b<RACE:
        add(n*b,kick(.42 if n%4==0 else .26)); add(n*b+b/2,hat(.035)); n+=1
    last=-1
    for t,k,r in events():
        if k=='pass' and t-last>.09: add(t,wood(1150-70*r,.16)); last=t
        if k=='lead' and t>3: 
            x=tm(1.1); add(t,.4*np.sin(2*np.pi*(55*x+14*(1-np.exp(-x*12))))*np.exp(-x*3.5)); add(t,.10*sum(np.sin(2*np.pi*q*x) for q in (440,660,880))*np.exp(-x*5))
    x=tm(3.5); add(RACE+.4,.6*np.sin(2*np.pi*(45*x+14*(1-np.exp(-x*10))))*np.exp(-x*2)); add(RACE+.4,.09*sum(np.sin(2*np.pi*q*x) for q in (220,330,440,660))*np.exp(-x*1.6))
    A=np.tanh(A[:int(DUR*SR)]*1.3); A*=.85/abs(A).max()
    w=wave.open(out,'wb'); w.setparams((1,2,SR,0,'NONE','')); w.writeframes((A*32767).astype('<i2').tobytes()); w.close()
if __name__=='__main__':
    if sys.argv[2]=='still':
        ims=[]
        for t in sys.argv[3:]:
            s=frame(min(F-1,int(float(t)*FPS))); s.flush(); ims.append(Image.frombuffer('RGBA',(W,H),bytes(s.get_data()),'raw','BGRA',0,1).convert('RGB'))
        o=Image.new('RGB',(540*len(ims),960)); [o.paste(i.resize((540,960)),(540*j,0)) for j,i in enumerate(ims)]; o.save('still.png')
        print('FINAL:',[(names[p],fmt(val[p,-1])) for p in order[:10,-1]]); print('length',round(DUR,1),'lead changes',sum(e[1]=='lead' for e in events()))
    else:
        from multiprocessing import Process
        out=sys.argv[2]; k=os.cpu_count() or 2; cut=[F*i//k for i in range(k+1)]; parts=[f'{out}.p{i}.mp4' for i in range(k)]
        ps=[Process(target=render,args=(cut[i],cut[i+1],parts[i])) for i in range(k)]; [p.start() for p in ps]; audio(out+'.wav'); [p.join() for p in ps]
        assert all(p.exitcode==0 for p in ps)
        open(out+'.txt','w').write(''.join(f"file '{os.path.abspath(p)}'\n" for p in parts))
        subprocess.run(['ffmpeg','-y','-v','error','-f','concat','-safe','0','-i',out+'.txt','-i',out+'.wav','-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','160k','-movflags','+faststart',out],check=True)
        [os.remove(x) for x in parts+[out+'.wav',out+'.txt']]
