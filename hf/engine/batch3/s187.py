T = lambda i: SENT[i][0]
GW = (29, 66, 138); GG = (255, 199, 44); BK = (20, 20, 20); YS = (190, 135, 95)
CHARS['yx'] = dict(player('', YS, YS, numcol=YS, stroke=YS, pants=YS, hair=(25, 18, 12), style='short', beard='stubble', trim=YS), bball=True)
CHARS['sc'] = dict(player('30', (200, 150, 110), WHITE, numcol=GW, stroke=GG, pants=WHITE, hair=(30, 22, 15), style='short', beard='stubble', trim=GW), bball=True)
CHARS['sk'] = civ((235, 200, 180), hair=(150, 130, 110), style='short', outfit='polo')
CHARS['ref'] = civ((225, 190, 160), hair=(100, 70, 45), style='short', outfit='ref')
CHARS['ref2'] = civ((120, 80, 56), hair=(20, 15, 10), style='balding', outfit='ref')
CHARS['op'] = dict(player('', (110, 72, 50), (90, 30, 120), numcol=WHITE, stroke=BK, pants=(90, 30, 120), hair=(20, 15, 10), style='short', beard='full'), bball=True)
CHARS['op2'] = dict(player('', (225, 190, 160), (90, 30, 120), numcol=WHITE, stroke=BK, pants=(90, 30, 120), hair=(160, 110, 60), style='swoop'), bball=True)
CHARS['clerk'] = civ((225, 190, 165), hair=(120, 80, 40), style='short', outfit='polo')
SCENES = [dict(k='intro', t=0.0, title='NO UNIFORM'), dict(k='walk', t=T(1), title='ROOKIE NIGHT'), dict(k='silent', t=T(3), title='SILENCE'),
 dict(k='box', t=T(4), title='THE PIXEL BOX'), dict(k='kerr', t=T(5), title='STEVE KERR'), dict(k='steph', t=T(6), title='STEPH CURRY'),
 dict(k='refs', t=T(7), title='THE RULEBOOK'), dict(k='check', t=T(10), title='CHECKING IN'), dict(k='guard', t=T(11), title='DEFENSE'),
 dict(k='layup', t=T(13), title='LAYUPS'), dict(k='win', t=T(14), title='WINNING'), dict(k='cold', t=T(15), title='THE AC'),
 dict(k='ft', t=T(17), title='FREE THROWS'), dict(k='store', t=T(19), title='TEAM STORE'), dict(k='pc', t=T(21), title='POSTGAME'),
 dict(k='roy', t=T(22), title='ROOKIE OF THE YEAR'), dict(k='outro', t=T(24), title='YOU DECIDE')]
CT = court(GW, GG, name='SAN FRANCISCO'); CTD = court((13, 34, 64), (254, 197, 36), name='DENVER'); LR = lockerroom(GW)
def store_bg():
    im = grad((235, 235, 240), (250, 250, 252)); d = ImageDraw.Draw(im); d.rectangle((0, 1600, W, H), fill=(170, 150, 120))
    for i in range(3):
        x = 580 + i * 150; d.rectangle((x, 1050, x + 120, 1230), fill=GW, outline=BK, width=4); text(d, (x + 60, 1140), "0", F(FA, 60), fill=GG, stroke=0)
    return im
SB_ = store_bg(); PD = podium_bg()
BG = {s['k']: (LR if s['k'] in ('walk', 'silent', 'refs') else CTD if s['k'] in ('cold', 'ft') else SB_ if s['k'] == 'store' else PD if s['k'] in ('pc', 'roy') else CT) for s in SCENES}
def pixbox(img, cx, fb, sc, t=0, col=YS):
    d = ImageDraw.Draw(img); x0, y0 = sp(cx, fb, sc, 290, 590)[:2]; x1, y1 = sp(cx, fb, sc, 610, 1060)[:2]
    n = 7; cw = (x1 - x0) / n; rows = max(1, int((y1 - y0) / cw)); ch_ = (y1 - y0) / rows
    rnd = random.Random(int(t * 4))
    for i in range(n):
        for j in range(rows):
            v = rnd.randint(-25, 25); c = tuple(max(0, min(255, k + v)) for k in col)
            d.rectangle((x0 + i * cw, y0 + j * ch_, x0 + (i + 1) * cw, y0 + (j + 1) * ch_), fill=c)
    d.rectangle((x0, y0, x1, y1), outline=BK, width=max(2, int(5 * sc)))
    return d
def YX(img, x, sc=0.62, fb=None, t=0, **kw):
    fb = FB if fb is None else fb; d = P(img, 'yx', x, sc, fb=fb, **kw); curly_top(d, x, fb, sc, col=(25, 18, 12)); return pixbox(img, x, fb, sc, t)
def ac(d, x, y, t):
    d.rectangle((x - 120, y - 60, x + 120, y + 60), fill=(230, 235, 240), outline=BK, width=6)
    for i in range(5):
        ph = (t * 1.5 + i / 5) % 1; d.line((x - 100 + i * 50, y + 70 + ph * 200, x - 110 + i * 50, y + 110 + ph * 200), fill=(150, 200, 250), width=6)
def trophy(d, x, y, s=1.0):
    d.polygon([(x - 70 * s, y - 120 * s), (x + 70 * s, y - 120 * s), (x + 40 * s, y), (x - 40 * s, y)], fill=GG, outline=BK)
    d.rectangle((x - 15 * s, y, x + 15 * s, y + 60 * s), fill=GG, outline=BK); d.rectangle((x - 50 * s, y + 60 * s, x + 50 * s, y + 90 * s), fill=(120, 80, 40), outline=BK)
