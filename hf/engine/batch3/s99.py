T = lambda i: SENT[i][0]
PN = (0, 34, 68); PR = (198, 12, 48); PS = (176, 183, 188)
CHARS['dm'] = player('10', (235, 200, 175), PN, numcol=WHITE, stroke=PR, pants=PS, hair=(110, 75, 45), style='swoop', beard='stubble', trim=PR)
CHARS['vr'] = coach((230, 195, 165), PN, hair=(120, 100, 80), style='balding', beard='stubble', pants=(40, 40, 45))
for i, sk in enumerate([(235, 200, 175), (110, 72, 50), (225, 190, 160)]):
    CHARS['pol%d' % i] = player(str(60 + i * 5), sk, PN, numcol=WHITE, stroke=PR, pants=PS, big=True, beard='full' if i % 2 else 'stubble', trim=PR)
for i, sk in enumerate([(110, 72, 50), (150, 100, 70)]):
    CHARS['lb%d' % i] = player(str(52 + i * 3), sk, WHITE, numcol=(20, 90, 40), stroke=(20, 90, 40), pants=(20, 90, 40), beard='stubble', trim=(20, 90, 40))
SCENES = [dict(k='intro', t=0.0, title='THE BBL'), dict(k='door', t=T(1), title='THE CHECKUP'), dict(k='wide', t=T(3), title='RENOVATIONS'),
 dict(k='snap', t=T(4), title='THE SNAP'), dict(k='bench', t=T(6), title='THE BENCH'), dict(k='vrabel', t=T(7), title='MIKE VRABEL'),
 dict(k='bounce', t=T(10), title='PASS RUSH'), dict(k='screen', t=T(13), title='NEW NICKNAME'), dict(k='jersey', t=T(14), title='THE UNIFORM'),
 dict(k='steam', t=T(16), title='COLD DAYS'), dict(k='play', t=T(17), title='THE PLAY'), dict(k='outro', t=T(19), title='YOU DECIDE')]
FIELD = stadium(PN, PR); LOCK = lockerroom((15, 40, 75)); CL = clinic_bg()
def snowy():
    im = stadium(PN, PR); d = ImageDraw.Draw(im); d.rectangle((0, 0, W, 1000), fill=(150, 160, 175)); return im
SNOW = snowy()
BG = dict(intro=FIELD, door=CL, wide=LOCK, snap=FIELD, bench=FIELD, vrabel=FIELD, bounce=FIELD, screen=FIELD, jersey=FIELD, steam=SNOW, play=FIELD, outro=FIELD)
def bulge(d, cx, fb, sc, k=1.0, col=PS):
    for s2 in (-1, 1):
        x, y, S = sp(cx, fb, sc, 450 + s2 * 120 * k, 820); rx, ry = 150 * S * k, 120 * S * min(k, 1.6)
        d.ellipse((x - rx, y - ry, x + rx, y + ry), fill=col, outline=(20, 20, 20), width=max(3, int(6 * S)))
def DM(img, x, sc=0.62, fb=None, k=1.0, **kw):
    fb = FB if fb is None else fb; bulge(ImageDraw.Draw(img), x, fb, sc, k); return P(img, 'dm', x, sc, fb=fb, **kw)
def backbutt(img, x, sc, fb=None, t=0, stretch=False, k=1.0):
    fb = FB if fb is None else fb; backview(img, 'dm', x, fb, sc, t); d = ImageDraw.Draw(img)
    for s2 in (-1, 1):
        bx, by, S = sp(x, fb, sc, 450 + s2 * 110 * k, 940); r = 150 * S * k
        d.ellipse((bx - r, by - r * 0.85, bx + r, by + r * 0.85), fill=PS, outline=(20, 20, 20), width=max(3, int(6 * S)))
    if stretch:
        nx, ny, S = sp(x, fb, sc, 450, 940); f = F(FA, int(170 * S)); im2 = Image.new('RGBA', (400, 300), (0, 0, 0, 0)); d2 = ImageDraw.Draw(im2)
        d2.text((200, 150), "10", font=f, fill=WHITE, anchor='mm', stroke_width=6, stroke_fill=PR); im2 = im2.resize((int(400 * 2.2 * k), 300))
        img.alpha_composite(im2, (int(nx - im2.width / 2), int(ny - 150)))
    return ImageDraw.Draw(img)
def bench2(d, y=1640):
    for x0 in (60, 560): d.rectangle((x0, y - 40, x0 + 460, y), fill=(150, 110, 70), outline=(20, 20, 20), width=5); d.rectangle((x0 + 30, y, x0 + 60, y + 120), fill=(90, 70, 50)); d.rectangle((x0 + 400, y, x0 + 430, y + 120), fill=(90, 70, 50))
