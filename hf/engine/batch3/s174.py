T = lambda i: SENT[i][0]
BG_ = (0, 100, 50); BC = (240, 235, 210); BK = (20, 20, 20)
TS_ = (100, 66, 46); HS_ = (238, 205, 182)
CHARS['mt'] = player('3', TS_, BG_, numcol=BC, stroke=BK, pants=BG_, hair=(15, 10, 8), style='short', beard='stubble', big=True, trim=BC)
CHARS['th'] = player('', HS_, BG_, numcol=BC, stroke=BK, pants=BG_, hair=(110, 75, 45), style='short', trim=BC)
CHARS['tr'] = civ((200, 150, 115), hair=(40, 30, 20), style='short', outfit='polo')
CHARS['op'] = player('', (120, 80, 56), (200, 40, 50), numcol=WHITE, stroke=BK, pants=(200, 40, 50), hair=(20, 15, 10), style='short', big=True)
CHARS['op2'] = player('', (230, 195, 170), (40, 90, 200), numcol=WHITE, stroke=BK, pants=(40, 90, 200), hair=(120, 85, 50), style='short', big=True)
for _k in ('mt', 'th', 'op', 'op2'): CHARS[_k]['bball'] = True
SCENES = [dict(k='intro', t=0.0, title='BUNION DUTY'), dict(k='lr', t=T(1), title='AN HOUR BEFORE TIP'), dict(k='socks', t=T(2), title='SOCKS OFF'),
 dict(k='feet', t=T(3), title='THE BUNIONS'), dict(k='tools', t=T(7), title='THE TRAINER'), dict(k='turner', t=T(8), title='MYLES TURNER'),
 dict(k='chew', t=T(9), title='CHOMP TIME'), dict(k='after', t=T(13), title='TEN MINUTES LATER'), dict(k='game', t=T(17), title='GAME TIME'),
 dict(k='ritual', t=T(18), title='THE RITUAL'), dict(k='grow', t=T(22), title='THEY GROW BACK'), dict(k='timer', t=T(23), title='THE RECORD'),
 dict(k='refuse', t=T(25), title='THE BREATH'), dict(k='win', t=T(26), title='BUCKS KEEP WINNING'), dict(k='outro', t=T(27), title='YOU DECIDE')]
LR = lockerroom(BG_); CT = court(BG_, BC, name='MILWAUKEE')
BG = {s['k']: (CT if s['k'] in ('game', 'refuse', 'win') else LR) for s in SCENES}
CRUST = (225, 200, 140); CRD = (150, 120, 70)
def foot(d, x, y, s=1.0, nb=3, chewed=0.0, t=0, shadow=False):
    sk = HS_
    d.ellipse((x - 230 * s, y - 70 * s, x - 60 * s, y + 90 * s), fill=sk, outline=BK, width=max(2, int(5 * s)))
    d.rounded_rectangle((x - 170 * s, y - 60 * s, x + 170 * s, y + 80 * s), int(60 * s), fill=sk, outline=BK, width=max(2, int(5 * s)))
    d.rectangle((x - 160 * s, y - 52 * s, x - 60 * s, y + 72 * s), fill=sk)
    for i in range(5):
        tx = x + 175 * s + (i % 2) * 6 * s; ty = y - 55 * s + i * 30 * s; r = (34 - i * 4) * s
        d.ellipse((tx - r, ty - r, tx + r, ty + r), fill=sk, outline=BK, width=max(2, int(4 * s)))
    left = max(0, int(round(nb * (1 - chewed))))
    spots = [(60, -60, 55), (-40, -62, 42), (120, -30, 38), (-120, -40, 34)]
    for j, (bx, by, br) in enumerate(spots[:left]):
        cx, cy, r = x + bx * s, y + by * s, br * s * (1.5 if (shadow and j == 0) else 1)
        if shadow and j == 0: d.ellipse((cx - r + 40 * s, cy - r + 30 * s, cx + r + 60 * s, cy + r + 40 * s), fill=(0, 0, 0, 0) if False else (40, 40, 45))
        d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=CRUST, outline=BK, width=max(2, int(4 * s)))
        rnd = random.Random(j)
        for _ in range(6):
            a, rr = rnd.uniform(0, 6.28), rnd.uniform(0, r * 0.7); px, py = cx + math.cos(a) * rr, cy + math.sin(a) * rr
            d.ellipse((px - 6 * s, py - 6 * s, px + 6 * s, py + 6 * s), fill=CRD)
    if left == 0 and chewed >= 1:
        for i in range(3): a = t * 4 + i * 2; d.line((x + math.cos(a) * 120 * s, y - 100 * s + math.sin(a) * 20 * s, x + math.cos(a) * 120 * s + 14 * s, y - 120 * s), fill=(255, 255, 230), width=5)
