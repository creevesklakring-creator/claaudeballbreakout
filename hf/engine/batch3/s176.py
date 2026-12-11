T = lambda i: SENT[i][0]
GB = (20, 60, 140); GR = (200, 20, 50); BK = (20, 20, 20)
DS_ = (240, 210, 190); CS_ = (235, 195, 165); CSH = (62, 40, 24); DH = (176, 128, 70); DHD = (132, 92, 48)
CHARS['jd'] = coach(DS_, GB, hair=DH, style='none', pants=(120, 120, 130))
CHARS['cs'] = player('44', CS_, GB, numcol=WHITE, stroke=GR, pants=(200, 200, 205), hair=CSH, style='short', beard='full', big=True)
CHARS['jh'] = coach((235, 200, 180), GB, hair=(200, 200, 205), style='short', pants=(60, 60, 70))
CHARS['tr'] = civ((150, 100, 70), hair=(25, 18, 12), style='short', outfit='polo')
CHARS['tm'] = player('', (110, 72, 50), GB, numcol=WHITE, stroke=GR, pants=(200, 200, 205), hair=(20, 15, 10), style='short', big=True)
CHARS['fan'] = civ((230, 190, 160), hair=(60, 40, 25), style='short', outfit='shirt')
CHARS['fan2'] = civ((130, 90, 60), hair=(20, 15, 10), style='short', outfit='shirt')
SCENES = [dict(k='intro', t=0.0, title='KISS IT BETTER'), dict(k='side', t=T(1), title='THE GIANTS SIDELINE'), dict(k='throb', t=T(3), title='THUMP'),
 dict(k='tries', t=T(8), title='THE TREATMENT'), dict(k='run', t=T(14), title='CAM SKATTEBO'), dict(k='kiss', t=T(15), title='THE CURE'),
 dict(k='pop', t=T(19), title='POP'), dict(k='again', t=T(21), title='EVERY WEEK'), dict(k='fans', t=T(25), title='THE FANS'),
 dict(k='balm', t=T(26), title='THE TRAINERS'), dict(k='press', t=T(27), title='THE PRESSER'), dict(k='fast', t=T(28), title='SKATTEBO'),
 dict(k='outro', t=T(29), title='YOU DECIDE')]
ST = stadium(GB, GR)
BG = {s['k']: (podium_bg(GB) if s['k'] == 'press' else ST) for s in SCENES}
def benchy(d): bench(d, 1700)
def CS(img, x, sc=0.6, fb=None, helmet=False, **kw):
    fb = FB if fb is None else fb; d0 = ImageDraw.Draw(img); hx, hy, S = sp(x, fb, sc, 450, 330)
    if not kw.get('angle'):
        for i in range(6):
            cx = hx - 125 * S + i * 50 * S; d0.ellipse((cx - 36 * S, hy - 200 * S, cx + 36 * S, hy - 150 * S), fill=CSH)
    d = P(img, 'cs', x, sc, fb=fb, **kw)
    if helmet: helm(d, hx + 260 * S, hy + 300 * S, S * 1.2)
    return d
def helm(d, x, y, s=1.0):
    d.chord((x - 110 * s, y - 100 * s, x + 110 * s, y + 110 * s), 180, 360, fill=GB, outline=BK, width=4); d.rectangle((x - 110 * s, y, x + 110 * s, y + 40 * s), fill=GB, outline=BK, width=4)
    for i in range(3): d.line((x + 20 * s, y - 10 * s + i * 25 * s, x + 130 * s, y - 10 * s + i * 25 * s), fill=(220, 220, 220), width=max(3, int(8 * s)))
