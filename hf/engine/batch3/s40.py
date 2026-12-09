T = lambda i: SENT[i][0]
BB = (0, 51, 141); BR = (198, 12, 48)
CHARS['cj'] = player('22', (95, 62, 42), BB, numcol=WHITE, stroke=BR, beard='stubble', trim=BR)
DREADS['cj'] = dict(tip=(235, 200, 110), len=300, col=(70, 45, 25))
CHARS['ja'] = player('17', (236, 200, 172), BB, numcol=WHITE, stroke=BR, hair=(95, 65, 40), style='swoop', beard='stubble', big=True, trim=BR)
CHARS['wr'] = player('11', (200, 160, 125), (235, 235, 235), numcol=(60, 60, 70), stroke=(60, 60, 70), pants=(120, 120, 130))
CHARS['trn'] = civ((230, 192, 165))
SCENES = [dict(k='intro', t=0.0, title='PREGNANT SAFETY'), dict(k='cj', t=T(1), title='THE SAFETY'), dict(k='trash', t=T(7), title='OCTOBER'),
 dict(k='crave', t=T(12), title='THE CRAVINGS'), dict(k='body', t=T(16), title='SYMPTOMS'), dict(k='pillow', t=T(20), title='THE LOCKER ROOM'),
 dict(k='monster', t=T(24), title='THE MONSTER'), dict(k='labor', t=T(27), title='THE PLAYOFFS'), dict(k='outro', t=T(30), title='YOU DECIDE')]
FIELD = stadium(BB, BR); LOCK = lockerroom((20, 60, 140))
BG = dict(intro=FIELD, cj=FIELD, trash=FIELD, crave=LOCK, body=FIELD, pillow=LOCK, monster=FIELD, labor=FIELD, outro=FIELD)
def belly(d, cx, fb, sc, size=1.0):
    x, y, S = sp(cx, fb, sc, 450, 790)
    d.ellipse((x - 150 * S * size, y - 120 * S * size, x + 150 * S * size, y + 130 * S * size), fill=BB, outline=(20, 20, 20), width=max(2, int(5 * S)))
    d.ellipse((x - 10 * S, y - 5 * S, x + 10 * S, y + 15 * S), fill=(10, 30, 90))
def belt(d, cx, fb, sc, snap=False):
    x, y, S = sp(cx, fb, sc, 450, 930)
    if snap:
        d.rectangle((x - 260 * S, y - 12 * S, x - 150 * S, y + 12 * S), fill=(110, 70, 35)); d.rectangle((x + 150 * S, y - 12 * S, x + 260 * S, y + 12 * S), fill=(110, 70, 35))
    else:
        d.rectangle((x - 170 * S, y - 14 * S, x + 170 * S, y + 14 * S), fill=(110, 70, 35)); d.rectangle((x - 25 * S, y - 22 * S, x + 25 * S, y + 22 * S), fill=(230, 190, 60), outline=(120, 90, 20), width=3)
def ankles(d, cx, fb, sc, tape=False):
    for s in (-1, 1):
        x, y, S = sp(cx, fb, sc, 450 + s * 65, 1040)
        d.ellipse((x - 70 * S, y - 50 * S, x + 70 * S, y + 50 * S), fill=(95, 62, 42) if not tape else (160, 160, 170), outline=(20, 20, 20), width=4)
def baby(d, x, y, s=1.0):
    d.ellipse((x - 60 * s, y - 120 * s, x + 60 * s, y), fill=(110, 72, 50), outline=(20, 20, 20), width=4)
    d.rounded_rectangle((x - 70 * s, y - 10 * s, x + 70 * s, y + 120 * s), int(30 * s), fill=WHITE, outline=(20, 20, 20), width=4)
    d.rectangle((x - 70 * s, y + 50 * s, x + 70 * s, y + 66 * s), fill=(110, 70, 35)); d.rectangle((x - 14 * s, y + 46 * s, x + 14 * s, y + 70 * s), fill=(230, 190, 60))
    for ex in (-20, 20): d.ellipse((x + ex * s - 6 * s, y - 70 * s, x + ex * s + 6 * s, y - 58 * s), fill=(20, 20, 20))
