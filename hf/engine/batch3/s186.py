T = lambda i: SENT[i][0]
TR = (213, 10, 10); TP = (180, 170, 160); BK = (20, 20, 20); TS = (105, 68, 46)
CHARS['tez'] = dict(player('', TS, TS, numcol=TS, stroke=TS, pants=(250, 250, 250), hair=(15, 10, 8), style='short', beard='stubble', trim=TS), bball=True)
CHARS['tezj'] = player('', TS, TR, numcol=WHITE, stroke=BK, pants=TP, hair=(15, 10, 8), style='short', beard='stubble')
CHARS['bm'] = player('', (235, 200, 175), TR, numcol=WHITE, stroke=BK, pants=TP, hair=(110, 75, 45), style='short', beard='full')
CHARS['tb'] = coach((110, 72, 50), TR, hair=(170, 170, 170), style='short', beard='full')
CHARS['cb'] = player('', (190, 140, 100), (30, 60, 150), numcol=WHITE, stroke=BK, pants=WHITE, hair=(30, 20, 12), style='short')
CHARS['fan'] = civ((225, 190, 165), hair=(120, 80, 40), style='short', outfit='shirt')
CHARS['fan2'] = civ((150, 100, 70), hair=(20, 15, 10), style='short', outfit='polo')
CHARS['ff'] = civ((215, 175, 145), hair=(60, 45, 30), style='short', outfit='polo')
SCENES = [dict(k='intro', t=0.0, title='TIGHTY WHITIES'), dict(k='couch', t=T(1), title='OFF DAY IN TAMPA'), dict(k='vid', t=T(2), title='THE VIDEO'),
 dict(k='climb', t=T(4), title='DOWNTOWN'), dict(k='phones', t=T(5), title='THE SIDEWALK'), dict(k='heli', t=T(6), title='TENTH FLOOR'),
 dict(k='baker', t=T(7), title='BAKER MAYFIELD'), dict(k='wave', t=T(8), title='TWENTIETH FLOOR'), dict(k='bowles', t=T(10), title='TODD BOWLES'),
 dict(k='top', t=T(11), title='THE TOP'), dict(k='habit', t=T(12), title='A HABIT'), dict(k='fire', t=T(16), title='FIRE DEPARTMENT'),
 dict(k='grip', t=T(17), title='THE GRIP'), dict(k='sq', t=T(19), title='DEFENDERS'), dict(k='rule', t=T(20), title='ONE RULE'),
 dict(k='outro', t=T(24), title='YOU DECIDE')]
ST = stadium(TR, TP); LR = lockerroom(TR)
def city_bg():
    im = grad((120, 180, 240), (200, 230, 250)); d = ImageDraw.Draw(im)
    for i, (x, h) in enumerate(((0, 700), (180, 1000), (800, 900), (930, 650))):
        d.rectangle((x, H - h - 200, x + 170, H), fill=(140 + i * 10, 150 + i * 8, 165))
    d.rectangle((300, 380, 780, H), fill=(110, 120, 135), outline=BK, width=6)
    for r in range(18):
        for c in range(5): d.rectangle((330 + c * 92, 420 + r * 82, 390 + c * 92, 470 + r * 82), fill=(170, 210, 240))
    d.rectangle((0, 1820, W, H), fill=(90, 90, 95)); return im
def street_bg():
    im = grad((120, 180, 240), (200, 230, 250)); d = ImageDraw.Draw(im)
    d.rectangle((0, 300, 520, 1700), fill=(120, 130, 145), outline=BK, width=5)
    for r in range(15):
        for c in range(4): d.rectangle((30 + c * 120, 340 + r * 88, 110 + c * 120, 400 + r * 88), fill=(170, 210, 240))
    d.rectangle((0, 1700, W, H), fill=(170, 170, 170)); d.rectangle((0, 1880, W, H), fill=(80, 80, 85)); return im
