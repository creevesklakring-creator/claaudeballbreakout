"""Territory war for pop culture: turf4.py with full-bleed art balls and a plain dark arena (no field or court lines).
Usage from repo root: python3 newpage/pop_turf.py config.json out.mp4   (team kind "art" fills the whole ball)"""
import sys,os,json
sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import turf4 as T
from PIL import Image,ImageDraw
_mb=T.make_ball
def mb(s,r):
    if s["kind"]!="art":return T.rd.make_ball(s,r)
    b=r*6;im=Image.open(s["img"]).convert("RGBA").resize((b,b),Image.LANCZOS);m=Image.new("L",(b,b),0);ImageDraw.Draw(m).ellipse((0,0,b-1,b-1),fill=255)
    o=Image.new("RGBA",(b,b),(0,0,0,0));o.paste(im,(0,0),m);d=ImageDraw.Draw(o);d.ellipse((4,4,b-5,b-5),outline=T.hexc(s["color"]),width=int(b*.05));d.ellipse((0,0,b-1,b-1),outline=(10,10,18,255),width=int(b*.02))
    return o.resize((r*2,r*2),Image.LANCZOS)
T.make_ball=mb
def plain(header_h=600):
    im=Image.new("RGBA",(T.W,T.H),(14,15,26,255));d=ImageDraw.Draw(im);d.rectangle(T.AR,fill=(70,74,104,255));return im,d
T.F.court_bg=plain
src=open(T.__file__).read().replace("lines_court = not field","lines_court = False")
ns=T.__dict__;ns["__name__"]="turf4";keep={k:ns[k] for k in("make_ball",)}
exec(compile(src,T.__file__,"exec"),ns);ns.update(keep)
main=T.main
if __name__=="__main__":T.main(json.load(open(sys.argv[1])),sys.argv[2])
