import sys, math
from PIL import Image, ImageDraw, ImageFont, ImageFilter
R='/home/claude/claaudeballbreakout/fonts/'
S=2160; GOLD=(255,212,59); RED=(230,57,70); BG=(14,14,16)
def base():
    im=Image.new('RGB',(S,S),BG)
    g=Image.new('L',(S,S),0); d=ImageDraw.Draw(g)
    d.ellipse((S*.12,S*.12,S*.88,S*.88),fill=70); g=g.filter(ImageFilter.GaussianBlur(260))
    glow=Image.new('RGB',(S,S),(40,44,60)); im=Image.composite(glow,im,g)
    return im
def ring(d, w=34):
    d.ellipse((60,60,S-60,S-60),outline=GOLD,width=w)
def ballgfx(im, cx, cy, r, col):
    d=ImageDraw.Draw(im)
    for k in range(5,0,-1):  # motion trail
        rr=r*(.35+.1*k); ox=cx-k*r*.55; oy=cy+k*r*.32
        d.ellipse((ox-rr,oy-rr,ox+rr,oy+rr),fill=tuple(int(c*a+b*(1-a)) for c,b in zip(col,BG) for a in [.12+.09*(5-k)]))
    d.ellipse((cx-r-14,cy-r-14,cx+r+14,cy+r+14),fill=(0,0,0)); d.ellipse((cx-r,cy-r,cx+r,cy+r),fill=col)
    d.ellipse((cx-r*.55,cy-r*.65,cx-r*.05,cy-r*.25),fill=tuple(min(255,c+60) for c in col))
def word(im, txt, font, size, y, fill=GOLD, stroke=40, sh=True):
    f=ImageFont.truetype(R+font,size); d=ImageDraw.Draw(im)
    if sh: d.text((S/2+22,y+26),txt,font=f,anchor='mm',fill=(0,0,0),stroke_width=stroke,stroke_fill=(0,0,0))
    d.text((S/2,y),txt,font=f,anchor='mm',fill=fill,stroke_width=stroke,stroke_fill=(0,0,0))
def save(im,n): im.resize((1080,1080),Image.LANCZOS).save(f'/tmp/claude-0/s/logo/{n}.png')
# A: Lilita, gold SBB, red underline, orange + green balls
im=base(); d=ImageDraw.Draw(im); ring(d)
word(im,'SBB','LilitaOne.ttf',820,S*.5)
d=ImageDraw.Draw(im); d.rounded_rectangle((S*.24,S*.71,S*.76,S*.735),radius=20,fill=RED)
ballgfx(im,S*.70,S*.25,110,(244,129,46)); ballgfx(im,S*.36,S*.84,80,(56,158,72))
save(im,'sbb_logo_A')
# B: Bungee, stacked tagline
im=base(); d=ImageDraw.Draw(im); ring(d,26)
word(im,'SBB','Bungee.ttf',640,S*.47)
word(im,'SPORTS BALL BREAKOUT','LilitaOne.ttf',118,S*.70,fill=(255,255,255),stroke=14,sh=False)
ballgfx(im,S*.70,S*.26,100,(244,129,46))
save(im,'sbb_logo_B')
# C: Anton tall, gold on red bar
im=base(); d=ImageDraw.Draw(im)
d.ellipse((S*.08,S*.08,S*.92,S*.92),fill=(26,26,30),outline=RED,width=40)
word(im,'SBB','Anton.ttf',900,S*.49)
ballgfx(im,S*.70,S*.80,90,(56,158,72)); ballgfx(im,S*.36,S*.23,85,(244,129,46))
save(im,'sbb_logo_C')
