T = lambda i: SENT[i][0]
BO = (251, 79, 20); BN = (0, 34, 68)
CHARS['ps'] = player('2', (100, 65, 45), BO, numcol=BN, stroke=WHITE, pants=WHITE, hair=(20, 15, 10), beard='stubble', trim=BN)
CHARS['sp'] = coach((232, 196, 170), BN, hair=(130, 110, 90), style='swoop')
CHARS['oc'] = coach((210, 170, 140), BN, hair=(60, 45, 30), beard='full')
CHARS['ref'] = dict(skin=(225, 190, 160), hair=(90, 80, 70), hairstyle='balding', beard='mustache', outfit='ref', num='')
CHARS['o1'] = player('54', (110, 72, 50), (235, 235, 235), numcol=(30, 30, 30), stroke=(80, 80, 80), pants=(30, 30, 30), beard='full')
CHARS['o2'] = player('31', (220, 180, 150), (235, 235, 235), numcol=(30, 30, 30), stroke=(80, 80, 80), pants=(30, 30, 30))
CHARS['b1'] = player('99', (200, 160, 125), BO, numcol=BN, stroke=WHITE, pants=WHITE, big=True, beard='full', hair=(90, 60, 35), trim=BN)
SCENES = [dict(k='intro', t=0.0, title='TICKLE FIGHT'), dict(k='bio', t=T(1), title='THE CORNER'), dict(k='fing', t=T(7), title='HIS WEAKNESS'),
 dict(k='start', t=T(8), title='THE SIDELINE'), dict(k='scream', t=T(11), title='DIRECT HIT'), dict(k='back', t=T(14), title='THE COUNTER'),
 dict(k='every', t=T(18), title='EVERY SERIES'), dict(k='gross', t=T(20), title='IT ESCALATES'), dict(k='oc', t=T(24), title='THE PLAY CALLS'),
 dict(k='flag', t=T(25), title='THE REFS'), dict(k='other', t=T(28), title='THE OTHER TEAM'), dict(k='pile', t=T(30), title='4TH QUARTER'), dict(k='outro', t=T(31), title='YOU DECIDE')]
FIELD = stadium(BO, BN)
BG = {k: FIELD for k in ['intro', 'bio', 'fing', 'start', 'scream', 'back', 'every', 'gross', 'oc', 'flag', 'other', 'pile', 'outro']}
def fingers(d, x, y, t, s=1.0, col=(232, 196, 170)):
    for i in range(4):
        a = -0.6 + i * 0.4 + math.sin(t * 20 + i) * 0.25; d.line((x, y, x + math.cos(a) * 60 * s, y - math.sin(a) * 60 * s - 10 * s), fill=(20, 20, 20), width=int(20 * s)); d.line((x, y, x + math.cos(a) * 60 * s, y - math.sin(a) * 60 * s - 10 * s), fill=col, width=int(13 * s))
