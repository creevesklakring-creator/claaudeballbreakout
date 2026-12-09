T = lambda i: SENT[i][0]
KB = (0, 107, 182); KO = (245, 132, 38); BK = (20, 20, 20); EKS = (228, 192, 165)
CHARS['ek'] = player('00', EKS, KB, numcol=WHITE, stroke=KO, pants=KB, hair=(50, 35, 25), style='short', beard='stubble', big=True, trim=KO)
CHARS['op'] = player('23', (120, 80, 55), (60, 40, 120), numcol=WHITE, stroke=BK, pants=(60, 40, 120), hair=(20, 15, 10), style='short')
CHARS['ref'] = civ((225, 190, 160), hair=(90, 70, 50), style='short', outfit='ref')
CHARS['doc'] = civ((235, 205, 185), hair=(120, 90, 60), style='balding', outfit='shirt')
CHARS['f1'] = civ((235, 200, 175), hair=(120, 80, 40), style='short', outfit='shirt'); CHARS['f2'] = civ((110, 72, 50), hair=(20, 15, 10), style='short', outfit='shirt')
SCENES = [dict(k='intro', t=0.0, title='ONE NIPPLE'), dict(k='msg', t=T(1), title='MADISON SQUARE GARDEN'), dict(k='rip', t=T(2), title='THE CELEBRATION'),
 dict(k='quiet', t=T(3), title='SILENCE'), dict(k='reveal', t=T(4), title='THE REVEAL'), dict(k='tron', t=T(8), title='THE JUMBOTRON'), dict(k='doc', t=T(10), title='DOCTORS'),
 dict(k='shrug', t=T(11), title='KANTER'), dict(k='celeb', t=T(12), title='A CELEBRITY'), dict(k='fans', t=T(15), title='THE FANS'),
 dict(k='opp', t=T(16), title='THE KNICKS'), dict(k='refs', t=T(17), title='THE REFS'), dict(k='outro', t=T(18), title='YOU DECIDE')]
CT = court(KB, KO, name='NEW YORK')
BG = {s['k']: CT for s in SCENES}
def EK(img, x, sc=0.62, fb=None, bare=True, glare=False, t=0, **kw):
    fb = FB if fb is None else fb; d = P(img, 'ek', x, sc, fb=fb, **kw)
    if bare:
        pts = chest_skin(d, x, fb, sc, EKS, nips=False); mx = (pts[0][0] + pts[1][0]) / 2; my = pts[0][1] + 20 * sc * 1.25
        nip_big(d, mx, my, sc * 1.25, 100 * (1 + 0.04 * math.sin(t * 6)), glare=glare); return d, mx, my
    return d, 0, 0
def plate(d, x, y, s=1.0):
    d.ellipse((x - 110 * s, y - 110 * s, x + 110 * s, y + 110 * s), fill=WHITE, outline=BK, width=6); d.ellipse((x - 75 * s, y - 75 * s, x + 75 * s, y + 75 * s), outline=(200, 200, 205), width=5)
