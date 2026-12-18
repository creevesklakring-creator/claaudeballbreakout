T = lambda i: SENT[i][0]
NV = (12, 35, 64); TB = (75, 146, 219); RD = (200, 16, 46); BK = (20, 20, 20); GS = (236, 200, 176); GH = (122, 86, 52); GD = (210, 170, 60); MT = (170, 176, 188)
CHARS['gh'] = player('', GS, NV, numcol=WHITE, stroke=TB, pants=WHITE, hair=GH, style='swoop', beard='stubble', trim=TB)
CHARS['gk'] = civ(GS, hair=GH, style='swoop', beard='stubble', outfit='shirt'); CHARS['gk']['shirt'] = (40, 110, 60)
CHARS['bd'] = civ((120, 80, 58), hair=(24, 17, 12), style='short', beard='full', outfit='shirt')
CHARS['qb'] = player('', (226, 186, 158), NV, numcol=WHITE, stroke=TB, pants=WHITE, hair=(80, 56, 36), trim=TB); CHARS['ol'] = player('', (126, 84, 60), NV, numcol=WHITE, stroke=TB, pants=WHITE, hair=(24, 17, 12), beard='full', big=True, trim=TB)
CHARS['sf'] = player('', (206, 156, 124), (240, 240, 245), numcol=BK, stroke=(30, 90, 170), pants=(30, 90, 170), hair=(50, 36, 26), beard='stubble'); CHARS['rf'] = civ((224, 180, 150), hair=(110, 110, 114), style='short', outfit='ref')
CHARS['eq'] = civ((214, 166, 132), hair=(60, 44, 32), style='balding', beard='mustache', outfit='polo'); CHARS['fan'] = dict(civ((232, 194, 168), hair=(150, 90, 45), style='swoop', outfit='jersey'), shirt=TB, pants=(50, 56, 80), trim=NV)
SCENES = [dict(k='intro', t=0.0, title='SIR GUNNAR'), dict(k='fair', t=T(1), title='THE OFF WEEK'), dict(k='legs', t=T(3), title='TURKEY LEGS'), dict(k='joust', t=T(4), title='THE JOUSTING'), dict(k='back', t=T(5), title='HOOKED'),
 dict(k='cape', t=T(7), title='THE CAPE'), dict(k='mail', t=T(8), title='CHAIN MAIL'), dict(k='hark', t=T(11), title='THE HUDDLE'), dict(k='sir', t=T(13), title='GOOD SIR'), dict(k='knights', t=T(14), title='MY KNIGHTS'),
 dict(k='lance', t=T(15), title='THE STIFF ARM'), dict(k='flag', t=T(18), title='THE PENALTY'), dict(k='bow', t=T(19), title='THE CELEBRATION'), dict(k='sword', t=T(20), title='THE LOCKER'), dict(k='crowns', t=T(23), title='THE FANS'),
 dict(k='table', t=T(24), title='THE ROUND TABLE'), dict(k='outro', t=T(26), title='YOU DECIDE')]
ST = stadium(NV, TB); LR = lockerroom(NV)
FR = grad((120, 180, 240), (200, 230, 250)); d_ = ImageDraw.Draw(FR); d_.rectangle((0, 1300, W, H), fill=(96, 160, 70))
for i, c in enumerate(((200, 40, 50), (240, 200, 60), (40, 90, 170), (230, 230, 230))): x = 60 + i * 260; d_.polygon([(x, 1300), (x + 110, 1000), (x + 220, 1300)], fill=c, outline=BK); d_.line((x + 110, 1000, x + 110, 940), fill=BK, width=6); d_.polygon([(x + 110, 940), (x + 170, 960), (x + 110, 980)], fill=(200, 40, 50))
BG = {s['k']: (FR if s['k'] in ('fair', 'legs', 'joust', 'back', 'cape') else LR if s['k'] in ('sword', 'table') else ST) for s in SCENES}
def leg(d, x, y, s=1.0, a=0.0): d.ellipse((x - 70 * s, y - 50 * s, x + 70 * s, y + 50 * s), fill=(170, 100, 50), outline=BK, width=6); d.rectangle((x + 50 * s, y - 14 * s, x + 140 * s, y + 14 * s), fill=(245, 235, 215), outline=BK, width=5); d.ellipse((x + 125 * s, y - 26 * s, x + 160 * s, y + 4 * s), fill=(245, 235, 215), outline=BK, width=4); d.ellipse((x + 125 * s, y - 4 * s, x + 160 * s, y + 26 * s), fill=(245, 235, 215), outline=BK, width=4)
def mail(d, x, sc, fb=None):
    fb = FB if fb is None else fb; a, b, S = sp(x, fb, sc, 330, 600); c_, e, _ = sp(x, fb, sc, 570, 880)
    for yy in range(int(b), int(e), max(6, int(18 * S))):
        for xx in range(int(a), int(c_), max(6, int(18 * S))): d.ellipse((xx, yy, xx + 14 * S, yy + 14 * S), outline=MT, width=max(2, int(4 * S)))
