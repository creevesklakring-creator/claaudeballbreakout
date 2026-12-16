T = lambda i: SENT[i][0]
SB = (24, 24, 28); SL = (196, 202, 211); BK = (20, 20, 20); WS = (192, 138, 101); CS = (134, 88, 62); HR = (26, 19, 14)
def bp(num, skin, shirt=SB, **kw): return dict(player(num, skin, shirt, numcol=WHITE if shirt != WHITE else SB, stroke=kw.pop('stroke', (90, 94, 102)), pants=shirt, trim=SL, **kw), bball=True)
CHARS['vw'] = bp('1', WS, hair=HR, style='short', beard='stubble')
CHARS['sc'] = bp('5', CS, hair=HR, style='short', beard='stubble')
CHARS['p2'] = bp('', (222, 182, 152), hair=(100, 66, 40), style='short'); CHARS['p3'] = bp('', (112, 74, 52), hair=HR, style='short', beard='full')
CHARS['df'] = bp('44', (206, 156, 122), (150, 30, 45), stroke=BK, hair=(60, 40, 26), style='short', beard='full'); CHARS['df2'] = bp('12', (120, 80, 58), (150, 30, 45), stroke=BK, hair=HR, style='short')
CHARS['ref'] = civ((230, 195, 170), hair=(90, 70, 50), style='short', outfit='ref'); CHARS['ref2'] = civ((120, 80, 55), hair=HR, style='short', outfit='ref')
CHARS['tr'] = civ((214, 168, 138), hair=(70, 46, 30), style='swoop', outfit='polo')
SCENES = [dict(k='intro', t=0.0, title='THE PIT VINE'), dict(k='ask', t=T(1), title='AT PRACTICE'), dict(k='long', t=T(2), title='FOUR FEET'), dict(k='smell', t=T(3), title='UP CLOSE'), dict(k='quiet', t=T(4), title='SILENCE'),
 dict(k='stuck', t=T(5), title='STEPHON CASTLE'), dict(k='grab', t=T(6), title='THE GRAB'), dict(k='swing', t=T(8), title='THE SWING'), dict(k='silent', t=T(9), title='THE GYM'), dict(k='line', t=T(10), title='THE LINE'),
 dict(k='off', t=T(11), title='THE OFFENSE'), dict(k='def', t=T(13), title='THE DEFENSE'), dict(k='row', t=T(14), title='THIRD ROW'), dict(k='rule', t=T(15), title='THE RULE BOOK'), dict(k='wash', t=T(17), title='PREGAME CARE'),
 dict(k='deo', t=T(18), title='ONE MISTAKE'), dict(k='crash', t=T(19), title='NO GRIP'), dict(k='ban', t=T(20), title='NEW TEAM RULE'), dict(k='outro', t=T(21), title='YOU DECIDE')]