def frame(t):
    si = scene_at(t); S_ = SCENES[si]; k = S_['k']
    img = BG[k].copy(); d = ImageDraw.Draw(img)
    if k == 'intro':
        d, mx, my = EK(img, 540, 0.66, t=t, mouth='smug'); label(d, "ENES KANTER FREEDOM", WHITE, 880, 80)
    elif k == 'msg':
        EK(img, 540, 0.64, bare=False, mouth='smile'); d = ImageDraw.Draw(img); label(d, "BACK IN A KNICKS JERSEY. DOUBLE ZERO.", WHITE, 880, 60)
    elif k == 'rip':
        rip_ = t >= T(2) + 3.2; d, mx, my = EK(img, 540, 0.64, bare=rip_, t=t, mouth='yell', arm_up=True)
        if not rip_:
            for i in range(4): bx = 820 - (t - T(2)) * 60; d.ellipse((bx - 40, 1000 - i * 0, bx + 40, 1080), fill=(230, 110, 30), outline=BK, width=5)
            label(d, "BIG SHOT. GOOD!", (255, 200, 60), 880, 90)
        else: rip(d, 540, 1300, t); label(d, "JERSEY: GONE", WHITE, 880, 90)
    elif k == 'quiet':
        d, mx, my = EK(img, 540, 0.64, t=t, mouth='flat'); label(d, "...", WHITE, 880, 140)
    elif k == 'reveal':
        z = 0.64 if t < T(7) else 0.78; d, mx, my = EK(img, 540, z, fb=FB + (0 if z < 0.7 else 260), t=t, mouth='smug')
        if t < T(5): label(d, "ONE GIANT NIPPLE. DEAD CENTER.", WHITE, 880, 66)
        elif t < T(6): label(d, "NOT TWO.", WHITE, 880, 110)
        elif t < T(7): label(d, "ONE.", (255, 200, 60), 880, 140)
        else: plate(d, 880, 1330, 0.75); text(d, (880, 1460), "PLATE", F(FL, 50), fill=WHITE, stroke=6); label(d, "BIG AS A DINNER PLATE", WHITE, 880, 74)
    elif k == 'tron':
        d.rounded_rectangle((140, 940, 940, 1420), 20, fill=(15, 15, 20), outline=(120, 120, 130), width=12)
        d.rectangle((160, 960, 920, 1400), fill=EKS); zz = 1 + min(1.0, (t - T(8)) / 1.2) * 1.6; nip_big(d, 540, 1180, zz, 62)
        if t >= T(9): stamp(img, "FROZEN", 540, 1180, T(9), t, color=(60, 140, 240), size=110); d = ImageDraw.Draw(img)
        label(d, "THE CAMERAS ZOOM IN" if t < T(9) else "THE JUMBOTRON FREEZES", WHITE, 880, 70)
    elif k == 'doc':
        for i, x in enumerate((230, 540, 850)):
            P(img, 'doc', x, 0.42, fb=1800, mouth='o', arm_up=True); d = ImageDraw.Draw(img); d.rounded_rectangle((x + 60, 1150, x + 110, 1240), 10, fill=BK)
        text(d, (540, 1050), "RING RING RING", F(FA, 70), fill=(255, 200, 60), stroke=6); label(d, "DOCTORS CALL THE GARDEN", WHITE, 880, 74)
    elif k == 'shrug':
        d, mx, my = EK(img, 540, 0.62, t=t, mouth='smug'); bubble(d, 540, 1040, 760, 160, "ALWAYS HAD IT.\nJUST NEVER SHOWED IT.", 50)
    elif k == 'celeb':
        d, mx, my = EK(img, 540, 0.62, t=t, mouth='smile')
        if t < T(13): label(d, "A CELEBRITY OVERNIGHT", WHITE, 880, 78)
        elif t < T(14): board(d, [("@THE_NIPPLE", WHITE), ("40.2M FOLLOWERS", (255, 200, 60))], 940)
        else: board(d, [("SNEAKER DEAL", WHITE), ("THE NIP 1", (255, 200, 60))], 940)
    elif k == 'fans':
        for i, (x, key) in enumerate(((270, 'f1'), (540, 'f2'), (810, 'f1'))):
            P(img, key, x, 0.48, fb=1850, mouth='laugh', arm_up=i == 1); d = ImageDraw.Draw(img)
            cx, cy, S = sp(x, 1850, 0.48, 450, 700); d.ellipse((cx - 85 * S, cy - 85 * S, cx + 85 * S, cy + 85 * S), fill=(175, 105, 90), outline=BK, width=4)
        label(d, "ONE BIG CIRCLE. PAINTED ON.", WHITE, 880, 70)
    elif k == 'opp':
        if t < T(16) + 2.8: d, mx, my = EK(img, 700, 0.6, t=t, mouth='smug'); P(img, 'op', 280, 0.56, mouth='o', eyes='wide'); d = ImageDraw.Draw(img); label(d, "THEY CANNOT STOP STARING", WHITE, 880, 70)
        else: d, mx, my = EK(img, 540, 0.5, fb=1900, t=t, mouth='laugh', arm_up=True); board(d, [("KNICKS", WHITE), ("UNDEFEATED", (255, 200, 60))], 900)
    elif k == 'refs':
        glare = t >= T(17) + 2.6
        d, mx, my = EK(img, 720, 0.62, t=t, glare=glare, mouth='flat'); P(img, 'ref', 280, 0.55, mouth='yell' if not glare else 'o', fb=FB + (0 if not glare else 60)); d = ImageDraw.Draw(img)
        label(d, "\"PUT A SHIRT ON!\"" if not glare else "THE NIPPLE GLARES. REFS BACK OFF.", WHITE, 880, 66)
    elif k == 'outro':
        d, mx, my = EK(img, 540, 0.6, t=t, glare=True, mouth='smug'); vote2(d, "WHAT IS IT HIDING?", "SUPERPOWERS", "ANOTHER ONE")