def home_bg():
    im = grad((240, 225, 200), (250, 240, 225)); d = ImageDraw.Draw(im); d.rectangle((0, 1600, W, H), fill=(150, 110, 70))
    d.rectangle((700, 900, 1000, 1200), fill=(170, 220, 250), outline=BK, width=6); d.ellipse((820, 960, 920, 1060), fill=(255, 220, 80)); return im
CB_ = city_bg(); SB_ = street_bg(); HM = home_bg()
BG = {s['k']: (CB_ if s['k'] in ('intro', 'climb', 'heli', 'wave', 'top', 'habit') else SB_ if s['k'] in ('phones', 'baker', 'bowles', 'fire') else HM if s['k'] in ('couch', 'vid') else LR if s['k'] == 'rule' else ST) for s in SCENES}
def phone(d, x, y, s=1.0, lit=True):
    d.rounded_rectangle((x - 40 * s, y - 70 * s, x + 40 * s, y + 70 * s), int(12 * s), fill=(30, 30, 35), outline=BK, width=4)
    if lit: d.rectangle((x - 32 * s, y - 60 * s, x + 32 * s, y + 55 * s), fill=(140, 200, 250))
def heli(d, x, y, t):
    d.ellipse((x - 130, y - 60, x + 110, y + 60), fill=(240, 240, 245), outline=BK, width=6); d.rectangle((x + 100, y - 12, x + 260, y + 8), fill=(240, 240, 245), outline=BK, width=4)
    d.ellipse((x - 100, y - 40, x - 20, y + 20), fill=(150, 200, 240), outline=BK, width=4); w = 200 * abs(math.cos(t * 20))
    d.line((x - w, y - 80, x + w, y - 80), fill=BK, width=8); d.line((x, y - 60, x, y - 80), fill=BK, width=8)
    text(d, (x - 10, y + 25), "NEWS", F(FA, 34), fill=(210, 30, 40), stroke=0)
def megaphone(d, x, y):
    d.polygon([(x, y - 20), (x + 110, y - 60), (x + 110, y + 60), (x, y + 20)], fill=(250, 250, 250), outline=BK); d.rectangle((x - 30, y - 20, x, y + 20), fill=(210, 30, 40), outline=BK)
def climber(img, x, fb, sc, t, **kw):
    d = P(img, 'tez', x, sc, fb=fb, arm_up=True, **kw); return d