CT = court((40, 40, 46), SL, name='SAN ANTONIO'); LR = lockerroom((70, 74, 84))
BG = {s['k']: (LR if s['k'] in ('wash', 'deo', 'ban') else CT) for s in SCENES}
def bb(d, x, y, r=48):
    d.ellipse((x - r, y - r, x + r, y + r), fill=(225, 120, 45), outline=BK, width=max(2, r // 9)); d.line((x - r, y, x + r, y), fill=BK, width=max(2, r // 14)); d.line((x, y - r, x, y + r), fill=BK, width=max(2, r // 14))
    d.arc((x - r * 1.6, y - r * .8, x - r * .3, y + r * .8), -60, 60, fill=BK, width=max(2, r // 14)); d.arc((x + r * .3, y - r * .8, x + r * 1.6, y + r * .8), 120, 240, fill=BK, width=max(2, r // 14))
def hoop(d, x, y, s=1.0):
    d.rounded_rectangle((x - 170 * s, y - 230 * s, x + 170 * s, y), 12, fill=(235, 240, 245), outline=BK, width=7); d.rectangle((x - 65 * s, y - 130 * s, x + 65 * s, y - 25 * s), outline=(210, 40, 40), width=8)
    d.ellipse((x - 80 * s, y - 12 * s, x + 80 * s, y + 26 * s), outline=(240, 90, 30), width=12)
    for i in range(6): d.line((x - 70 * s + i * 28 * s, y + 22 * s, x - 42 * s + i * 17 * s, y + 120 * s), fill=WHITE, width=5)
def vine(d, x, y, ex, ey, w=26, t=0):
    L = math.hypot(ex - x, ey - y); n = max(4, int(L / (w * .62)))
    for i in range(n + 1):
        f = i / n; px = x + (ex - x) * f + math.sin(i * 1.9) * w * .18 + math.sin(f * 5 + t * 3) * w * .25 * f; py = y + (ey - y) * f; r = w * (.62 - .16 * f)
        d.ellipse((px - r, py - r * .85, px + r, py + r * .85), fill=(44, 31, 22) if i % 2 else (28, 19, 13), outline=(8, 6, 4), width=3)
    for k in (-1, 0, 1): d.line((ex, ey, ex + k * w * .5, ey + w * 1.1), fill=(28, 19, 13), width=5)
def pit(x, sc, side=1, fb=None): return sp(x, FB if fb is None else fb, sc, 450 + side * 138, 632)
def VW(img, x, sc=0.68, both=False, vl=360, t=0, fb=None, hair=True, sway=14, ang=None, **kw):
    fb = FB if fb is None else fb
    if both:
        im = ch('vw', arm_up=True, **kw); fl = im.transpose(Image.FLIP_LEFT_RIGHT); im = im.copy(); im.paste(fl.crop((0, 0, 322, 1100)), (0, 0)); put(img, im, x, fb, sc); d = ImageDraw.Draw(img)
    else: d = P(img, 'vw', x, sc, fb=fb, arm_up=kw.pop('arm_up', True), **kw)
    a, b, S = sp(x, fb, sc, 450, 512); d.ellipse((a - 32 * S, b - 16 * S, a + 32 * S, b + 22 * S), fill=HR)
    if hair:
        for s_ in ((-1, 1) if both else (1,)):
            a, b, S = pit(x, sc, s_, fb); q = math.sin(t * 2.2 + s_) * sway; vine(d, a, b, a + s_ * 34 * S + q, b + vl * S, 40 * S, t)
    return d
def SC(img, x, sc=0.5, fb=None, up=False, angle=0, **kw):
    fb = FB if fb is None else fb; tmp = Image.new('RGBA', (W, H), (0, 0, 0, 0)); cx, cy = 540, 1500; put(tmp, ch('sc', arm_up=up, **kw), cx, cy, sc); d = ImageDraw.Draw(tmp)
    a, b, S = sp(cx, cy, sc, 450, 140)
    for i in range(9):
        q = math.radians(200 + i * 17.5); L = (120 + (i % 3) * 22) * S; pts = [(a + math.cos(q) * L * f, b + math.sin(q) * L * f + 26 * S * f * f) for f in (0, .4, .75, 1)]; d.line(pts, fill=BK, width=max(4, int(26 * S)), joint='curve'); d.line(pts, fill=(48, 34, 25), width=max(2, int(15 * S)), joint='curve')
    d.ellipse((a - 62 * S, b - 26 * S, a + 62 * S, b + 46 * S), fill=HR)
    for s_ in (-1, 1):
        for j in range(2): xx = a + s_ * (196 + j * 22) * S; d.line((xx, b + 170 * S, xx + s_ * 6 * S, b + 440 * S), fill=BK, width=max(4, int(22 * S))); d.line((xx, b + 170 * S, xx + s_ * 6 * S, b + 434 * S), fill=(48, 34, 25), width=max(2, int(13 * S)))
    e, f, S = sp(cx, cy, sc, 450, 512); d.ellipse((e - 30 * S, f - 16 * S, e + 30 * S, f + 20 * S), fill=HR)
    if angle: tmp = tmp.rotate(angle, center=(cx, cy - 480 * S), resample=Image.BICUBIC)
    img.alpha_composite(tmp.crop((0, 400, W, 1700)).resize((W, 1300)), (0, 0)) if False else img.paste(tmp, (int(x - cx), int(fb - cy)), tmp)
    return ImageDraw.Draw(img)
def hand(x, sc, fb, side=1): return sp(x, fb, sc, 450 + 140, 330)
def swinger(img, vx, vsc, t, t0, per=2.4, sc=0.3, both=True, side=1, fb=1660):
    q = ((t - t0) % per) / per; th = math.radians(-58 + 116 * ease_io(q)); d = VW(img, vx, vsc, both=both, hair=False, mouth='smug', fb=fb)
    a, b, S = pit(vx, vsc, side, fb); L = 300 * S; ex, ey = a + math.sin(th) * L * side * -1, b + math.cos(th) * L
    vine(d, a, b, ex, ey, 40 * S, 0); hx, hy, s2 = hand(540, sc, 1500); d = SC(img, ex - (hx - 540), sc, fb=ey + (1500 - hy), up=True, mouth='laugh', angle=0); return d, ex, ey, q
def frame(t):
    si = scene_at(t); S_ = SCENES[si]; k = S_['k']
    img = BG[k].copy(); d = ImageDraw.Draw(img)
    if k == 'intro':
        if t < 2.7: d = VW(img, 540, 0.7, both=True, t=t, vl=430, mouth='smile'); label(d, "WEMBY'S ARMPIT HAIR", WHITE, 860, 82)
        else: hoop(d, 900, 1000, .7); swinger(img, 420, 0.68, t, 2.7, both=True); d = ImageDraw.Draw(img); label(d, "TEAMMATES SWING ON IT", WHITE, 830, 78)
    elif k == 'ask':
        n = t > T(1) + 3.2; v = min(1, max(0, (t - T(1) - 3.2) / .5)); d = VW(img, 400, 0.68, t=t, vl=40 + 400 * v, hair=n, mouth='o', eyes='wide' if n else 'normal'); bubble(d, 780, 1010, 420, 100, "COACH?", 64) if not n else label(d, "THE CURTAIN FELL OUT", WHITE, 860, 80)
    elif k == 'long':
        d = VW(img, 400, 0.7, t=t, vl=430, mouth='flat'); a, b, S = pit(400, .7); x = a + 130; y1 = b + 430 * S; d.rectangle((x, b, x + 56, y1), fill=(250, 210, 50), outline=BK, width=5)
        for i in range(17): yy = b + (y1 - b) * i / 16; d.line((x, yy, x + (34 if i % 4 == 0 else 18), yy), fill=BK, width=4)
        text(d, (x + 180, (b + y1) / 2), "4 FT", F(FL, 110), stroke=10); label(d, "MEASURED IT TWICE", WHITE, 860, 80)
    elif k == 'smell':
        n = sum(t > T(3) + a for a in (.9, 1.8)); vine(d, 540, 1000, 540, 1700, 120, t)
        if n == 2: stink(d, 250, 1400, t); stink(d, 830, 1400, t)
        label(d, ["THICK", "BRAIDED", "OLD GYM BAG"][n], WHITE, 880, 92)
    elif k == 'quiet':
        for i, c_ in enumerate(('p2', 'p3')): d = P(img, c_, 190 + i * 250, 0.46, mouth='flat', eyes='side_r')
        d = VW(img, 800, 0.62, t=t, mouth='smile'); label(d, "NOBODY SAID A WORD", WHITE, 860, 80)
    elif k == 'stuck': hoop(d, 850, 1090, .8); f = 1640 + int(18 * math.sin(t * 6)); d = SC(img, 400, .5, fb=f, up=True, mouth='yell', eyes='wide'); bb(d, 640, 1330, 42); label(d, "STUCK IN THE AIR", WHITE, 830, 84)
    elif k == 'grab':
        n = int(t >= T(7)); d = VW(img, 330, 0.68, hair=False, fb=1680, mouth='o', eyes='side_r'); a, b, S = pit(330, .68, 1, 1680); hx, hy, _ = hand(540, .34, 1500); ex, ey = a + 210, b + 190 * S; vine(d, a, b, ex, ey, 40 * S, 0); d = SC(img, ex - (hx - 540), .34, fb=ey + 1500 - hy + (0 if n else 14 * math.sin(t * 14)), up=True, mouth='laugh' if n else 'yell', eyes='wide'); label(d, "IT HELD" if n else "THE ONLY THING IN REACH", WHITE, 830, 78)
    elif k == 'swing':
        q = t - T(8); hoop(d, 880 + (8 * math.sin(t * 50) if q > 3 else 0), 1060, .8)
        if q < 2.2: swinger(img, 400, 0.66, t, T(8), per=2.2, both=False); d = ImageDraw.Draw(img); label(d, "LIKE TARZAN", WHITE, 800, 86)
        else:
            d = VW(img, 230, 0.6, t=t, mouth='laugh', sway=60); hx, hy, _ = hand(540, .4, 1500); d = SC(img, 850 - (hx - 540), .4, fb=1080 + 1500 - hy, up=True, mouth='yell'); bb(d, 862, 1050, 38)
            if q > 2.9: burst(d, 560, 1180, 1.7, "BOOM")
            label(d, "THE BACKBOARD SHOOK", WHITE, 800, 80)
    elif k == 'silent':
        for i, c_ in enumerate(('p2', 'tr', 'p3')): d = P(img, c_, 190 + i * 350, 0.52, mouth='o', eyes='wide')
        label(d, "TOTAL SILENCE", WHITE, 880, 88)
    elif k == 'line':
        d = VW(img, 190, 0.6, t=t, mouth='smug')
        for i, c_ in enumerate(('p3', 'p2')): d = P(img, c_, 930 - i * 200, 0.42, mouth='laugh', eyes='side_l')
        d = SC(img, 520, .42, mouth='laugh', eyes='side_l'); label(d, "NO CUTTING", WHITE, 860, 88)
    elif k == 'off':
        n = int(t >= T(12)); hoop(d, 540, 960, .6)
        if not n: d.rounded_rectangle((200, 1130, 880, 1700), 16, fill=WHITE, outline=BK, width=10); text(d, (540, 1210), "PLAYBOOK", F(FA, 74), fill=BK, stroke=0); text(d, (540, 1330), "PLAY 1: PIT LEFT", F(FA, 62), fill=(200, 30, 40), stroke=0); text(d, (540, 1440), "PLAY 2: PIT RIGHT", F(FA, 62), fill=(200, 30, 40), stroke=0); text(d, (540, 1570), "THERE IS NO PLAY 3", F(FA, 54), fill=BK, stroke=0)
        else:
            r = int((t - T(12)) / 1.6) % 2; swinger(img, 540, 0.64, t, T(12), per=1.6, side=1 if r else -1); d = ImageDraw.Draw(img); a, b, S = pit(540, .64, -1 if r else 1, 1660); vine(d, a, b, a + (-30 if r else 30), b + 330 * S, 40 * S, t); label(d, "RIGHT SIDE" if r else "LEFT SIDE", WHITE, 800, 84)
    elif k == 'def':
        d = VW(img, 330, 0.68, hair=False, mouth='smug', eyes='side_r'); a, b, S = pit(330, .68); ex, ey = a + 120, b + 380 * S; vine(d, a, b, ex, ey, 40 * S, 0); q = ((t - T(13)) % 1.8) / 1.8; d = P(img, 'df', 820, 0.46, fb=1700 + int(150 * q), mouth='yell', eyes='wide', arm_up=True)
        for i in range(7): z = (t * .9 + i / 7) % 1; x = a + (ex - a) * z + (22 if i % 2 else -22); y = b + (ey - b) * z; d.ellipse((x - 10, y, x + 10, y + 26), fill=(170, 215, 250), outline=(90, 130, 180), width=2)
        label(d, "WAY TOO SWEATY", WHITE, 860, 86)
    elif k == 'row':
        q = min(1, (t - T(14)) / 1.9)
        for r_ in range(3):
            y = 1330 + r_ * 130; d.rectangle((0, y, W, y + 130), fill=(60 + r_ * 12, 60 + r_ * 12, 74 + r_ * 12)); [d.rounded_rectangle((20 + i * 180, y - 60, 160 + i * 180, y + 60), 18, fill=(150, 40, 50), outline=BK, width=5) for i in range(6)]
        d = P(img, 'df2', 60 + q * 560, 0.44, fb=1960 - q * 560, angle=-70 * q, mouth='yell', eyes='wide')
        if q == 1: burst(d, 820, 1180, 1.5, "ROW 3")
        label(d, "STILL SLIDING", WHITE, 860, 88)
    elif k == 'rule':
        n = int(t >= T(16)); m = n and t > T(16) + 2.3; d = P(img, 'ref', 220, 0.5, mouth='o' if m else 'flat'); d.rectangle((420, 1120, 1010, 1700), fill=(250, 246, 232), outline=(150, 30, 40), width=16); text(d, (715, 1200), "RULE BOOK", F(FA, 64), fill=(150, 30, 40), stroke=0)
        if n:
            for i in range(3): text(d, (715, 1300 + i * 70), f"RIM RULE {i + 1}", F(FA, 48), fill=BK, stroke=0)
        if m: text(d, (715, 1580), "PITS: ???", F(FA, 84), fill=(30, 150, 60), stroke=0)
        label(d, "NOTHING ABOUT PITS" if m else "CHECKING THE RULES", WHITE, 880, 82)
    elif k == 'wash':
        n = sum(t > T(17) + a for a in (2.1, 3.1)); d = VW(img, 360, 0.68, t=t, mouth='smile', eyes='sleep' if n < 2 else 'normal'); d = P(img, 'tr', 850, 0.46, mouth='smile'); a, b, S = pit(360, .68)
        if n < 2:
            for i in range(9): z = (t * .5 + i / 9) % 1; x = a + 40 + math.sin(i * 2.4) * 70; y = b + 330 * S * (1 - z) + 20; r = 14 + i % 3 * 8; d.ellipse((x - r, y - r, x + r, y + r), fill=(225, 242, 252) if n == 0 else (250, 215, 235), outline=WHITE, width=4)
        label(d, ["WASH", "CONDITION", "CHECK THE KNOTS"][n], WHITE, 860, 92)
    elif k == 'deo':
        d = VW(img, 400, 0.7, t=t, mouth='smile'); y = 1330 + 26 * math.sin(t * 9); d.rounded_rectangle((720, y, 880, y + 290), 24, fill=(60, 150, 210), outline=BK, width=7); d.rounded_rectangle((735, y - 70, 865, y + 10), 30, fill=WHITE, outline=BK, width=6); text(d, (800, y + 110), "FRESH", F(FA, 54), stroke=4); text(d, (800, y + 190), "PIT", F(FA, 60), stroke=4); label(d, "DEODORANT", (140, 210, 255), 860, 92)
    elif k == 'crash':
        q = t - T(19); p = min(1, max(0, q - 1.0) / 1.2)
        def mascot(x, fb):
            d = ImageDraw.Draw(img); d.rounded_rectangle((x - 95, fb - 300, x + 95, fb), 70, fill=(150, 110, 70), outline=BK, width=8); d.ellipse((x - 130, fb - 520, x + 130, fb - 270), fill=(165, 122, 80), outline=BK, width=8)
            for s_ in (-1, 1): d.polygon([(x + s_ * 110, fb - 450), (x + s_ * 150, fb - 620), (x + s_ * 40, fb - 510)], fill=(165, 122, 80), outline=BK); d.ellipse((x + s_ * 50 - 30, fb - 450, x + s_ * 50 + 30, fb - 385), fill=WHITE, outline=BK, width=4); d.ellipse((x + s_ * 50 - 10, fb - 428, x + s_ * 50 + 10, fb - 406), fill=BK)
            d.ellipse((x - 50, fb - 380, x + 50, fb - 310), fill=(215, 180, 140), outline=BK, width=5); d.ellipse((x - 18, fb - 378, x + 18, fb - 352), fill=BK)
        mascot(880, 1800); d = VW(img, 260, 0.62, t=t, sway=70, mouth='o', eyes='wide'); d = SC(img, 420 + p * 330, .4, fb=1560 + p * 90, up=True, mouth='yell', eyes='wide', angle=-60 * p)
        if p == 1: burst(d, 830, 1330, 1.8, "CRASH")
        label(d, "SORRY, MASCOT" if p == 1 else "TOO SLIPPERY", WHITE, 830, 86)
    elif k == 'ban': d = VW(img, 290, 0.62, t=t, mouth='smile'); d.rounded_rectangle((660, 1260, 820, 1550), 24, fill=(60, 150, 210), outline=BK, width=7); d.rounded_rectangle((675, 1190, 805, 1270), 30, fill=WHITE, outline=BK, width=6); d.ellipse((540, 1170, 940, 1570), outline=(220, 30, 40), width=34); d.line((600, 1230, 880, 1510), fill=(220, 30, 40), width=34); label(d, "BANNED IN SAN ANTONIO", WHITE, 860, 80)
    elif k == 'outro': d = VW(img, 540, 0.58, both=True, t=t, mouth='smug'); vote2(d, "ARE THE SPURS UNBEATABLE?", "YES", "GROSS")