def JD(img, x, sc=0.6, fb=None, swell=0.0, t=0, brace=True, **kw):
    fb = FB if fb is None else fb; d0 = ImageDraw.Draw(img); hx, hy, S0 = sp(x, fb, sc, 450, 200)
    HL = (214, 168, 104)
    d0.ellipse((hx - 232 * S0, hy - 245 * S0, hx + 232 * S0, hy + 60 * S0), fill=DH)
    for sx in (-1, 1):
        d0.rounded_rectangle((hx + sx * 175 * S0 - 60 * S0, hy - 60 * S0, hx + sx * 175 * S0 + 60 * S0, hy + 105 * S0), int(40 * S0), fill=DH)
        fx = hx + sx * 240 * S0; fy = hy + 95 * S0
        d0.ellipse((fx - 48 * S0, fy - 38 * S0, fx + 48 * S0, fy + 38 * S0), fill=DH)
        d0.arc((fx - 40 * S0, fy - 30 * S0, fx + 40 * S0, fy + 34 * S0), 200 if sx > 0 else -20, 360 if sx > 0 else 160, fill=DHD, width=max(2, int(6 * S0)))
    d = P(img, 'jd', x, sc, fb=fb, **kw)
    d.chord((hx - 205 * S0, hy - 228 * S0, hx + 205 * S0, hy + 10 * S0), 180, 360, fill=DH)
    for i, (ox, oy, w_, h_) in enumerate([(-130, -105, 95, 62), (-40, -120, 110, 66), (60, -112, 105, 64), (150, -95, 80, 58)]):
        cx = hx + ox * S0; cy = hy + oy * S0
        d.ellipse((cx - w_ * S0, cy - h_ * S0, cx + w_ * S0, cy + h_ * S0), fill=DH)
        d.arc((cx - w_ * 0.8 * S0, cy - h_ * 0.6 * S0, cx + w_ * 0.8 * S0, cy + h_ * 0.9 * S0), 15, 165, fill=DHD, width=max(2, int(6 * S0)))
    for k in range(4):
        cx = hx - 120 * S0 + k * 80 * S0; d.arc((cx - 55 * S0, hy - 225 * S0, cx + 55 * S0, hy - 130 * S0), 200, 320, fill=HL, width=max(2, int(7 * S0)))
    belly(d, x, fb, sc, DS_, hair_len=0)
    nx, ny, S = navelpt(x, fb, sc)
    if swell > 0:
        r = (14 + 130 * swell) * S * (1 + 0.08 * math.sin(t * 12))
        d.ellipse((nx - r, ny - r, nx + r, ny + r), fill=(225, 70, 70), outline=BK, width=max(2, int(5 * S)))
        d.ellipse((nx - r * 0.45, ny - r * 0.6, nx - r * 0.15, ny - r * 0.3), fill=(255, 170, 170))
    if brace:
        bx, by, _ = sp(x, fb, sc, 450 - 65, 980); d.rectangle((bx - 55 * S, by - 25 * S, bx + 55 * S, by + 45 * S), fill=(40, 40, 45), outline=BK, width=3)
    return d, (nx, ny, S)
def icepack(d, x, y): d.rounded_rectangle((x - 70, y - 45, x + 70, y + 45), 16, fill=(170, 220, 250), outline=BK, width=5); text(d, (x, y), "ICE", F(FA, 40), fill=BK, stroke=0)
def pad(d, x, y): d.rounded_rectangle((x - 90, y - 50, x + 90, y + 50), 16, fill=(240, 120, 60), outline=BK, width=5); text(d, (x, y), "HEAT", F(FA, 40), fill=BK, stroke=0)
def balm(d, x, y): d.rounded_rectangle((x - 25, y - 80, x + 25, y + 80), 12, fill=(250, 150, 190), outline=BK, width=4); d.rectangle((x - 25, y - 80, x + 25, y - 40), fill=WHITE, outline=BK, width=3)
def sign(d, x, y, s):
    d.line((x, y + 60, x, y + 260), fill=(140, 100, 60), width=12); d.rectangle((x - 140, y - 70, x + 140, y + 70), fill=WHITE, outline=BK, width=5); text(d, (x, y), s, F(FA, 44), fill=GB, stroke=0)
def kiss(img, dx, t, sw=0.0):
    d, (nx, ny, S) = JD(img, dx, 0.6, swell=sw, t=t, mouth='o', eyes='wide')
    d = CS(img, nx + 150, 0.5, fb=int(ny + 480), mouth='o', angle=0)
    return d, (nx, ny)
