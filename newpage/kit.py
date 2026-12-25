import cairo,numpy as np,subprocess,wave,math,os
W,H,FPS=1080,1920,30;SR=44100
REPO=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/'
def rgb(h):h=h.lstrip('#');return tuple(int(h[i:i+2],16)/255 for i in(0,2,4))
class Vid:
    def __init__(s,out,wav=None):
        s.out=out;s.n=0
        s.p=subprocess.Popen(f'ffmpeg -y -v error -f rawvideo -pix_fmt bgra -s {W}x{H} -r {FPS} -i - -c:v libx264 -preset veryfast -crf 19 -pix_fmt yuv420p {out}.v.mp4'.split(),stdin=subprocess.PIPE)
    def add(s,surf):surf.flush();s.p.stdin.write(bytes(surf.get_data()));s.n+=1
    def close(s,snd):
        s.p.stdin.close();s.p.wait();mix(snd,s.n/FPS,s.out+'.wav')
        subprocess.run(f'ffmpeg -y -v error -i {s.out}.v.mp4 -i {s.out}.wav -c:v copy -c:a aac -b:a 160k -shortest -movflags +faststart {s.out}'.split(),check=True)
        os.remove(s.out+'.v.mp4')
def new():
    sf=cairo.ImageSurface(cairo.FORMAT_ARGB32,W,H);return sf,cairo.Context(sf)
def text(c,x,y,t,size,col=(1,1,1),al='c',maxw=None,font='Inter ExtraBold',stroke=0,a=1):
    c.select_font_face(font);c.set_font_size(size);e=c.text_extents(t)
    if maxw and e.x_advance>maxw:size*=maxw/e.x_advance;c.set_font_size(size);e=c.text_extents(t)
    x0=x-(e.x_advance/2 if al=='c' else e.x_advance if al=='r' else 0);y0=y+size*.36
    c.move_to(x0,y0)
    if stroke:
        c.text_path(t);c.set_source_rgba(0,0,0,a);c.set_line_width(stroke*2);c.set_line_join(cairo.LINE_JOIN_ROUND);c.stroke_preserve();c.set_source_rgba(*col,a);c.fill()
    else:c.set_source_rgba(*col,a);c.show_text(t)
    c.new_path();return e.x_advance
def rr(c,x,y,w,h,r):
    r=min(r,w/2,h/2);c.new_sub_path();c.arc(x+w-r,y+r,r,-math.pi/2,0);c.arc(x+w-r,y+h-r,r,0,math.pi/2);c.arc(x+r,y+h-r,r,math.pi/2,math.pi);c.arc(x+r,y+r,r,math.pi,1.5*math.pi);c.close_path()
def img(path,box=400):
    from PIL import Image
    i=Image.open(path).convert('RGBA');i=i.crop(i.getbbox());i.thumbnail((box,box),Image.LANCZOS)
    a=np.array(i).astype(np.uint16);al=a[...,3:];b=np.concatenate([a[...,2::-1]*al//255,al],2).astype(np.uint8).copy(order='C')
    s=cairo.ImageSurface.create_for_data(b,cairo.FORMAT_ARGB32,i.width,i.height);KEEP.append(b);return s
KEEP=[]
def put(c,s,x,y,size,a=1):
    w,h=s.get_width(),s.get_height();k=size/max(w,h);c.save();c.translate(x,y);c.scale(k,k);c.set_source_surface(s,-w/2,-h/2);c.paint_with_alpha(a);c.restore()
rng=np.random.default_rng(5)
def env(n,d):return np.exp(-np.arange(n)/SR/d)
def tone(f,d,l,h=(1,.3,.1)):
    n=int(l*SR);t=np.arange(n)/SR;return sum(k*np.sin(2*np.pi*f*(i+1)*t) for i,k in enumerate(h))*env(n,d)*np.minimum(1,np.arange(n)/60)
def noise(l,d,k=8):
    n=int(l*SR);x=np.convolve(rng.normal(size=n),np.ones(k)/k,'same')*math.sqrt(k)*.35;return x*env(n,d)
def wavf(p):
    w=wave.open(p);a=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(float)/32768;ch=w.getnchannels();a=a.reshape(-1,ch).mean(1);r=w.getframerate()
    return np.interp(np.arange(int(len(a)*SR/r))*r/SR,np.arange(len(a)),a)
def crowd(l,up=.25):
    n=int(l*SR);x=np.convolve(rng.normal(size=n),np.ones(14)/14,'same');x=x-np.convolve(x,np.ones(200)/200,'same');t=np.arange(n)/SR
    return x*2.2*np.minimum(1,t/up)*np.clip((l-t)/(l*.6),0,1)*(1+.25*np.sin(2*np.pi*7*t+np.sin(3*t)))
def sweep(f0,f1,l,d):
    n=int(l*SR);t=np.arange(n)/SR;f=f0+(f1-f0)*(1-np.exp(-t/.03));return np.sin(2*np.pi*np.cumsum(f)/SR)*env(n,d)
def add(a,b):
    n=max(len(a),len(b));return np.pad(a,(0,n-len(a)))+np.pad(b,(0,n-len(b)))
S={'thud':add(sweep(190,60,.35,.08),.5*noise(.1,.015,3)),'tick':tone(1400,.012,.05)*.5,'tock':tone(700,.03,.12),'doink':tone(1180,.35,1,(1,.6,.5,.3))*.6,
 'slap':noise(.2,.03,2),'good':sum(np.pad(tone(f,.35,1),(int(i*.07*SR),int((3-i)*.07*SR))) for i,f in enumerate((523,659,784,1047)))*.35,
 'bad':np.concatenate([tone(196,.15,.16),tone(147,.25,.45)])*.4,'cheer':crowd(2.2)*.8,'big':crowd(4,.3)*1.1,'whoosh':noise(.3,.1,20)*np.sin(np.linspace(0,np.pi,int(.3*SR))),
 'boom':sweep(120,38,.9,.25)*1.1,'pop':sweep(300,620,.12,.04)*.7,'oof':wavf(REPO+'library/sounds/oof.wav'),'wil':wavf(REPO+'library/sounds/wilhelm.wav')}
for i in range(16):S[f'n{i}']=tone(261.6*2**([0,2,4,7,9][i%5]/12+i//5),.14,.4)*.5
def mix(ev,dur,out):
    b=np.zeros(int(dur*SR)+SR*5)
    for t,k,v in ev:
        x=S[k];i=int(t*SR);b[i:i+len(x)]+=x[:max(0,len(b)-i)]*v
    b=b[:int(dur*SR)];b=np.tanh(b*.8);b*=.85/max(.01,np.abs(b).max())
    n=min(len(b),int(.3*SR)); b[len(b)-n:]*=np.linspace(1,0,n)
    w=wave.open(out,'wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((b*32767).astype(np.int16).tobytes());w.close()