def ha(d, x, y, t, n=3, col=(255, 230, 80), size=56):
    for i in range(n): text(d, (x + math.sin(t * 6 + i * 2) * 60 + (i - n // 2) * 120, y - i * 70 + math.cos(t * 7 + i) * 10), "HA", F(FL, size), fill=col, stroke=7)
def duo(img, t, sc=0.62, both=True, xs=(360, 760)):
    a = math.sin(t * 14) * 5
    d = P(img, 'ps', xs[0], sc, angle=a, mouth='laugh', eyes='sleep'); d = P(img, 'sp', xs[1], sc, angle=-a, mouth='laugh' if both else 'smug', eyes='sleep' if both else 'normal', arm_up=True)
    x, y, S = sp(xs[0], FB, sc, 590, 620); fingers(d, x + 10, y, t, S * 2.2)
    if both: x, y, S = sp(xs[1], FB, sc, 300, 760); fingers(d, x - 10, y, t + 1, S * 2.2, (100, 65, 45))
    return d
def frame(t):
    si = scene_at(t); S_ = SCENES[si]; k = S_['k']
    img = BG[k].copy(); d = ImageDraw.Draw(img)
    if k == 'intro':
        d = duo(img, t, 0.66); ha(d, 540, 1010, t, size=72); label(d, "PAYTON VS SURTAIN: TICKLE FIGHT", WHITE, 880, 64)
    elif k == 'bio':
        d = P(img, 'ps', 770, mouth='smug', eyes='angry' if t >= T(6) else 'normal')
        card(d, t, [(T(1), "PAT SURTAIN II"), (T(2), "BRONCOS CB"), (T(3), "#2"), (T(4), "FORMER DPOY"), (T(5), "3X ALL-PRO"), (T(6), "NOBODY GETS PAST")], hl=BO, size=42, gap=66)
    elif k == 'fing':
        d = P(img, 'sp', 540, 1.3, fb=FB + 500, mouth='smug', eyes='side_l', arm_up=True); x, y, S = sp(540, FB + 500, 1.3, 600, 300); fingers(d, x, y, t, 2.4)
        label(d, "EXCEPT PAYTON'S FINGERS", WHITE, 1780, 80)
    elif k == 'start':
        bench(d, 1700)
        if t < T(10): d = P(img, 'sp', 760, 0.62, mouth='smug', headset=True); d = P(img, 'ps', 330, 0.6, mouth='flat'); label(d, "SURTAIN COMES OFF THE FIELD" if t < T(9) else "...", WHITE, 880, 70)
        else: d = duo(img, t, 0.62, both=False); label(d, "STRAIGHT FOR THE ARMPITS", WHITE, 880, 76)
    elif k == 'scream':
        bench(d, 1700)
        if t < T(12): d = duo(img, t, 0.62, both=False); text(d, (360, 1030), "AAAH!", F(FL, 80), fill=(255, 90, 90), stroke=8)
        else:
            d = P(img, 'ps', 380, 0.58, fb=1760, angle=80, mouth='laugh', eyes='sleep'); d = P(img, 'sp', 800, 0.6, mouth='laugh', arm_up=True); ha(d, 540, 1150, t)
            if t >= T(13):
                x, y, S = sp(380, 1760, 0.58, 450, 330); 
                for i in range(6): ph = (t * 2 + i / 6) % 1; d.ellipse((x - 60 - ph * 200 - 10, y - 40 + ph * 80 - 10, x - 60 - ph * 200 + 10, y - 40 + ph * 80 + 10), fill=(255, 140, 30))
        label(d, step(t, [(T(11), "SURTAIN SCREAMS"), (T(12), "FALLS ON THE BENCH"), (T(13), "GATORADE OUT HIS NOSE")]), WHITE, 880, 72)
    elif k == 'back':
        d = duo(img, t, 0.62)
        if t >= T(17):
            f = min(1, (t - T(17)) * 0.8); hx, hy = 760 + f * 250, 1000 - math.sin(f * 3.14) * 300
            d.arc((hx - 50, hy - 40, hx + 50, hy + 60), 180, 360, fill=(20, 20, 20), width=10); d.ellipse((hx - 60, hy, hx - 30, hy + 40), fill=(20, 20, 20)); d.ellipse((hx + 30, hy, hx + 60, hy + 40), fill=(20, 20, 20))
        if T(16) <= t < T(17): text(d, (760, 1030), "TEE HEE HEE", F(FL, 56), fill=(255, 160, 200), stroke=7)
        label(d, step(t, [(T(14), "SURTAIN FIGHTS BACK"), (T(15), "THE RIBS"), (T(16), "PAYTON GIGGLES"), (T(17), "HEADSET: GONE")]), WHITE, 880, 76)
    elif k == 'every':
        d = duo(img, t, 0.6); counter(d, f"SERIES {1 + int((t - T(18)) * 1.5) % 9}", BO, y0=860)
    elif k == 'gross':
        d = duo(img, t, 0.62)
        if t >= T(20): sweat(d, 360, FB, 0.62, t); sweat(d, 760, FB, 0.62, t)
        if t >= T(21): ha(d, 540, 1010, t, 4, size=66)
        if t >= T(22): puff_x, puff_y, S = sp(360, FB, 0.62, 450, 960); [d.ellipse((puff_x - 120 - i * 40 - 40, puff_y + 30 - i * 20 - 40, puff_x - 120 - i * 40 + 40, puff_y + 30 - i * 20 + 40), fill=(170, 200, 110)) for i in range(3)]
        if t >= T(23): text(d, (760, 1040), "*SNORT*", F(FL, 64), fill=(255, 160, 200), stroke=8)
        label(d, step(t, [(T(20), "SWEATY"), (T(21), "LOUD"), (T(22), "SURTAIN TOOTS"), (T(23), "PAYTON SNORTS")]), WHITE, 880, 84)
    elif k == 'oc':
        bench(d, 1720); d = P(img, 'sp', 300, 0.55, fb=1790, angle=90, mouth='laugh', eyes='sleep'); ha(d, 300, 1450, t, 2, size=44)
        d = P(img, 'oc', 780, 0.62, mouth='yell', headset=True, arm_up=True); label(d, "OC CALLS THE PLAYS NOW", WHITE, 880, 76)
    elif k == 'flag':
        d = P(img, 'ref', 540, 0.62, mouth='yell', eyes='angry', arm_up=True); flag(d, 820, 1250, t, 0)
        if t >= T(26): board(d, [("UNSPORTSMANLIKE", WHITE), ("TICKLING", (255, 230, 80))] + ([("15 YARDS", (240, 80, 80))] if t >= T(27) else []), y0=860, w=600)
        else: label(d, "FLAG ON THE PLAY", WHITE, 880, 90)
    elif k == 'other':
        for x, kk in ((330, 'o1'), (750, 'o2')): d = P(img, kk, x, 0.6, mouth='o' if t < T(29) else 'flat', eyes='side_l' if t < T(29) else 'angry')
        if t < T(29):
            for x in (330, 750): text(d, (x, 1130), "?", F(FL, 110), fill=WHITE, stroke=8)
        label(d, "CONFUSED" if t < T(29) else "...JEALOUS", WHITE, 880, 100)
    elif k == 'pile':
        rnd = random.Random(1); keys = ['o1', 'b1', 'o2', 'ps', 'sp', 'o1', 'b1', 'o2']
        for i, kk in enumerate(keys):
            x = 160 + (i % 4) * 250 + math.sin(t * 10 + i) * 10; fb = 1880 - (i // 4) * 260; d = P(img, kk, x, 0.42, fb=fb, angle=rnd.choice([-70, 70, -30, 30]) + math.sin(t * 12 + i) * 5, mouth='laugh', eyes='sleep')
        ha(d, 540, 1050, t, 5); label(d, "ONE GIANT TICKLE PILE", BO, 880, 84)
    elif k == 'outro':
        d = duo(img, t, 0.52); vote(d, "TICKLE FIGHT PAYTON FOR A RING?")