def frame(t):
    si = scene_at(t); S_ = SCENES[si]; k = S_['k']
    img = BG[k].copy(); d = ImageDraw.Draw(img)
    if k == 'intro':
        d, (nx, ny) = kiss(img, 380, t, 0.8); label(d, "THE BELLY BUTTON CURE", WHITE, 880, 80)
    elif k == 'side':
        benchy(d)
        if t < T(2): d = P(img, 'tm', 780, 0.58, mouth='smile'); d, _ = JD(img, 330, 0.6, mouth='flat'); label(d, "THE GIANTS SIDELINE", WHITE, 880, 80)
        else: d, _ = JD(img, 540, 0.64, mouth='flat'); label(d, "OUT FOR THE SEASON: KNEE" if t < T(2) + 2.5 else "REHAB ON THE BENCH", WHITE, 880, 76)
    elif k == 'throb':
        n = sum(t >= T(i) for i in (4, 5, 6, 7)); sw = [0.15, 0.25, 0.35, 0.45, 0.9][n]
        d, (nx, ny, S) = JD(img, 540, 0.66, swell=sw, t=t, mouth='o', eyes='wide')
        if 1 <= n <= 3: burst(d, [200, 880, 200][n - 1], 1480, 0.9, "THUMP")
        label(d, ["HIS BELLY BUTTON THROBS", "THUMP", "THUMP", "THUMP", "LIKE A LITTLE RED BALLOON"][n], WHITE, 880, 78)
    elif k == 'tries':
        n = sum(t >= T(i) for i in (9, 10, 11, 12, 13)); sw = [0.9, 1.0, 1.0, 1.1, 1.1, 1.25][n]
        d, (nx, ny, S) = JD(img, 330, 0.6, swell=sw, t=t, mouth='o', eyes='wide')
        if n < 4: d = P(img, 'tr', 800, 0.56, mouth='o'); (icepack if n < 2 else pad)(d, nx + 40, ny + 120)
        else: d = P(img, 'jh', 800, 0.58, mouth='yell', eyes='angry', arm_up=True)
        label(d, ["THE TRAINERS TRY ICE", "IT GOT BIGGER", "THEY TRY A HEATING PAD", "IT GOT BIGGER", "JOHN HARBAUGH YELLS AT IT", "IT GOT EVEN BIGGER"][n], WHITE, 880, 76)
    elif k == 'run':
        d = CS(img, 540, 0.62, mouth='yell', angle=-8); speedlines(d, 540, 1400, t); label(d, "NUMBER 44 COMES RUNNING", WHITE, 880, 80)
    elif k == 'kiss':
        n = sum(t >= T(i) for i in (16, 17, 18))
        if n == 0: d, _ = JD(img, 330, 0.6, swell=1.25, t=t, mouth='o', eyes='wide'); d = CS(img, 780, 0.6, mouth='o', eyes='wide'); label(d, "HE LOOKED AT IT", WHITE, 880, 84)
        elif n == 1: d, _ = JD(img, 330, 0.6, swell=1.25, t=t, mouth='o', eyes='wide'); d = CS(img, 780, 0.6, helmet=True, mouth='flat'); label(d, "HELMET OFF", WHITE, 880, 84)
        else:
            d, (nx, ny) = kiss(img, 380, t, 1.25)
            if n == 3: burst(d, 760, 1180, 1.2, "SMOOCH")
            label(d, "DOWN ON ONE KNEE" if n == 2 else "SMOOCH", WHITE, 880, 84)
    elif k == 'pop':
        d, _ = JD(img, 330, 0.6, swell=0.0, t=t, mouth='laugh'); d = CS(img, 780, 0.6, mouth='smug')
        if t < T(20): burst(d, 560, 1560, 0.9, "POP"); label(d, "BACK TO NORMAL", WHITE, 880, 84)
        else: d = P(img, 'jh', 560, 0.46, fb=1560, mouth='o', eyes='wide'); label(d, "THE SIDELINE WENT SILENT", WHITE, 880, 76)
    elif k == 'again':
        n = sum(t >= T(i) for i in (22, 23, 24)); sw = 0.9 if int(t * 2) % 2 else 0.6
        if n < 3:
            d, (nx, ny) = kiss(img, 380, t, sw)
            label(d, ["IT HAPPENED AGAIN NEXT WEEK", "AND THE NEXT", "SKATTEBO: THE ONLY CURE"][n], WHITE, 880, 74)
        else:
            d, (nx, ny) = kiss(img, 380, t, 0.6)
            label(d, ["BEFORE KICKOFF", "AT HALFTIME", "AFTER EVERY TOUCHDOWN"][min(2, int((t - T(24)) / 1.6))], WHITE, 880, 80)
    elif k == 'fans':
        d = P(img, 'fan', 300, 0.6, mouth='laugh', arm_up=True); d = P(img, 'fan2', 780, 0.6, mouth='laugh', arm_up=True)
        sign(d, 400, 1120, "KISS IT, CAM"); sign(d, 880, 1120, "KISS IT, CAM"); label(d, "THE FANS MADE SIGNS", WHITE, 880, 80)
    elif k == 'balm':
        d = P(img, 'tr', 330, 0.58, mouth='flat'); d = CS(img, 780, 0.6, mouth='smile'); balm(d, 560, 1420); label(d, "TRAINERS HAND HIM LIP BALM", WHITE, 880, 74)
    elif k == 'press':
        d, _ = JD(img, 540, 0.6, mouth='laugh', brace=True); podium(d, 540, 1560, GB); counter(d, "HEALING FASTER THAN EVER", (120, 200, 255), 900)
    elif k == 'fast':
        d = CS(img, 540, 0.62, mouth='yell', angle=-10); speedlines(d, 540, 1400, t); counter(d, "RUNNING HARDER THAN EVER", (120, 200, 255), 900)
    elif k == 'outro':
        d, _ = JD(img, 300, 0.58, swell=0.0, t=t, mouth='smile'); d = CS(img, 790, 0.58, mouth='smug'); vote2(d, "SHOULD HE KISS THE KNEE TOO?", "YES", "NO")