def sock(d, x, y, s=1.0):
    d.rounded_rectangle((x - 50 * s, y - 120 * s, x + 50 * s, y + 40 * s), int(30 * s), fill=WHITE, outline=BK, width=4)
    d.rounded_rectangle((x - 50 * s, y + 10 * s, x + 110 * s, y + 70 * s), int(30 * s), fill=WHITE, outline=BK, width=4)
    d.rectangle((x - 50 * s, y - 120 * s, x + 50 * s, y - 95 * s), fill=BG_)
def wrench(d, x, y, ang=0, broken=True):
    d.line((x - 80, y, x - 10, y), fill=(160, 160, 170), width=22); d.line((x + 20, y + 10, x + 80, y - 5), fill=(160, 160, 170), width=22)
    if broken:
        for i in range(4): d.line((x - 8, y - 20 + i * 12, x + 18, y - 26 + i * 14), fill=(255, 220, 60), width=4)
def toothpick(d, x, y): d.line((x, y, x + 90, y - 30), fill=(230, 200, 140), width=8)
def sauce(d, x, y, s=1.0):
    d.rounded_rectangle((x - 40 * s, y - 110 * s, x + 40 * s, y + 90 * s), int(20 * s), fill=(210, 40, 30), outline=BK, width=4)
    d.rectangle((x - 20 * s, y - 160 * s, x + 20 * s, y - 110 * s), fill=(240, 240, 240), outline=BK, width=3); text(d, (x, y), "HOT", F(FA, int(34 * s)), fill=WHITE, stroke=0)
def watch(d, x, y, txt):
    d.ellipse((x - 150, y - 150, x + 150, y + 150), fill=WHITE, outline=BK, width=10); d.rectangle((x - 30, y - 200, x + 30, y - 150), fill=BK)
    text(d, (x, y), txt, F(FA, 80), fill=BK, stroke=0)
def kneel_chew(img, fx, fy, t, chewing=True):
    d = P(img, 'mt', fx - 250, 0.5, fb=fy + 330, mouth='yell' if chewing and int(t * 6) % 2 == 0 else 'o', angle=-12)
    return d