def frame(t):
    si = scene_at(t); S_ = SCENES[si]; k = S_['k']
    img = BG[k].copy(); d = ImageDraw.Draw(img)
    if k == 'intro':
        d = DM(img, 540, 0.64, k=1.5, mouth='smug'); label(d, "A COMICALLY LARGE BBL", PR, 880, 84)
    elif k == 'door':
        if t < T(2): d = DM(img, 540, 0.62, k=0.0001, mouth='flat'); text(d, (540, 1000), "???", F(FL, 120), fill=PR, stroke=8)
        else:
            d.rectangle((560, 1000, 940, 1600), fill=(120, 90, 60), outline=(20, 20, 20), width=8)
            prog = min(1.0, (t - T(2)) / 3.0)
            if prog < 1:
                bx = 560 - 260 * min(1, prog * 2.5)
                for yy in (1260, 1300): pass
                for s2 in (-1, 1): d.ellipse((bx - 160, 1180 + s2 * 70, bx + 160, 1380 + s2 * 70), fill=PS, outline=(20, 20, 20), width=6)
                label(d, "THE BUTT ENTERS FIRST", WHITE, 880, 80)
            else:
                d = DM(img, 380, 0.6, k=1.5, mouth='smug', eyes='side_r'); counter(d, "BUTT LEAD TIME: 3 SEC", PR, 860, 760)
    elif k == 'wide':
        d.rectangle((80, 1000, 1000, 1600), fill=(40, 40, 45), outline=(240, 200, 40), width=16)
        for i in range(8): d.polygon([(80 + i * 115, 1000), (140 + i * 115, 1000), (90 + i * 115, 1040), (80 + i * 115, 1040)], fill=(240, 200, 40))
        d = DM(img, 540, 0.6, k=1.5, mouth='smile'); label(d, "EVERY DOORWAY WIDENED", WHITE, 880, 80)
    elif k == 'snap':
        if t < T(5):
            d = P(img, 'pol0', 540, 0.6, fb=1700); d = backbutt(img, 540, 0.62, t=t, k=1.5)
            label(d, "THE CENTER HAD NOWHERE TO GO", WHITE, 880, 70)
        else:
            dt = t - T(5); P(img, 'pol1', 160 - dt * 40, 0.55, angle=min(80, dt * 90), mouth='yell'); P(img, 'pol2', 920 + dt * 40, 0.55, angle=-min(80, dt * 90), mouth='yell')
            d = DM(img, 540, 0.62, k=1.6, mouth='o', eyes='wide'); label(d, "KNOCKED DOWN 2 OF HIS OWN LINEMEN", WHITE, 880, 62)
    elif k == 'bench':
        bench2(d, 1680); d = DM(img, 540, 0.62, fb=1700, k=2.2, mouth='flat'); label(d, "HE NEEDS TWO BENCHES", WHITE, 880, 80)
    elif k == 'vrabel':
        if t < T(9): d = P(img, 'vr', 540, 1.15, fb=FB + 450, mouth='flat', eyes='angry'); label(d, step(t, [(T(7), "TRIED TO STAY SERIOUS"), (T(8), "HE COULDN'T")]), WHITE, 880, 80)
        else:
            sh = math.sin(t * 40) * 8; d = DM(img, 260, 0.5, fb=1880, k=1.6, mouth='smile', eyes='side_r')
            d = P(img, 'vr', 780 + sh, 0.62, mouth='laugh', eyes='sleep'); label(d, "STARING AT THE GROUND. SHAKING.", WHITE, 880, 66)
    elif k == 'bounce':
        d = DM(img, 360, 0.6, k=1.7, mouth='smug')
        if t < T(12):
            ph = ((t - T(10)) * 1.5) % 1; P(img, 'lb0', 820 + ph * 120, 0.5, fb=1880 - ph * 200, angle=-ph * 60, mouth='o', eyes='wide'); d = ImageDraw.Draw(img)
            label(d, "DEFENDERS JUST BOUNCE OFF", WHITE, 880, 74)
        else:
            dt = t - T(12); P(img, 'lb1', 820 + dt * 70, 0.5, fb=1880 - min(1, dt) * 700 + max(0, dt - 1) * 300, angle=-dt * 200, mouth='yell', eyes='wide'); d = ImageDraw.Draw(img)
            label(d, "LAUNCHED INTO THE SECONDARY", PR, 880, 74)
    elif k == 'screen':
        d = DM(img, 540, 0.62, k=1.8, mouth='smug'); board(d, [("NEW PLAY:", WHITE), ("THE BUBBLE SCREEN", PR)], y0=820, w=720)
    elif k == 'jersey':
        d.ellipse((620, 420, 1000, 560), fill=(190, 190, 200), outline=(20, 20, 20), width=6)
        d = backbutt(img, 540, 0.62, t=t, stretch=t >= T(15), k=1.6)
        label(d, "2 PAIRS OF PANTS STITCHED TOGETHER" if t < T(15) else "READABLE FROM THE BLIMP", WHITE, 880, 64)
    elif k == 'steam':
        snow(d, t); d = backbutt(img, 540, 0.62, t=t, k=1.6)
        for i in range(6): stink(d, 330 + i * 85, 1560, t + i * 0.3, (235, 235, 240))
        label(d, "STEAM ON COLD DAYS", WHITE, 880, 80)
    elif k == 'play':
        d.rectangle((0, 1250, W, 1420), fill=PN); text(d, (540, 1335), "END ZONE", F(FL, 70), fill=WHITE, stroke=0)
        y = 1880 - min(1, (t - T(17)) / 3) * 250; d = backbutt(img, 540, 0.58, fb=y, t=t, k=1.6)
        if t >= T(18): counter(d, "TIMES STOPPED: 0", (80, 230, 120), 860, 640)
        else: label(d, "PLAY CALL: BACK IT UP", PR, 880, 80)
    elif k == 'outro':
        d = DM(img, 420, 0.55, k=1.5, mouth='smug'); vote(d, "BAN DRAKE MAYE'S BBL?")