def frame(t):
    si = scene_at(t); S_ = SCENES[si]; k = S_['k']
    img = BG[k].copy(); d = ImageDraw.Draw(img)
    if k == 'intro':
        d = climber(img, 540, 1700, 0.5, t, mouth='laugh'); label(d, "TEZ JOHNSON: SKYSCRAPERS", WHITE, 880, 72)
    elif k == 'couch':
        d = P(img, 'tezj', 400, 0.62, mouth='smile'); couch(d, 400, 1700, 700); label(d, "AN OFF DAY IN TAMPA", WHITE, 880, 80)
    elif k == 'vid':
        n = int(t >= T(3)); d = P(img, 'tezj', 400, 0.62, mouth='o', eyes='wide'); phone(d, 620, 1380, 1.2)
        if n == 0: label(d, "A GUY CLIMBING, NO ROPES", WHITE, 880, 74)
        else: counter(d, "WATCHED 40 TIMES", (255, 220, 60), 900)
    elif k == 'climb':
        p = min(1, (t - T(4)) / (T(5) - T(4))); d = climber(img, 540, 1820 - p * 500, 0.46, t, mouth='smile')
        label(d, ["TIGHTY WHITIES, CLIMBING SHOES", "AND UP HE WENT"][int(p > 0.5)], WHITE, 880, 68)
    elif k == 'phones':
        d = P(img, 'fan', 330, 0.56, mouth='o', eyes='wide'); d = P(img, 'fan2', 780, 0.56, mouth='laugh')
        phone(d, 430, 1350); phone(d, 880, 1350); label(d, "PHONES OUT", WHITE, 880, 84)
    elif k == 'heli':
        d = climber(img, 540, 1650, 0.42, t, mouth='smile'); heli(d, 820, 1250, t); counter(d, "FLOOR 10", (255, 220, 60), 900)
    elif k == 'baker':
        d = P(img, 'bm', 640, 0.62, mouth='yell'); megaphone(d, 760, 1280)
        bubble(d, 540, 990, 640, 100, "TEZ! PRACTICE AT NINE!", 46)
    elif k == 'wave':
        n = int(t >= T(9)); d = climber(img, 540, 1650 - (t - T(8)) * 40, 0.42, t, mouth='laugh')
        label(d, ["HE WAVED", "HE KEPT CLIMBING"][n], WHITE, 880, 84)
    elif k == 'bowles':
        d = P(img, 'tb', 540, 0.56, mouth='flat', angle=18); car(d, 540, 1760, s=2.2); label(d, "HEAD ON THE STEERING WHEEL", WHITE, 880, 70)
    elif k == 'top':
        n = int(t >= T(11) + 2.0); d = climber(img, 540, 1500, 0.4, t, mouth='laugh'); phone(d, 650, 1150, 0.8)
        label(d, ["SELFIE AT THE TOP", "BACK DOWN FOR LUNCH"][n], WHITE, 880, 78)
    elif k == 'habit':
        n = sum(t >= T(i) for i in (13, 14, 15)); d = climber(img, 540, 1700 - n * 100, 0.44, t, mouth='smile')
        label(d, ["IT BECAME A HABIT", "MONDAY: THE BANK TOWER", "TUESDAY: A HOTEL", "WEDNESDAY: A LIGHT POLE"][n], WHITE, 880, 74)
    elif k == 'fire':
        d = P(img, 'ff', 330, 0.56, mouth='smile'); d.rectangle((640, 1100, 920, 1330), fill=WHITE, outline=BK, width=6); d.line((780, 1330, 780, 1800), fill=(90, 90, 90), width=14)
        text(d, (780, 1180), "RESERVED", F(FA, 40), fill=(210, 30, 40), stroke=0); text(d, (780, 1260), "TEZ", F(FA, 56), fill=BK, stroke=0)
        label(d, "HIS OWN PARKING SPOT", WHITE, 880, 78)
    elif k == 'grip':
        n = int(t >= T(18)); d = P(img, 'tezj', 540, 0.62, mouth='laugh' if n else 'smile', arm_up=bool(n))
        if n: ball(img, 640, 1020, 0.7); d = ImageDraw.Draw(img); label(d, "CAUGHT WITH TWO FINGERS", WHITE, 880, 74)
        else: label(d, "NO MORE DROPS", WHITE, 880, 84)
    elif k == 'sq':
        d = P(img, 'cb', 330, 0.58, mouth='o', eyes='wide'); d = P(img, 'tezj', 790, 0.56, mouth='smug')
        bubble(d, 330, 990, 460, 100, "LIKE A SQUIRREL", 50)
    elif k == 'rule':
        n = sum(t >= T(i) for i in (21, 22, 23)); d = P(img, 'tb', 300, 0.56, mouth='flat'); d = P(img, 'tez', 790, 0.56, mouth='smug')
        d.rectangle((420, 1080, 660, 1300), fill=WHITE, outline=BK, width=6); text(d, (540, 1140), "RULE #1", F(FA, 40), fill=BK, stroke=0)
        if n >= 2: text(d, (540, 1230), "WEAR PANTS", F(FA, 36), fill=(210, 30, 40), stroke=0)
        if n == 3: bubble(d, 790, 990, 240, 100, "NO.", 60)
        else: label(d, ["ONE RULE", "CLIMB WHATEVER YOU WANT", "JUST WEAR PANTS"][n], WHITE, 880, 74)
    elif k == 'outro':
        d = climber(img, 540, 1880, 0.4, t, mouth='smug'); vote2(d, "CAN ANY CB STOP HIM?", "YES", "NO")