def cape(d, x, sc, fb=None, t=0):
    fb = FB if fb is None else fb; a, b, S = sp(x, fb, sc, 300, 560); c_, e, _ = sp(x, fb, sc, 600, 1060); w = math.sin(t * 4) * 30 * S
    d.polygon([(a, b), (c_, b), (c_ + 60 * S + w, e), (a - 60 * S + w, e)], fill=(150, 20, 40), outline=BK)
def crown(d, x, y, s=1.0): d.polygon([(x - 70 * s, y), (x - 70 * s, y - 70 * s), (x - 35 * s, y - 30 * s), (x, y - 80 * s), (x + 35 * s, y - 30 * s), (x + 70 * s, y - 70 * s), (x + 70 * s, y)], fill=GD, outline=BK); [d.ellipse((x + k * 40 * s - 10 * s, y - 24 * s, x + k * 40 * s + 10 * s, y - 4 * s), fill=(200, 30, 50)) for k in (-1, 0, 1)]
def hcrown(d, x, sc, fb=None): a, b, S = sp(x, FB if fb is None else fb, sc, 450, 120); crown(d, a, b, S * 1.6)
def lance(d, x, y, L, a=0.0): d.line((x, y, x + L * math.cos(a), y + L * math.sin(a)), fill=(150, 100, 60), width=26); d.polygon([(x + L * math.cos(a), y + L * math.sin(a) - 24), (x + (L + 90) * math.cos(a), y + (L + 90) * math.sin(a)), (x + L * math.cos(a), y + L * math.sin(a) + 24)], fill=MT, outline=BK)
def frame(t):
    si = scene_at(t); S_ = SCENES[si]; k = S_['k']; u = t - S_['t']
    img = BG[k].copy(); d = ImageDraw.Draw(img)
    if k == 'intro': d = P(img, 'gh', 540, 0.62, mouth='smug'); mail(d, 540, .62); hcrown(d, 540, .62); ball(img, 860, 1600, 1.1, 30); d = ImageDraw.Draw(img); label(d, "RENAISSANCE FAIR ADDICT" if t > 2 else "GUNNAR HELM", WHITE, 880, 82)
    elif k == 'fair': n = int(t >= T(2)); d = P(img, 'bd', 260, 0.54, mouth='laugh', arm_up=True); d = P(img, 'gk', 800, 0.54, mouth='flat' if not n else 'o', eyes='side_l'); label(d, ["AN OFF WEEK", "JUST FOR THE TURKEY LEGS"][n], WHITE, 880, 84)
    elif k == 'legs': d = P(img, 'gk', 400, 0.6, mouth='laugh'); [leg(d, 780, 1460 + i * 110, .9) for i in range(min(4, 1 + int(u * 2.5)))]; counter(d, f"TURKEY LEGS: {min(4, 1 + int(u * 2.5))}", (255, 200, 80), 860, 620)
    elif k == 'joust':
        q = (u * .4) % 1; x1 = 120 + 400 * q; x2 = 960 - 400 * q
        for x, c in ((x1, (40, 90, 170)), (x2, (200, 40, 50))): d.rounded_rectangle((x - 90, 1400, x + 90, 1520), 30, fill=(140, 100, 70), outline=BK, width=6); d.ellipse((x - 40, 1300, x + 40, 1400), fill=MT, outline=BK, width=6); d.rectangle((x - 60, 1520, x - 40, 1640), fill=(140, 100, 70)); d.rectangle((x + 40, 1520, x + 60, 1640), fill=(140, 100, 70))
        lance(d, x1 + 40, 1340, 200, -.1); lance(d, x2 - 40, 1340, 200, math.pi + .1); d = P(img, 'gk', 540, 0.3, fb=1880, mouth='o', eyes='wide'); label(d, "SOMETHING CHANGED", WHITE, 880, 86)
    elif k == 'back': n = int(t >= T(6)); d = P(img, 'gk', 540, 0.6, mouth='smile', eyes='up'); label(d, ["THE NEXT WEEKEND", "AND THE NEXT"][n], WHITE, 880, 90)
    elif k == 'cape': d = ImageDraw.Draw(img); cape(d, 540, .62, t=t); d = P(img, 'gk', 540, 0.62, mouth='smug'); label(d, "HE BOUGHT A CAPE", WHITE, 880, 90)
    elif k == 'mail':
        n = sum(t >= T(i) for i in (9, 10)); d = P(img, 'gh', 540 if n < 2 else 380, 0.6, mouth='smug'); mail(d, 540 if n < 2 else 380, .6)
        if n >= 1: burst(d, 820, 1300, 1.2 + .2 * abs(math.sin(t * 8)), "CLANK")
        if n == 2: P(img, 'sf', 860, 0.5, angle=-8, mouth='o', eyes='wide'); d = ImageDraw.Draw(img)
        label(d, ["CHAIN MAIL UNDER THE PADS", "CLANK CLANK CLANK", "CAN'T STOP HIM"][n], WHITE, 880, 82)
    elif k in ('hark', 'sir', 'knights'):
        if k == 'knights': [P(img, 'ol', x, 0.42, fb=1900, mouth='o', eyes='side_l' if x > 540 else 'side_r') for x in (130, 950)]; d = ImageDraw.Draw(img)
        if k == 'sir': P(img, 'qb', 830, 0.54, mouth='o', eyes='side_l'); d = ImageDraw.Draw(img)
        d = P(img, 'gh', 540 if k != 'sir' else 300, 0.56, mouth='yell'); mail(d, 540 if k != 'sir' else 300, .56)
        txt = {'hark': ["NOT HUT", "HARK!"][int(t >= T(12))], 'sir': "GOOD SIR", 'knights': "MY LOYAL KNIGHTS"}[k]; bubble(d, 540, 985, 640, 100, txt, 60)
    elif k == 'lance':
        n = sum(t >= T(i) for i in (16, 17)); x = 300 + (260 * min(1, max(0, t - T(17)) / 1.2) if n == 2 else 0)
        if n < 2: P(img, 'sf', 820, 0.54, mouth='yell', eyes='angry')
        else: P(img, 'sf', 900 + 80 * min(1, (t - T(17)) / 1), 0.46, fb=1500 - 300 * min(1, (t - T(17)) / 1), angle=-60, mouth='o', eyes='wide')
        d = ImageDraw.Draw(img); d = P(img, 'gh', x, 0.56, mouth='yell', eyes='angry'); mail(d, x, .56); ball(img, x - 120, 1500, .9, 20); d = ImageDraw.Draw(img)
        if n >= 1: lance(d, x + 80, 1350, 320)
        label(d, ["NO STIFF ARM", "HE JOUSTED HIM", "INTO THE SECOND ROW"][n], WHITE, 880, 84)
    elif k == 'flag': d = P(img, 'rf', 330, 0.56, mouth='yell', arm_up=True); d.polygon([(560, 1060), (700, 1000), (680, 1120)], fill=(250, 210, 40), outline=BK); d = P(img, 'gh', 820, 0.54, mouth='smug'); mail(d, 820, .54); bubble(d, 330, 985, 560, 100, "EXCESSIVE CHIVALRY", 50)
    elif k == 'bow': d = P(img, 'gh', 540, 0.58, angle=-18 if u > 1.5 else 0, mouth='smile', eyes='sleep' if u > 1.5 else 'normal'); mail(d, 540, .58) if u <= 1.5 else None; ball(img, 840, 1700, 1.0, 10); d = ImageDraw.Draw(img); label(d, "A ROYAL BOW", WHITE, 880, 92)
    elif k == 'sword':
        n = sum(t >= T(i) for i in (21, 22)); d = P(img, 'eq', 250, 0.54, mouth='o', eyes='wide'); d.rounded_rectangle((470, 960, 920, 1640), 14, fill=(30, 40, 80), outline=TB, width=12)
        d.line((560, 1020, 560, 1560), fill=(170, 120, 70), width=26); d.rectangle((510, 1450, 610, 1480), fill=(120, 80, 40))
        if n >= 1: d.ellipse((650, 1150, 860, 1400), fill=(190, 130, 60), outline=BK, width=8); d.rectangle((740, 1000, 770, 1160), fill=(120, 80, 40)); d.ellipse((730, 1250, 780, 1300), fill=BK)
        label(d, ["A WOODEN SWORD", "AND A LUTE", "CAN HE PLAY IT?"][n], WHITE, 880, 86)
    elif k == 'crowns':
        for i, x in enumerate((180, 540, 900)): P(img, 'fan', x, 0.46, mouth='laugh', arm_up=i == 1); d = ImageDraw.Draw(img); hcrown(d, x, .46)
        label(d, "CROWNS IN THE STANDS", WHITE, 880, 86)
    elif k == 'table':
        d.ellipse((140, 1500, 940, 1760), fill=(130, 84, 50), outline=BK, width=10)
        for i, x in enumerate((200, 540, 880)): d = P(img, 'gh', x, 0.42, fb=1560, mouth='laugh'); mail(d, x, .42, 1560); hcrown(d, x, .42, 1560) if i == 1 else None
        label(d, "THE ROUND TABLE", (255, 215, 90), 880, 96)
    elif k == 'outro': d = P(img, 'gh', 330, 0.54, mouth='smug'); mail(d, 330, .54); hcrown(d, 330, .54); vote2(d, "WOULD YOU BE HIS KNIGHT?", "YES", "NO")