def frame(t):
    si = scene_at(t); S_ = SCENES[si]; k = S_['k']
    img = BG[k].copy(); d = ImageDraw.Draw(img)
    if k == 'intro':
        d = P(img, 'cj', 540, mouth='yell', eyes='angry'); belly(d, 540, FB, 0.62, 1.2); belt(d, 540, FB, 0.62, snap=True)
        label(d, "PREGNANT SAFETY", WHITE, 960, 84)
    elif k == 'cj':
        d = P(img, 'cj', 760, mouth='smug' if t < T(6) else 'o', eyes='normal' if t < T(6) else 'wide')
        if t >= T(5): belt(d, 760, FB, 0.62)
        if t >= T(6): belly(d, 760, FB, 0.62, 1.1); belt(d, 760, FB, 0.62, snap=True)
        card(d, t, [(T(1), "C.J. GARDNER-JOHNSON"), (T(2), "BILLS SAFETY"), (T(3), "#22"), (T(4), "TRASH TALKER"), (T(5), "PARADE BELT")], size=42, gap=72)
        if t >= T(6): label(d, "BELT: DOESN'T FIT", (255, 90, 90), 1400, 60)
    elif k == 'trash':
        cry = T(9) <= t < T(11)
        d = P(img, 'wr', 820, 0.55, mouth='o', eyes='side_l'); d = P(img, 'cj', 330, mouth='yell' if not cry else 'yell', eyes='angry' if not cry else 'sleep'); belly(d, 330, FB, 0.62, 0.8)
        if cry: tears(d, 330, FB, 0.62, t)
        txt = step(t, [(T(7), "\"YOU'RE TRASH!\""), (T(9), "*SOBBING*"), (T(10), "\"I'M SO SORRY\""), (T(11), "\"YOU'RE TRASH!\"")])
        bubble(d, 360, 1000, 460, 110, txt, 44)
    elif k == 'crave':
        d = P(img, 'cj', 300, 0.6, mouth='laugh', eyes='side_r', arm_up=True); belly(d, 300, FB, 0.6, 1.0)
        x, y = 760, 1450
        if t < T(14):
            d.ellipse((x - 150, y - 40, x + 150, y + 80), fill=WHITE, outline=(120, 120, 120), width=5); d.ellipse((x - 110, y - 70, x + 50, y + 20), fill=(250, 245, 225))
            for i in range(4): d.rounded_rectangle((x - 60 + i * 50, y - 120 + (i % 2) * 20, x - 20 + i * 50, y - 40), 14, fill=(200, 80, 20), outline=(110, 40, 10), width=3)
        elif t < T(15):
            for i in range(3): d.rounded_rectangle((x - 140 + i * 100, y - 90, x - 80 + i * 100, y + 60), 26, fill=(110, 150, 50), outline=(50, 80, 20), width=4); d.rectangle((x - 145 + i * 100, y - 20, x - 75 + i * 100, y + 10), fill=(250, 200, 40))
        else:
            d.ellipse((x - 100, y - 100, x + 100, y + 90), fill=(230, 200, 220), outline=(130, 90, 120), width=5); d.polygon([(x - 10, y - 100), (x + 10, y - 100), (x, y - 160)], fill=(100, 150, 60))
            stink(d, x, y - 150, t)
        label(d, step(t, [(T(12), "THE CRAVINGS"), (T(13), "WINGS + ICE CREAM"), (T(14), "PICKLES + CHEESE"), (T(15), "RAW ONION")]), WHITE, 980, 76)
    elif k == 'body':
        if t < T(18):
            d = P(img, 'cj', 540, 0.66, mouth='o', eyes='wide'); belly(d, 540, FB, 0.66, 1.1); ankles(d, 540, FB, 0.66, tape=t >= T(17))
            if t < T(17): rip(d, 450, 1800, t); rip(d, 630, 1800, t)
            label(d, "CLEATS: EXPLODED" if t < T(17) else "DUCT TAPE", WHITE, 980, 80)
        elif t < T(19):
            d = P(img, 'cj', 540, mouth='yell', eyes='sleep'); belly(d, 540, FB, 0.62)
            x, y, S = mouthpt(540, FB, 0.62); ph = min(1, (t - T(18)) / 0.8); d.polygon([(x - 20, y), (x + 20, y), (x + 90, y + 400 * ph), (x - 90, y + 400 * ph)], fill=(160, 200, 70))
            label(d, "20 YARD LINE", WHITE, 980, 80)
        else:
            d = P(img, 'cj', 540, mouth='yell', eyes='sleep', arm_up=True); belly(d, 540, FB, 0.62); tears(d, 540, FB, 0.62, t)
            x, y, S = sp(540, FB, 0.62, 600, 290); ball(img, x + 20, y - 130, 1.2, -30); d = ImageDraw.Draw(img)
            label(d, "INT... THEN TEARS", WHITE, 980, 80)
    elif k == 'pillow':
        if t < T(22):
            d.arc((300, 1350, 800, 1800), 180, 360, fill=(240, 200, 220), width=90); d = P(img, 'cj', 540, 0.6, mouth='smug', eyes='side_r'); belly(d, 540, FB, 0.6, 1.1)
            if t >= T(21): bubble(d, 540, 1000, 360, 110, "MINE.", 60)
            else: label(d, "PREGNANCY PILLOW", WHITE, 980, 76)
        else:
            d = P(img, 'ja', 760, 0.62, mouth='laugh' if t < T(23) else 'yell', eyes='normal' if t < T(23) else 'wide', arm_up=True)
            d = P(img, 'cj', 330, 0.6, mouth='yell', eyes='angry'); belly(d, 330, FB, 0.6, 1.0)
            label(d, "*HUG?*" if t < T(23) else "*CHOMP*", WHITE, 980, 90)
    elif k == 'monster':
        d = P(img, 'wr', 820 + (t * 300 % 120), 0.55, angle=-30, mouth='o', eyes='wide'); d = P(img, 'cj', 330, mouth='yell', eyes='angry', arm_up=True); belly(d, 330, FB, 0.62)
        if t >= T(25): ball(img, 760, 1650, 1.0, 40); d = ImageDraw.Draw(img)
        if t >= T(26): counter(d, "INTs: 1ST IN NFL / NAPS: 1ST", WHITE, y0=860, w=900)
        else: label(d, "MONSTER HITS", WHITE, 980, 84)
    elif k == 'labor':
        if t < T(29):
            d = P(img, 'wr', 780, 0.55, mouth='o', eyes='wide', angle=-40 if t >= T(28) else 0)
            d = P(img, 'cj', 360, mouth='yell', eyes='sleep' if t < T(28) else 'angry'); belly(d, 360, FB, 0.62, 1.2)
            label(d, "*CONTRACTION*" if t < T(28) else "TACKLE FIRST", WHITE, 980, 80)
        else:
            baby(d, 540, 1450, 2.0); label(d, "BORN WITH A BELT", (230, 190, 60), 900, 80)
    elif k == 'outro':
        d = P(img, 'cj', 540, 0.5, fb=FB + 60, mouth='smug'); belly(d, 540, FB + 60, 0.5, 1.1); vote(d, "PLAY SAFETY WHILE PREGNANT?")
