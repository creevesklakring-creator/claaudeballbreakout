T = lambda i: SENT[i][0]
MA = (0, 142, 151); MO = (252, 76, 2); PINK = (240, 120, 180)
CHARS['og'] = player('0', (90, 58, 40), MA, numcol=WHITE, stroke=MO, pants=WHITE, hair=(30, 20, 12), style='short', beard='stubble', trim=MO)
DREADS['og'] = dict(len=300, col=(35, 24, 14))
CHARS['jc'] = coach((240, 212, 198), PINK, hair=(75, 50, 30), style='short', pants=(30, 30, 35))
CHARS['jh'] = coach((235, 200, 180), MA, hair=(60, 45, 30), style='short', pants=(40, 40, 45))
CHARS['ref'] = civ((225, 190, 160), hair=(90, 70, 50), style='short', outfit='ref')
SCENES = [dict(k='intro', t=0.0, title='THE TWERK-OFF'), dict(k='phone', t=T(1), title='THE CHALLENGE'), dict(k='bet', t=T(2), title='OLLIE GORDON II'),
 dict(k='hafley', t=T(3), title='JEFF HAFLEY'), dict(k='spot', t=T(4), title='HALFTIME'), dict(k='jc1', t=T(5), title='JAMES CHARLES'),
 dict(k='og1', t=T(6), title='OLLIE GORDON'), dict(k='jc2', t=T(8), title='ROUND TWO'), dict(k='og2', t=T(9), title='ROUND TWO'),
 dict(k='judges', t=T(10), title='THE JUDGES'), dict(k='ot', t=T(11), title='OVERTIME'), dict(k='lash', t=T(13), title='THE FINAL MOVE'),
 dict(k='win', t=T(14), title='THE WINNER'), dict(k='outro', t=T(15), title='YOU DECIDE')]
FIELD = stadium(MA, MO); LOCK = lockerroom((0, 90, 100))
BG = dict(intro=FIELD, phone=LOCK, bet=LOCK, hafley=FIELD, spot=FIELD, jc1=FIELD, og1=FIELD, jc2=FIELD, og2=FIELD, judges=FIELD, ot=FIELD, lash=FIELD, win=FIELD, outro=FIELD)
def JC(img, x, sc=0.6, fb=None, ring=False, nolash=False, **kw):
    fb = FB if fb is None else fb; d = ImageDraw.Draw(img)
    if ring: hx, hy, S = sp(x, fb, sc, 450, 420); ringlight(d, hx, hy, int(280 * S))
    d = P(img, 'jc', x, sc, fb=fb, blush=True, **kw)
    if not nolash and not kw.get('angle'): lashes(d, x, fb, sc)
    return d
def twerk(img, key, x, t, sc=0.62, dreads=False):
    backview(img, key, x, FB, sc, t, shake=True); d = ImageDraw.Draw(img); pc = CHARS[key]['pants']
    if dreads: dread_hair(d, x + math.sin(t * 9) * 6, FB, sc, t=t, length=300, col=(35, 24, 14))
    for s2 in (-1, 1):
        j = math.sin(t * 16 + s2) * 18; bx, by, S = sp(x, FB, sc, 450 + s2 * 70, 900 + j); r = 105 * S
        d.ellipse((bx - r, by - r * 0.9, bx + r, by + r * 0.9), fill=pc, outline=(20, 20, 20), width=max(3, int(6 * S)))
    for i in range(3): xx, yy, S = sp(x, FB, sc, 450 + (i - 1) * 260, 900); d.arc((xx - 40, yy - 40, xx + 40, yy + 40), 200, 340, fill=WHITE, width=6)
    return d
def spotlight(d, x):
    d.polygon([(x - 40, 0), (x + 40, 0), (x + 330, 1880), (x - 330, 1880)], fill=(255, 250, 200))
def goalpost(d, x, t, shake=0):
    j = math.sin(t * 30) * shake; d.line((x + j, 1700, x + j, 1300), fill=(255, 220, 40), width=16); d.line((x - 150 + j, 1300, x + 150 + j, 1300), fill=(255, 220, 40), width=16)
    for s2 in (-1, 1): d.line((x + s2 * 150 + j, 1300, x + s2 * 150 + j * 1.6, 1000), fill=(255, 220, 40), width=14)
def mascot(img, x, sc=0.5):
    d = ImageDraw.Draw(img); y = 1500
    d.ellipse((x - 110, y - 260, x + 110, y + 260), fill=MA, outline=(20, 20, 20), width=6); d.polygon([(x - 20, y - 250), (x + 60, y - 330), (x + 40, y - 220)], fill=MA, outline=(20, 20, 20))
    d.ellipse((x - 70, y - 30, x + 70, y + 200), fill=(240, 240, 240)); d.ellipse((x - 40, y - 180, x - 10, y - 150), fill=(20, 20, 20)); d.ellipse((x + 20, y - 180, x + 50, y - 150), fill=(20, 20, 20))
    d.arc((x - 50, y - 160, x + 60, y - 80), 20, 160, fill=(20, 20, 20), width=6); return d
def card10(d, x, y, n="10"):
    d.rectangle((x - 60, y - 50, x + 60, y + 50), fill=WHITE, outline=(20, 20, 20), width=4); text(d, (x, y), n, F(FA, 60), fill=(20, 20, 20), stroke=0)
