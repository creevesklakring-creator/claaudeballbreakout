T = lambda i: SENT[i][0]
SB = (16, 16, 16); SG = (211, 188, 141)
CHARS['co'] = player('12', (110, 72, 50), SB, numcol=SG, stroke=WHITE, beard='stubble', trim=SG)
CHARS['ak'] = player('41', (95, 62, 42), SB, numcol=SG, stroke=WHITE, beard='full', trim=SG)
DREADS['co'] = dict(len=330); DREADS['ak'] = dict(len=380)
CHARS['df'] = player('24', (200, 160, 125), (235, 235, 235), numcol=(60, 60, 70), stroke=(60, 60, 70), pants=(120, 120, 130))
CHARS['trn'] = civ((230, 192, 165))
SCENES = [dict(k='intro', t=0.0, title='GLUED TOGETHER'), dict(k='co', t=T(1), title='THE WR'), dict(k='ak', t=T(4), title='THE RB'),
 dict(k='idea', t=T(9), title='THE IDEA'), dict(k='glue', t=T(16), title='SQUISH'), dict(k='crab', t=T(20), title='CRAB OFFENSE'),
 dict(k='life', t=T(26), title='GLUED LIFE'), dict(k='score', t=T(30), title='THE RESULTS'), dict(k='sep', t=T(33), title='THE SEPARATION'),
 dict(k='hof', t=T(40), title='HALL OF FAME'), dict(k='outro', t=T(41), title='YOU DECIDE')]
FIELD = stadium(SB, SG); LOCK = lockerroom((40, 40, 45))
def shower():
    im = grad((200, 220, 230), (170, 190, 200)); d = ImageDraw.Draw(im)
    for i in range(12):
        for j in range(16): d.rectangle((i * 90, 860 + j * 70, i * 90 + 86, 860 + j * 70 + 66), outline=(150, 170, 180), width=3)
    return im
BG = dict(intro=FIELD, co=FIELD, ak=FIELD, idea=LOCK, glue=LOCK, crab=FIELD, life=shower(), score=FIELD, sep=clinic_bg(), hof=grad((60, 40, 20), (30, 20, 10)), outro=FIELD)
def duo(img, x, t, sc=0.6, lifted=True, ma='laugh', mb='laugh', ea='normal', eb='normal', fb=None, angle=0, ball_=True):
    fb = FB if fb is None else fb; gap = 345 * sc / 0.6
    d = P(img, 'co', x - gap / 2, sc, fb=fb, mouth=ma, eyes=ea, angle=angle); d = P(img, 'ak', x + gap / 2, sc, fb=fb, mouth=mb, eyes=eb, angle=angle)
    if lifted:
        chest_skin(d, x - gap / 2, fb, sc, (110, 72, 50)); chest_skin(d, x + gap / 2, fb, sc, (95, 62, 42))
    if ball_:
        bx, by, S = sp(x, fb, sc, 450, 720); ball(img, bx, by, 1.4 * sc / 0.6, 90); d = ImageDraw.Draw(img)
    return d
