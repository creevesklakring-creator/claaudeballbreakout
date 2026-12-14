T = lambda i: SENT[i][0]
BB = (20, 70, 170); BR = (198, 12, 48); BK = (20, 20, 20); PR_ = (170, 20, 30)
CHARS['ja'] = player('17', (235, 200, 175), BB, numcol=WHITE, stroke=BR, pants=WHITE, hair=(62, 42, 26), style='swoop', beard='full', big=True)
CHARS['anc'] = civ((225, 190, 165), hair=(40, 30, 20), style='short', outfit='suit')
CHARS['anc2'] = civ((150, 100, 70), hair=(25, 18, 12), style='swoop', outfit='suit')
CHARS['fan'] = civ((225, 185, 155), hair=(90, 60, 35), style='short', beard='stubble', outfit='shirt')
CHARS['fan2'] = civ((120, 80, 56), hair=(20, 15, 10), style='short', outfit='shirt')
CHARS['dj'] = civ((230, 195, 170), hair=(120, 90, 60), style='balding', outfit='polo')
SCENES = [dict(k='intro', t=0.0, title='THE MINISTRY OF JOSH'), dict(k='wake', t=T(1), title='MONDAY IN BUFFALO'), dict(k='bill', t=T(3), title='THE BILLBOARDS'),
 dict(k='news', t=T(4), title='STATE TV'), dict(k='gb', t=T(6), title='GREEN BAY'), dict(k='party', t=T(8), title='40 TO 37'),
 dict(k='statue', t=T(11), title='THE STATUE'), dict(k='fired', t=T(12), title='BUT WHAT IF'), dict(k='honest', t=T(13), title='HONEST TV'),
 dict(k='reel', t=T(17), title='THE TURNOVER REEL'), dict(k='radio', t=T(19), title='SPORTS RADIO'), dict(k='storm', t=T(21), title='BILLS MAFIA'),
 dict(k='back', t=T(22), title='THE NEXT MORNING'), dict(k='outro', t=T(23), title='YOU DECIDE')]
ST = stadium(BB, BR)
def studio_bg(col=PR_):
    im = grad((40, 20, 25), (90, 30, 40)); d = ImageDraw.Draw(im)
    d.rectangle((0, 1450, W, H), fill=(60, 40, 40)); d.rectangle((140, 1500, 940, 1640), fill=(120, 80, 60), outline=BK, width=6)
    for x in (120, 960): d.rectangle((x - 30, 700, x + 30, 1450), fill=col)
    return im
def honest_bg():
    im = grad((200, 205, 215), (230, 232, 238)); d = ImageDraw.Draw(im)
    d.rectangle((0, 1450, W, H), fill=(150, 150, 160)); d.rectangle((140, 1500, 940, 1640), fill=(240, 240, 245), outline=BK, width=6); return im
def street_bg():
    im = grad((140, 190, 240), (210, 230, 250)); d = ImageDraw.Draw(im)
    for i, x in enumerate((0, 260, 560, 820)): d.rectangle((x, 900 - i % 2 * 120, x + 240, 1600), fill=(150 + i * 10, 140, 130), outline=BK, width=4)
    d.rectangle((0, 1600, W, H), fill=(110, 110, 115)); return im
def radio_bg():
    im = grad((30, 30, 40), (60, 60, 75)); d = ImageDraw.Draw(im); d.rectangle((0, 1500, W, H), fill=(50, 45, 45))
    d.rectangle((560, 1380, 1000, 1520), fill=(80, 80, 90), outline=BK, width=6); d.rounded_rectangle((300, 820, 780, 920), 20, fill=(200, 30, 40)); text(d, (540, 870), "ON AIR", F(FA, 56), fill=WHITE, stroke=0); return im
SD_ = studio_bg(); HN = honest_bg(); SR = street_bg(); RD = radio_bg()
BG = {s['k']: (SD_ if s['k'] in ('wake', 'news', 'back') else HN if s['k'] in ('fired', 'honest', 'reel', 'storm') else SR if s['k'] in ('bill', 'party', 'statue') else RD if s['k'] == 'radio' else ST) for s in SCENES}
def billboard(d, x, y, w, h, txt, sub=''):
    d.rectangle((x - w / 2, y - h / 2, x + w / 2, y + h / 2), fill=BB, outline=BK, width=8)
    d.line((x, y + h / 2, x, y + h / 2 + 220), fill=(90, 90, 90), width=18)
    text(d, (x, y - (20 if sub else 0)), txt, F(FA, 54), fill=WHITE, stroke=4)
    if sub: text(d, (x, y + 50), sub, F(FA, 34), fill=(255, 220, 60), stroke=3)
def screen(d, x0, y0, x1, y1, col=(30, 30, 40)):
    d.rectangle((x0, y0, x1, y1), fill=col, outline=BK, width=8)
def violin(d, x, y, t):
    d.ellipse((x - 50, y - 70, x + 50, y + 70), fill=(150, 80, 30), outline=BK, width=4); d.line((x, y - 70, x, y - 170), fill=BK, width=8)
    a = math.sin(t * 6) * 0.4; d.line((x - 120, y - 40 + 60 * a, x + 120, y - 40 - 60 * a), fill=(220, 200, 160), width=6)
def A2(img, x, sc=0.6, fb=None, **kw):
    fb = FB if fb is None else fb; d = P(img, 'anc2', x, sc, fb=fb, **kw); return d
