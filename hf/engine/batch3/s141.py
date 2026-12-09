T = lambda i: SENT[i][0]
LB = (0, 118, 182); LS = (176, 183, 188); BK = (20, 20, 20); DCS = (235, 195, 172)
CHARS['ip'] = player('10', (100, 66, 46), LB, numcol=WHITE, stroke=BK, pants=LS, hair=(25, 18, 12), style='short', beard='full', trim=LS)
CHARS['dc'] = coach(DCS, LB, hair=(120, 95, 70), style='short', beard='mustache', pants=(40, 40, 45))
CHARS['jg'] = player('16', (238, 205, 182), LB, numcol=WHITE, stroke=BK, pants=LS, hair=(170, 130, 80), style='short', trim=LS)
CHARS['ol'] = player('77', (225, 190, 165), LB, numcol=WHITE, stroke=BK, pants=LS, hair=(90, 60, 35), style='short', beard='full', big=True, trim=LS)
CHARS['cm'] = civ((230, 200, 180), hair=(200, 200, 205), style='balding', outfit='shirt')
SCENES = [dict(k='intro', t=0.0, title='NIPPLES ABLAZE'), dict(k='bored', t=T(1), title='LIONS PRACTICE'), dict(k='sneak', t=T(4), title='THE SNEAK'),
 dict(k='fire', t=T(6), title='BIRTHDAY CANDLES'), dict(k='calm', t=T(10), title='DAN CAMPBELL'), dict(k='jg', t=T(16), title='JARED GOFF'),
 dict(k='cigar', t=T(18), title='THE CIGAR'), dict(k='keep', t=T(19), title='STILL BURNING'), dict(k='league', t=T(21), title='THE LEAGUE'),
 dict(k='ask', t=T(25), title='MOTIVATION'), dict(k='outro', t=T(28), title='YOU DECIDE')]
FLD = stadium(LB, LS); BG = {s['k']: FLD for s in SCENES}
def IP(img, x, sc=0.6, fb=None, t=0, **kw):
    fb = FB if fb is None else fb; dread_hair(ImageDraw.Draw(img), x, fb, sc, t, length=280, n=11, col=(28, 20, 12)); return P(img, 'ip', x, sc, fb=fb, **kw)
def flames(d, x, fb, sc, t, s=1.0):
    S = sc * 1.25
    for sx in (-1, 1):
        nx, ny, _ = sp(x, fb, sc, 450 + sx * 75, 700); f = 1 + 0.25 * math.sin(t * 18 + sx)
        d.polygon([(nx - 16 * S * s, ny), (nx + 16 * S * s, ny), (nx, ny - 70 * S * s * f)], fill=(255, 130, 30)); d.polygon([(nx - 8 * S * s, ny), (nx + 8 * S * s, ny), (nx, ny - 38 * S * s * f)], fill=(255, 230, 80))
def DC(img, x, sc=0.6, fb=None, fire=True, t=0, **kw):
    fb = FB if fb is None else fb; d = P(img, 'dc', x, sc, fb=fb, **kw)
    if fire: flames(d, x, fb, sc, t, 2.2)
    return d
def lighter(d, x, y, on=False):
    d.rounded_rectangle((x - 18, y - 30, x + 18, y + 30), 6, fill=(220, 40, 40), outline=BK, width=3)
    if on: d.polygon([(x - 8, y - 30), (x + 8, y - 30), (x, y - 70)], fill=(255, 150, 30))