def frame(t):
    si = scene_at(t); S_ = SCENES[si]; k = S_['k']
    img = BG[k].copy(); d = ImageDraw.Draw(img)
    if k == 'intro':
        d = duo(img, 540 + math.sin(t * 3) * 80, t); speedlines(d, 160, 1350, t); label(d, "CHEST TO CHEST", SG, 960, 84)
    elif k == 'co':
        d = P(img, 'co', 760, mouth='smile'); card(d, t, [(T(1), "CHRIS OLAVE"), (T(2), "SAINTS WR #12"), (T(3), "$132M EXTENSION")], hl=SG)
    elif k == 'ak':
        d = P(img, 'ak', 760, mouth='laugh')
        if t >= T(7):
            x, y, S = mouthpt(760, FB, 0.62); d.rectangle((x - 40, y - 4, x + 40, y + 10), fill=(240, 200, 60))
        card(d, t, [(T(4), "ALVIN KAMARA"), (T(5), "SAINTS RB"), (T(6), "#41"), (T(7), "GOLD GRILL"), (T(8), "VETERAN MOVES")], hl=SG)
    elif k == 'idea':
        if t < T(11):
            ball(img, 540, 1300, 2.0, 0 if t < T(10) else int(t * 300) % 360); d = ImageDraw.Draw(img)
            label(d, "FUMBLE PROBLEM" if t < T(10) else "ALVIN HAS AN IDEA", WHITE, 960, 80)
        else:
            if t < T(13):
                d.rounded_rectangle((380, 1100, 700, 1260), 20, fill=(230, 230, 235), outline=(20, 20, 20), width=6); d.polygon([(700, 1150), (800, 1170), (800, 1190), (700, 1210)], fill=(200, 200, 205))
                text(d, (540, 1180), "SUPERGLUE", F(FL, 44), fill=(200, 30, 30), stroke=0)
                if t >= T(12): ball(img, 540, 1500, 1.6, 0); d = ImageDraw.Draw(img); d.ellipse((480, 1460, 600, 1530), fill=(240, 240, 200))
                label(d, "INDUSTRIAL SUPERGLUE", WHITE, 960, 70)
            else:
                d = duo(img, 540, t, lifted=t >= T(14), ball_=t >= T(15), ma='o', mb='smug')
                label(d, step(t, [(T(13), "CHRIS: JERSEY UP"), (T(14), "ALVIN: JERSEY UP"), (T(15), "*SMOOSH*")]), WHITE, 980, 76)
    elif k == 'glue':
        d = duo(img, 540, t, 0.9, fb=FB + 400, ma='yell' if t >= T(18) else 'o', mb='yell' if t >= T(18) else 'o', ea='wide', eb='wide')
        if t >= T(17):
            for i in range(8): ph = (t * 2 + i / 8) % 1; d.ellipse((440 + i * 25, 1500 - ph * 120, 460 + i * 25, 1520 - ph * 120), outline=(240, 240, 200), width=4)
        if t >= T(18): heat(d, 540, FB + 400, 0.9, t)
        label(d, step(t, [(T(16), "*SQUISH*"), (T(17), "*BUBBLING*"), (T(18), "IT BURNS"), (T(19), "STUCK FOREVER")]), WHITE, 830, 84)
    elif k == 'crab':
        x = 540 + math.sin(t * 2.5) * 260
        if t >= T(24): d = P(img, 'df', 880, 0.55, mouth='o', eyes='wide', arm_up=True)
        d = duo(img, x, t, 0.55)
        if t >= T(25):
            for i in range(3): d.ellipse((x - 30 + i * 25, 1460, x - 15 + i * 25, 1475), fill=(240, 240, 200))
        label(d, step(t, [(T(20), "EVERY PLAY TOGETHER"), (T(21), "SIDEWAYS"), (T(22), "LIKE A CRAB"), (T(23), "CHEST TO CHEST"), (T(24), "CAN'T STRIP IT"), (T(25), "DEFENDERS: GLUED TOO")]), WHITE, 980, 66)
    elif k == 'life':
        if t < T(28):
            d = duo(img, 540, t, 0.6)
            for i in range(30): ph = (t * 1.5 + i / 30) % 1; d.line((150 + i * 28, 900 + ph * 700, 150 + i * 28, 930 + ph * 700), fill=(150, 200, 255), width=4)
            label(d, "SHOWER: TOGETHER" if t < T(27) else "BACK TO BACK: IMPOSSIBLE", WHITE, 980, 66)
        elif t < T(29):
            img = hotel_bg(); d = duo(img, 540, t, 0.6, ma='flat', mb='flat', ea='sleep', eb='sleep'); text(d, (800, 1150), "Z z z", F(FL, 70), fill=WHITE, stroke=8)
            label(d, "SLEEP: STANDING UP", WHITE, 980, 72)
        else:
            img = LOCK.copy(); d = duo(img, 540 + math.sin(t * 40) * 12, t, 0.6, ma='yell', mb='o', ea='sleep', eb='wide')
            label(d, "*ACHOO*", WHITE, 980, 100)
    elif k == 'score':
        if t < T(31): d = duo(img, 540, t, 0.6); label(d, "SCORE EVERY DRIVE", WHITE, 980, 80)
        else:
            d = duo(img, 300 + ((t - T(31)) * 300) % 600, t, 0.55); stamp(img, "SIDEWAYS TOUCHDOWN", 540, 980, T(31) + 0.1, t, color=SG, size=70, angle=-6)
    elif k == 'sep':
        d = duo(img, 540, t, 0.6, ma='yell', mb='yell', ea='wide', eb='wide', ball_=t < T(38)); d = P(img, 'trn', 900, 0.45, mouth='flat', arm_up=True)
        tool = step(t, [(T(33), "PLAYOFFS: SEPARATE THEM"), (T(34), "CROWBAR"), (T(35), "HAIR DRYER"), (T(36), "CHAINSAW"), (T(37), "*RRRRRIP*"), (T(38), "BALL: OFF")])
        if tool == "CHAINSAW": d.rectangle((760, 1250, 900, 1310), fill=(240, 120, 20), outline=(20, 20, 20), width=4); d.rectangle((640, 1265, 760, 1295), fill=(160, 160, 170))
        if tool == "*RRRRRIP*": rip(d, 540, 1450, t)
        if t >= T(38): ball(img, 540, 1100, 1.6, 0); d = ImageDraw.Draw(img); d.ellipse((470, 1070, 500, 1100), fill=(150, 90, 80)); d.ellipse((580, 1070, 610, 1100), fill=(150, 90, 80))
        label(d, tool if t < T(39) else "NIPPLES: STILL ON IT", WHITE, 960 if t < T(38) else 900, 76)
    elif k == 'hof':
        d.rectangle((380, 1400, 700, 1700), fill=(200, 180, 140), outline=(90, 70, 40), width=8); ball(img, 540, 1300, 2.0, 0); d = ImageDraw.Draw(img)
        d.ellipse((450, 1270, 490, 1310), fill=(150, 90, 80)); d.ellipse((590, 1270, 630, 1310), fill=(150, 90, 80))
        for i in range(5): a = t + i * 1.25; d.line((540 + math.cos(a) * 250, 1300 + math.sin(a) * 200, 540 + math.cos(a) * 320, 1300 + math.sin(a) * 260), fill=(255, 230, 120), width=6)
        label(d, "HALL OF FAME", SG, 960, 90)
    elif k == 'outro':
        d = duo(img, 540, t, 0.45, fb=FB + 60); vote(d, "SUPERGLUE NIPPLES TO A FOOTBALL?")