def frame(t):
    si = scene_at(t); S_ = SCENES[si]; k = S_['k']
    img = BG[k].copy(); d = ImageDraw.Draw(img)
    if k == 'intro':
        d = P(img, 'ja', 540, 0.64, mouth='smug', arm_up=True); label(d, "JOSH ALLEN: STATE TV", WHITE, 880, 80)
    elif k == 'wake':
        n = int(t >= T(2)); d = P(img, 'anc', 540, 0.6, mouth='smile')
        label(d, ["EVERY MONDAY IN BUFFALO", "THE MINISTRY WAKES UP"][n], WHITE, 880, 76)
    elif k == 'bill':
        billboard(d, 540, 1150, 760, 330, "SUPREME LEADER", "JOSH ALLEN"); d = P(img, 'fan', 280, 0.44, mouth='o', eyes='wide'); d = P(img, 'fan2', 820, 0.44, mouth='o')
        label(d, "BILLBOARDS ON EVERY HIGHWAY", WHITE, 880, 70)
    elif k == 'news':
        n = int(t >= T(5)); d = P(img, 'anc', 330, 0.56, mouth='smile'); d = A2(img, 760, 0.56, mouth='smile')
        if n == 0: label(d, "EVERY ANCHOR, SAME SCRIPT", WHITE, 880, 74)
        else: bubble(d, 540, 990, 700, 100, "GREATEST QB IN HISTORY", 46)
    elif k == 'gb':
        n = int(t >= T(7)); d = P(img, 'ja', 540, 0.6, mouth='o' if n == 0 else 'smug')
        if n == 0: counter(d, "DOWN 17 IN GREEN BAY", (255, 220, 60), 900)
        else: label(d, "\"A STRATEGIC WARM UP\"", WHITE, 880, 78)
    elif k == 'party':
        n = sum(t >= T(i) for i in (9, 10)); d = P(img, 'fan', 300, 0.5, mouth='laugh', arm_up=True); d = P(img, 'fan2', 780, 0.5, mouth='laugh', arm_up=True)
        flag(d, 540, 1150, t); flag(d, 200, 1100, t, 1)
        label(d, ["BILLS WIN 40 TO 37", "PARADES ON MAIN STREET", "FREE WINGS FOR EVERYBODY"][n], WHITE, 880, 74)
    elif k == 'statue':
        d = P(img, 'ja', 540, 0.6, mouth='smug', arm_up=True)
        img2 = img.copy(); ov = Image.new('RGBA', img.size, (255, 230, 120, 0)); img.alpha_composite(Image.new('RGBA', img.size, (255, 225, 90, 70)))
        d = ImageDraw.Draw(img); d.rectangle((300, 1820, 780, 1900), fill=(240, 220, 150), outline=BK, width=5); label(d, "A STATUE MADE OF BUTTER", WHITE, 880, 74)
    elif k == 'fired':
        d = P(img, 'anc', 540, 0.6, mouth='o', eyes='wide'); d.rectangle((640, 1350, 920, 1550), fill=(160, 120, 80), outline=BK, width=6); text(d, (780, 1450), "FIRED", F(FA, 48), fill=(210, 30, 40), stroke=0)
        label(d, "THE PROPAGANDA TEAM IS FIRED", WHITE, 880, 66)
    elif k == 'honest':
        n = sum(t >= T(i) for i in (14, 15, 16)); d = A2(img, 540, 0.6, mouth='flat' if n < 2 else 'o', eyes='wide' if n >= 2 else None)
        if n == 0: label(d, "AN HONEST ANCHOR", WHITE, 880, 80)
        elif n == 1: bubble(d, 540, 990, 700, 100, "BILLS WERE DOWN 17", 52)
        else: label(d, ["SOMEBODY GASPS", "NOBODY EVER SAID THAT"][n - 2], WHITE, 880, 78)
    elif k == 'reel':
        n = int(t >= T(18)); screen(d, 140, 1000, 940, 1500); d = P(img, 'ja', 540, 0.34, fb=1480, mouth='o', eyes='wide')
        text(d, (540, 1060), "TURNOVER REEL", F(FA, 48), fill=(255, 80, 80), stroke=3)
        if n: violin(d, 900, 1700, t); text(d, (540, 1440), "INT", F(FA, 70), fill=(255, 80, 80), stroke=4)
        label(d, ["THE HIGHLIGHTS ARE GONE", "SLOW MOTION, SAD VIOLIN"][n], WHITE, 880, 72)
    elif k == 'radio':
        n = int(t >= T(20)); d = P(img, 'dj', 400, 0.58, mouth='o')
        if n == 0: label(d, "THE FORBIDDEN QUESTION", WHITE, 880, 74)
        else: bubble(d, 540, 990, 700, 100, "IS HE ACTUALLY BETTER?", 46)
    elif k == 'storm':
        x = 1000 - (t - T(21)) * 220; d = A2(img, 300, 0.54, mouth='o', eyes='wide'); d = P(img, 'fan', max(560, x), 0.54, mouth='yell'); d = P(img, 'fan2', max(800, x + 240), 0.54, mouth='yell')
        label(d, "BILLS MAFIA UNPLUGS THE CAMERA", WHITE, 880, 66)
    elif k == 'back':
        billboard(d, 540, 1200, 940, 420, "SUPREME LEADER", "TWICE AS BIG"); label(d, "THE BILLBOARDS ARE BACK", WHITE, 880, 74)
    elif k == 'outro':
        d = P(img, 'ja', 330, 0.58, mouth='smug'); vote2(d, "STILL THE FACE OF THE NFL?", "YES", "NO")