def frame(t):
    si = scene_at(t); S_ = SCENES[si]; k = S_['k']
    img = BG[k].copy(); d = ImageDraw.Draw(img)
    if k == 'intro':
        d = P(img, 'th', 830, 0.56, mouth='yell', eyes='wide'); foot(d, 560, 1640, 0.9, nb=3, chewed=0.3, t=t); d = kneel_chew(img, 560, 1640, t)
        burst(d, 700, 1460, 0.8, "CRUNCH"); label(d, "MYLES TURNER, BUNION CHEWER", WHITE, 880, 70)
    elif k == 'lr':
        d = P(img, 'th', 330, 0.6, mouth='smile'); d = P(img, 'mt', 780, 0.6, mouth='smile'); label(d, "THE BUCKS LOCKER ROOM", WHITE, 880, 80)
    elif k == 'socks':
        q = min(1, (t - T(2)) / 1.5); d = P(img, 'th', 540, 0.62, mouth='flat'); sock(d, 300 - q * 120, 1500 + q * 60, 1.0); sock(d, 820 + q * 120, 1520 + q * 60, 1.0)
        label(d, "SOCKS OFF" if t < T(2) + 2 else "THE WHOLE ROOM WENT QUIET", WHITE, 880, 78)
    elif k == 'feet':
        n = sum(t >= T(i) for i in (4, 5, 6)); foot(d, 540, 1450, 1.6, nb=2 + min(2, n), shadow=n >= 3, t=t)
        label(d, ["COVERED IN BUNIONS", "BIG ONES", "CRUSTY ONES", "ONE HAS ITS OWN SHADOW"][n], WHITE if n < 3 else (255, 220, 60), 880, 78)
    elif k == 'tools':
        d = P(img, 'tr', 760, 0.58, mouth='o', eyes='wide'); foot(d, 330, 1600, 0.8, nb=4, t=t); wrench(d, 520, 1350)
        label(d, "THEY HAVE TO COME OFF" if t < T(7) + 2.2 else "EVERY TOOL BROKE", WHITE, 880, 80)
    elif k == 'turner':
        d = P(img, 'th', 320, 0.56, mouth='o'); d = P(img, 'mt', 760, 0.64, mouth='smug', arm_up=True)
        if t > T(8) + 1.8: bubble(d, 760, 1000, 360, 100, "I GOT THIS.", 54)
        else: label(d, "NUMBER 3 STEPS UP", WHITE, 880, 84)
    elif k == 'chew':
        d = P(img, 'th', 860, 0.5, fb=1700, mouth='yell' if t >= T(10) else 'o', eyes='wide'); foot(d, 560, 1620, 1.0, nb=4, chewed=min(1, max(0, (t - T(10)) / 4)), t=t)
        d = kneel_chew(img, 560, 1620, t, chewing=t >= T(10))
        if t < T(10): label(d, "DOWN ON HIS KNEES", WHITE, 880, 84)
        else:
            label(d, "CRUNCH. CRUNCH. CRUNCH.", WHITE, 880, 80); n = sum(t >= T(i) for i in (10, 11, 12))
            for i in range(n): burst(d, 280 + i * 260, 1180, 0.8, "CRUNCH")
    elif k == 'after':
        n = sum(t >= T(i) for i in (14, 15, 16))
        if n < 3:
            d = P(img, 'th', 840, 0.52, fb=1700, mouth='yell', eyes='wide'); foot(d, 560, 1620, 1.0, nb=4, chewed=0.6, t=t); d = kneel_chew(img, 560, 1620, t)
            d.rounded_rectangle((90, 1180, 290, 1330), 20, fill=(200, 150, 70), outline=BK, width=5); text(d, (190, 1255), "PRETZELS", F(FA, 34), fill=BK, stroke=0)
            label(d, ["LIKE A BAG OF PRETZELS", "HERRO SCREAMED", "TURNER KEPT CHEWING"][n], WHITE, 880, 78)
        else: foot(d, 540, 1450, 1.6, nb=0, chewed=1, t=t); label(d, "SMOOTH AS A BABY", (255, 220, 60), 880, 84)
    elif k == 'game':
        d = P(img, 'th', 540, 0.62, mouth='yell', arm_up=True); counter(d, "HERRO: 40 POINTS", BC, 900)
    elif k == 'ritual':
        n = sum(t >= T(i) for i in (19, 20, 21)); foot(d, 600, 1640, 0.9, nb=4, chewed=0.4, t=t); d = kneel_chew(img, 600, 1640, t)
        if n >= 2: toothpick(d, 160, 1300)
        if n >= 3: sauce(d, 900, 1350, 1.0)
        label(d, ["EVERY SINGLE GAME", "HOME OR ROAD", "HE BRINGS TOOTHPICKS", "THEN HOT SAUCE"][n], WHITE, 880, 80)
    elif k == 'grow':
        nb = 1 + int(((t - T(22)) * 1.5) % 4); foot(d, 540, 1450, 1.6, nb=nb, t=t); label(d, "THEY GROW BACK EVERY NIGHT", WHITE, 880, 74)
    elif k == 'timer':
        foot(d, 620, 1660, 0.8, nb=4, chewed=min(1, (t - T(23)) / 5), t=t); d = kneel_chew(img, 620, 1660, t)
        if t < T(24): label(d, "LIKE A HOT DOG EATING CONTEST", WHITE, 880, 66)
        else: watch(d, 540, 1150, "4:00"); label(d, "RECORD: 4 MINUTES FLAT", (255, 220, 60), 880, 72)
    elif k == 'refuse':
        d = P(img, 'op', 820, 0.56, mouth='o', eyes='wide', angle=8); d = P(img, 'mt', 300, 0.6, mouth='smile')
        stink(d, 420, 1150, t); stink(d, 470, 1100, t + 0.5)
        label(d, "NO HANDSHAKES" if t < T(25) + 2.5 else "BREATH LIKE A GYM SOCK", WHITE, 880, 78)
    elif k == 'win':
        d = P(img, 'mt', 330, 0.6, mouth='laugh', arm_up=True); d = P(img, 'th', 770, 0.6, mouth='laugh', arm_up=True); counter(d, "BUCKS WIN AGAIN", BC, 900)
    elif k == 'outro':
        d = P(img, 'mt', 300, 0.58, mouth='smug'); d = P(img, 'th', 790, 0.58, mouth='smile'); vote2(d, "WHO IS THE REAL MVP IN MILWAUKEE?", "TURNER", "HERRO")