def frame(t):
    si = scene_at(t); S_ = SCENES[si]; k = S_['k']
    img = BG[k].copy(); d = ImageDraw.Draw(img)
    if k == 'intro':
        d = P(img, 'og', 300, 0.6, mouth='smug', eyes='side_r'); d = JC(img, 790, 0.58, mouth='smug', eyes='side_l')
        label(d, "OLLIE GORDON II VS JAMES CHARLES", WHITE, 880, 62)
    elif k == 'phone':
        d.rounded_rectangle((300, 1000, 780, 1820), 50, fill=(20, 20, 25)); d.rectangle((330, 1060, 750, 1760), fill=(250, 220, 235))
        JC(img, 540, 0.36, fb=1700, mouth='laugh'); d = ImageDraw.Draw(img); label(d, "\"NO RB CAN KEEP UP WITH ME\"", WHITE, 880, 70)
    elif k == 'bet':
        d = P(img, 'og', 540, 0.66, mouth='smug', arm_up=True); bubble(d, 760, 1060, 300, 130, "\"BET.\"", 70)
        label(d, "NUMBER ZERO SAW IT", WHITE, 880, 80)
    elif k == 'hafley':
        d = P(img, 'jh', 540, 0.62, mouth='smile', arm_up=True); stamp(img, "APPROVED", 540, 1150, T(3) + 0.5, t, size=110); d = ImageDraw.Draw(img)
        label(d, "HARD ROCK NEEDS SOMETHING EXCITING" if t >= T(3) + 2.2 else "JEFF HAFLEY APPROVES", WHITE, 880, 62)
    elif k == 'spot':
        spotlight(d, 540); d.ellipse((240, 1760, 840, 1900), fill=(255, 255, 220)); text(d, (540, 1700), "50", F(FA, 120), fill=WHITE, stroke=0)
        label(d, "A GIANT SPOTLIGHT ON THE 50", WHITE, 880, 72)
    elif k == 'jc1':
        spotlight(d, 540); d = JC(img, 540, 0.64, ring=True, mouth='smug', arm_up=True)
        label(d, "FULL GLAM + RING LIGHT", PINK, 880, 80)
    elif k == 'og1':
        spotlight(d, 540)
        if t < T(6) + 1.6: d = P(img, 'og', 540, 0.64, mouth='smug'); label(d, "PADS ON", WHITE, 880, 90)
        else: d = twerk(img, 'og', 540, t, sc=0.66, dreads=True); label(d, "GOT LOW" if t < T(7) else "THE CROWD LOSES ITS MIND", WHITE, 880, 76)
    elif k == 'jc2':
        spotlight(d, 540); a = (t - T(8)) * 5
        if t < T(8) + 1.6: d = JC(img, 540, 0.62, angle=int(a * 60) % 360, mouth='laugh', nolash=True); label(d, "A SPIN", PINK, 880, 90)
        elif t < T(8) + 3.0: d = JC(img, 540, 0.62, fb=2050, mouth='o', arm_up=True); label(d, "A SPLIT", PINK, 880, 90)
        else:
            d = JC(img, 540, 0.62, mouth='smug'); d.line((200, 1820, 880, 1780), fill=(40, 25, 15), width=14)
            label(d, "CONTOUR SO SHARP IT CUT THE TURF", PINK, 880, 60)
    elif k == 'og2':
        goalpost(d, 180, t, 14); goalpost(d, 900, t, 14); d = twerk(img, 'og', 540, t, sc=0.62, dreads=True)
        label(d, "THE GOALPOSTS ARE SHAKING", WHITE, 880, 74)
    elif k == 'judges':
        mascot(img, 200); d = P(img, 'ref', 540, 0.5, fb=1880, mouth='o', eyes='side_l', arm_up=True); seagull(d, 880, 1500, 1.3, t)
        if t >= T(10) + 2.5: card10(d, 200, 1120); card10(d, 690, 1100, "?"); card10(d, 880, 1300, "10")
        label(d, "MASCOT. CONFUSED REF. SEAGULL.", WHITE, 880, 64)
    elif k == 'ot':
        if t < T(12): label(d, "OVERTIME", MO, 980, 120); d = twerk(img, 'og', 300, t, sc=0.5, dreads=True); d = JC(img, 790, 0.5, angle=int(t * 200) % 360, mouth='laugh', nolash=True)
        else: scoreboard(d, "DELAYED", "40 MINUTES"); d = P(img, 'jh', 820, 0.44, fb=1880, mouth='o', eyes='side_l'); label(d, "THE SECOND HALF", WHITE, 880, 80)
    elif k == 'lash':
        if t < T(13) + 2.2: d = twerk(img, 'og', 540, t, sc=0.66, dreads=True); label(d, "THE MOST POWERFUL MOVE YET", WHITE, 880, 66)
        else:
            d = JC(img, 330, 0.6, mouth='o', eyes='wide', nolash=True); p = min(1, (t - T(13) - 2.2) / 2.0)
            for s2 in (-1, 1):
                lx = 330 + s2 * 60 + p * 500; ly = 1220 - p * 900
                for q in range(4): d.line((lx + q * 10, ly, lx + q * 10 - 6, ly - 24), fill=(10, 10, 10), width=5)
            label(d, "LASHES: UPPER DECK", PINK, 880, 76)
    elif k == 'win':
        if t < T(14) + 2.0: d = P(img, 'og', 540, 0.66, mouth='laugh', arm_up=True); stamp(img, "WINNER", 540, 1050, T(14), t, size=120); d = ImageDraw.Draw(img)
        else:
            d = P(img, 'jh', 300, 0.56, mouth='smile', arm_up=True); d = twerk(img, 'og', 790, t, sc=0.5, dreads=True); board(d, [("NEW PLAY:", WHITE), ("TWERK DIVE", (255, 200, 60))], 900)
    elif k == 'outro':
        d = P(img, 'og', 300, 0.56, mouth='smug', arm_up=True); ball(img, 470, 1080, 0.6, 0); d = JC(img, 790, 0.54, mouth='o', eyes='side_l', nolash=True)
        vote2(d, "SHOULD OLLIE GET EVERY CARRY?", "YES", "NO")