def frame(t):
    si = scene_at(t); S_ = SCENES[si]; k = S_['k']
    img = BG[k].copy(); d = ImageDraw.Draw(img)
    if k == 'intro':
        d = YX(img, 540, 0.64, t=t, mouth='smug'); label(d, "YAXEL LENDEBORG: NO UNIFORM", WHITE, 880, 70)
    elif k == 'walk':
        n = int(t >= T(2)); d = YX(img, 540, 0.62, t=t, mouth='smile')
        label(d, ["HIS FIRST NIGHT", "SNEAKERS AND A HEADBAND"][n], WHITE, 880, 78)
    elif k == 'silent':
        d = YX(img, 540, 0.62, t=t, mouth='flat'); label(d, "THE ARENA WENT SILENT", WHITE, 880, 78)
    elif k == 'box':
        d = YX(img, 440, 0.62, t=t, mouth='smile'); d.rectangle((700, 1300, 1040, 1440), fill=(20, 20, 25), outline=(80, 80, 90), width=8)
        text(d, (870, 1370), "PIXEL BOX: ON", F(FA, 40), fill=GG, stroke=0); label(d, "THE BOX FOLLOWED HIM ALL YEAR", WHITE, 880, 66)
    elif k == 'kerr':
        d = P(img, 'sk', 330, 0.58, mouth='flat', eyes='wide'); d = YX(img, 790, 0.56, t=t, mouth='smile'); label(d, "KERR JUST STARED", WHITE, 880, 84)
    elif k == 'steph':
        d = P(img, 'sc', 540, 0.62, mouth='flat'); bubble(d, 540, 990, 640, 100, "I HAVE SEEN A LOT", 54)
    elif k == 'refs':
        n = sum(t >= T(i) for i in (8, 9)); d = P(img, 'ref', 330, 0.58, mouth='o', eyes='wide'); d = P(img, 'ref2', 760, 0.58, mouth='flat')
        d.rectangle((460, 1400, 640, 1560), fill=(200, 30, 40), outline=BK, width=5); text(d, (550, 1480), "RULES", F(FA, 40), fill=WHITE, stroke=0)
        if n == 0: label(d, "THE WHOLE RULEBOOK, OUT LOUD", WHITE, 880, 68)
        elif n == 1: bubble(d, 540, 990, 620, 100, "MUST WEAR SNEAKERS", 48)
        else: label(d, "HE WAS WEARING SNEAKERS", WHITE, 880, 76)
    elif k == 'check':
        d = YX(img, 540, 0.62, t=t, mouth='laugh', arm_up=True); label(d, "SO HE CHECKED IN", WHITE, 880, 84)
    elif k == 'guard':
        n = int(t >= T(12)); d = P(img, 'op', 260 - n * 60, 0.54, mouth='o', eyes='wide'); d = YX(img, 560, 0.58, t=t, mouth='smug'); d = P(img, 'op2', 860 + n * 60, 0.54, mouth='o', eyes='wide')
        label(d, ["NOBODY WANTED TO GUARD HIM", "THREE FEET BACK"][n], WHITE, 880, 70)
    elif k == 'layup':
        d = YX(img, 540, 0.6, t=t, mouth='laugh', arm_up=True); ball(img, 640, 1000, 0.8); d = ImageDraw.Draw(img); label(d, "WIDE OPEN LAYUPS", WHITE, 880, 80)
    elif k == 'win':
        d = YX(img, 540, 0.6, t=t, mouth='laugh', arm_up=True); label(d, "THE WARRIORS STARTED WINNING", WHITE, 880, 68)
    elif k == 'cold':
        n = int(t >= T(16)); d = YX(img, 540, 0.6, t=t, mouth='o'); ac(d, 860, 1050, t)
        if n: snow(d, t)
        label(d, ["THE AC ALL THE WAY UP", "DENVER IN JANUARY"][n], WHITE, 880, 76)
    elif k == 'ft':
        n = int(t >= T(18)); xx = 540 + math.sin(t * 40) * 6; d = YX(img, xx, 0.6, t=t, mouth='flat'); snow(d, t, n=25)
        if n == 0: label(d, "TEETH CHATTERING", WHITE, 880, 80)
        else: counter(d, "2 FOR 2", (120, 230, 120), 900)
    elif k == 'store':
        n = int(t >= T(20)); d = P(img, 'clerk', 300, 0.56, mouth='flat' if n else 'smile')
        label(d, ["HIS JERSEY IN THE TEAM STORE", "SOLD: ZERO"][n], WHITE, 880, 70)
    elif k == 'pc':
        d = P(img, 'sc', 540, 0.6, mouth='smile'); podium(d, 540, 1520); label(d, "STEPH TAKES EVERY QUESTION", WHITE, 880, 70)
    elif k == 'roy':
        n = int(t >= T(23)); d = YX(img, 540, 0.6, t=t, mouth='laugh', arm_up=bool(n)); trophy(d, 760, 1250)
        label(d, ["ROOKIE OF THE YEAR", "PIXEL BOX STILL ON"][n], WHITE, 880, 78)
    elif k == 'outro':
        d = YX(img, 330, 0.58, t=t, mouth='smug'); vote2(d, "WOULD YOU GUARD HIM?", "YES", "NO")