def frame(t):
    si = scene_at(t); S_ = SCENES[si]; k = S_['k']
    img = BG[k].copy(); d = ImageDraw.Draw(img)
    if k == 'intro':
        d = DC(img, 700, 0.6, t=t, mouth='yell', arm_up=True); IP(img, 290, 0.56, t=t, mouth='smug'); d = ImageDraw.Draw(img); lighter(d, 400, 1520, True); label(d, "ISIAH PACHECO. DAN CAMPBELL.", WHITE, 880, 66)
    elif k == 'bored':
        if t < T(3): d = IP(img, 540, 0.62, t=t, mouth='flat', eyes='sleep'); label(d, "NUMBER 10 IS BORED", WHITE, 880, 90)
        else: d = DC(img, 540, 0.62, fire=False, t=t, mouth='yell', arm_up=True); label(d, "CAMPBELL, SLEEVES RIPPED OFF", WHITE, 880, 74)
    elif k == 'sneak':
        x = 200 + (t - T(4)) * 80; d = DC(img, 760, 0.6, fire=False, t=t, mouth='yell', arm_up=True); IP(img, min(560, x), 0.56, t=t, mouth='smug'); d = ImageDraw.Draw(img); lighter(d, min(560, x) + 110, 1520, t >= T(5))
        label(d, "HE GRABS A LIGHTER" if t < T(5) else "TIPTOE. TIPTOE.", WHITE, 880, 84)
    elif k == 'fire':
        d = DC(img, 540, 0.66, fb=FB + 80, t=t, mouth='yell', arm_up=True)
        label(d, "LIT." if t < T(7) else ("TWO LITTLE FLAMES" if t < T(8) else ("LIKE BIRTHDAY CANDLES" if t < T(9) else "THE TEAM FREEZES")), WHITE, 880, 84)
    elif k == 'calm':
        d = DC(img, 540, 0.62, t=t, mouth='yell' if int(t * 2) % 2 else 'flat', arm_up=int(t * 2) % 2 == 0)
        lab = "NOT A FLINCH" if t < T(11) else ("NOT EVEN A LOOK" if t < T(12) else ("COACHING" if t < T(13) else ("YELLING" if t < T(14) else ("CLAPPING" if t < T(15) else "STILL BURNING"))))
        label(d, lab, WHITE, 880, 96)
    elif k == 'jg':
        d = DC(img, 720, 0.6, t=t, mouth='smile'); P(img, 'jg', 300, 0.58, mouth='o', eyes='wide', arm_up=True); d = ImageDraw.Draw(img)
        d.rounded_rectangle((380, 1200, 440, 1380), 12, fill=(220, 30, 30), outline=BK, width=4)
        if t >= T(17): bubble(d, 720, 990, 460, 110, "FEELS LIKE A\nWARM HUG", 46)
        else: label(d, "GOFF BRINGS AN EXTINGUISHER", WHITE, 880, 68)
    elif k == 'cigar':
        d = DC(img, 540, 0.66, fb=FB + 80, t=t, mouth='smug'); mx, my, S = sp(540, FB + 80, 0.66, 450, 470)
        d.line((mx + 30 * S, my, mx + 130 * S, my + 20 * S), fill=(120, 70, 30), width=int(18 * S)); d.ellipse((mx + 125 * S, my + 10 * S, mx + 140 * S, my + 30 * S), fill=(255, 120, 30))
        label(d, "LIT HIS PREGAME CIGAR", WHITE, 880, 82)
    elif k == 'keep':
        d = DC(img, 540, 0.6, t=t, mouth='yell', arm_up=True); P(img, 'ol', 170, 0.46, fb=1880, mouth='o'); P(img, 'jg', 910, 0.46, fb=1880, mouth='o'); d = ImageDraw.Draw(img)
        label(d, "PRACTICE KEEPS GOING" if t < T(20) else "NEVER MORE FOCUSED", WHITE, 880, 80)
    elif k == 'league':
        if t < T(22): d = P(img, 'cm', 540, 0.6, mouth='flat'); label(d, "THE LEAGUE DISAGREES", WHITE, 880, 84)
        elif t < T(23): d = IP(img, 540, 0.62, t=t, mouth='o', eyes='wide'); stamp(img, "SUSPENDED: 4 GAMES", 540, 1200, T(22), t, color=(220, 30, 40), size=80); d = ImageDraw.Draw(img)
        else: d = DC(img, 540, 0.6, t=t, mouth='laugh', arm_up=True); label(d, "CAMPBELL IS FINE" if t < T(24) else "JUST FOR BEING SNEAKY", WHITE, 880, 84)
    elif k == 'ask':
        d = DC(img, 540, 0.6, fire=False, t=t, mouth='yell', arm_up=True); lighter(d, 700, 1300)
        for x in (170, 910): P(img, 'ol' if x < 500 else 'jg', x, 0.46, fb=1880, mouth='flat')
        d = ImageDraw.Draw(img); label(d, "\"WHO WANTS TO LIGHT 'EM?\"" if t < T(27) else "NOBODY.", WHITE, 880, 80)
    elif k == 'outro':
        d = DC(img, 540, 0.62, t=t, mouth='smug'); vote2(d, "WHAT ELSE CAN'T HE FEEL?", "ANYTHING", "NOTHING")
