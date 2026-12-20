T = lambda i: SENT[i][0]
NV = (0, 45, 98); GD = (253, 187, 48); BK = (20, 20, 20); HS = (232, 196, 170); HH = (120, 84, 50)
def bp(num, skin, shirt=NV, **kw): return dict(player(num, skin, shirt, numcol=WHITE, stroke=GD, pants=shirt, trim=GD, **kw), bball=True)
CHARS['jh'] = bp('', HS, hair=HH, style='short', beard='stubble')
CHARS['op'] = dict(player('', (130, 90, 64), (200, 40, 50), numcol=WHITE, stroke=BK, pants=(200, 40, 50), hair=(24, 17, 12)), bball=True); CHARS['op2'] = dict(player('', (226, 186, 158), (200, 40, 50), numcol=WHITE, stroke=BK, pants=(200, 40, 50), hair=(110, 72, 40)), bball=True)
CHARS['rf'] = civ((224, 180, 150), hair=(90, 70, 50), style='short', outfit='ref'); CHARS['lg'] = dict(civ((232, 194, 170), hair=(90, 90, 94), style='short', outfit='suit'), glasses=True)
SCENES = [dict(k='intro', t=0.0, title='THE SQUARE'), dict(k='tall', t=T(1), title='SEVEN FOOT ONE'), dict(k='door', t=T(4), title='MONDAY MORNING'), dict(k='truck', t=T(7), title='GETTING TO PRACTICE'),
 dict(k='gear', t=T(8), title='THE ARENA'), dict(k='game', t=T(11), title='GAME TIME'), dict(k='bounce', t=T(15), title='THE WALL'), dict(k='block', t=T(18), title='BLOCKS'),
 dict(k='reb', t=T(20), title='REBOUNDS'), dict(k='three', t=T(22), title='THREE SECONDS'), dict(k='rule', t=T(23), title='THE LEAGUE'), dict(k='outro', t=T(26), title='YOU DECIDE')]
CT = court(NV, GD, name='INDIANA'); OF = office_bg(); NB = night_bg((60, 60, 70))
BG = {s['k']: (OF if s['k'] == 'rule' else NB if s['k'] in ('door', 'truck') else CT) for s in SCENES}
def HUFF(d, cx, base=1850, w=520, mouth='smile', t=0):
    x0, x1 = cx - w / 2, cx + w / 2; top = base - w - 120
    d.rounded_rectangle((x0, top + 120, x1, base - 40), 40, fill=NV, outline=BK, width=8); d.rectangle((x0 + 20, top + 140, x1 - 20, top + 170), fill=GD)
    for fx in (cx - w * .3, cx + w * .3): d.rounded_rectangle((fx - 70, base - 50, fx + 70, base), 18, fill=BK)
    hr = 110; d.ellipse((cx - hr, top - 80, cx + hr, top + 140), fill=HS, outline=BK, width=7); d.chord((cx - hr, top - 80, cx + hr, top + 60), 180, 360, fill=HH)
    for ex in (-40, 40): d.ellipse((cx + ex - 18, top + 10, cx + ex + 18, top + 46), fill=WHITE, outline=BK, width=4); d.ellipse((cx + ex - 7, top + 20, cx + ex + 7, top + 34), fill=BK)
    if mouth == 'o': d.ellipse((cx - 18, top + 70, cx + 18, top + 106), fill=(120, 30, 30))
    else: d.arc((cx - 40, top + 50, cx + 40, top + 100), 20, 160, fill=BK, width=6)
    for ax in (x0 - 50, x1 + 10): d.rounded_rectangle((ax, top + 160, ax + 40, top + 420), 18, fill=HS, outline=BK, width=5)
def bball(d, x, y, r=40): d.ellipse((x - r, y - r, x + r, y + r), fill=(225, 120, 45), outline=BK, width=5); d.line((x - r, y, x + r, y), fill=BK, width=3); d.line((x, y - r, x, y + r), fill=BK, width=3)
def frame(t):
    si = scene_at(t); S_ = SCENES[si]; k = S_['k']; u = t - S_['t']
    img = BG[k].copy(); d = ImageDraw.Draw(img)
    if k == 'intro': HUFF(d, 540, w=min(560, 200 + u * 160)); label(d, "JAY HUFF" if t < 2.2 else "AS WIDE AS HE IS TALL", WHITE, 880, 90)
    elif k == 'tall':
        n = sum(t >= T(i) for i in (2, 3))
        if n == 0: P(img, 'jh', 540, 0.7, mouth='smile'); d = ImageDraw.Draw(img); d.line((900, 1100, 900, 1850), fill=GD, width=8); text(d, (960, 1450), "7'1\"", F(FA, 80), fill=GD)
        else: HUFF(d, 540, w=560); d.line((260, 1880, 820, 1880), fill=GD, width=8); text(d, (540, 1880), "7'1\" WIDE", F(FA, 60), fill=GD)
        label(d, ["SEVEN FOOT ONE", "IN EVERY DIRECTION", "A PERFECT SQUARE"][n], WHITE, 880, 88)
    elif k == 'door':
        n = sum(t >= T(i) for i in (5, 6)); d.rectangle((620, 1300, 860, 1850), fill=(140, 100, 64), outline=BK, width=8); HUFF(d, 400, w=480, mouth='o' if n else 'smile')
        if n == 2: burst(d, 740, 1300, 1.0, "CRACK")
        label(d, ["MONDAY MORNING", "THE FRONT DOOR", "THE DOOR LOST"][n], WHITE, 880, 90)
    elif k == 'truck': d.rectangle((60, 1600, 1020, 1700), fill=(90, 90, 100), outline=BK, width=8); [d.ellipse((x - 70, 1660, x + 70, 1800), fill=BK) for x in (200, 540, 880)]; HUFF(d, 600, base=1600, w=420); label(d, "A FLATBED TO PRACTICE", WHITE, 880, 84)
    elif k == 'gear':
        n = sum(t >= T(i) for i in (9, 10)); HUFF(d, 540, w=500)
        if n >= 1: [d.line((300 + i * 160, 1300, 300 + i * 160, 1700), fill=GD, width=4) for i in range(4)]
        if n == 2: [d.rounded_rectangle((x - 140, 1760, x + 140, 1860), 16, fill=(120, 80, 50), outline=BK, width=6) for x in (380, 700)]
        label(d, ["NO MORE LOCKER ROOM DOORS", "FOUR JERSEYS SEWN TOGETHER", "SUITCASE SHOES"][n], WHITE, 880, 78)
    elif k == 'game':
        n = sum(t >= T(i) for i in (12, 13, 14)); HUFF(d, 540, w=560); P(img, 'op', 160, 0.42, mouth='o', eyes='wide'); d = ImageDraw.Draw(img)
        label(d, ["GAME TIME", "NOBODY GETS AROUND HIM", "LITERALLY", "THE PAINT IS FULL"][n], WHITE, 880, 86)
    elif k == 'bounce':
        n = sum(t >= T(i) for i in (16, 17)); HUFF(d, 600, w=540); x = 300 - abs(math.sin(u * 3)) * 160 if n >= 1 else 260; P(img, 'op', int(x), 0.44, mouth='o', eyes='wide'); d = ImageDraw.Draw(img)
        if n >= 1: burst(d, 330, 1250, .7, "BOING")
        if n == 2: P(img, 'op2', 160, 0.4, mouth='o'); d = ImageDraw.Draw(img); tears(d, 160, FB, .4, t)
        label(d, ["DRIVES JUST STOPPED", "LIKE A WALL", "GUARDS ARE CRYING"][n], WHITE, 880, 86)
    elif k == 'block': HUFF(d, 600, w=540); bball(d, 560 - u * 30, 1180 + u * 40); P(img, 'op2', 180, 0.44, mouth='o'); d = ImageDraw.Draw(img); label(d, "HE DOESN'T EVEN JUMP", WHITE, 880, 86)
    elif k == 'reb': n = int(t >= T(21)); HUFF(d, 540, w=540); [bball(d, 380 + i * 80, 1160 - (i % 2) * 20, 34) for i in range(5 if n else 2)]; counter(d, "REBOUNDS: 30" if n else "LANDS ON HIS SHOULDERS", (120, 230, 120)) if n else label(d, "IT LANDS ON HIS SHOULDERS", WHITE, 880, 84)
    elif k == 'three': HUFF(d, 600, w=540, mouth='o'); d = P(img, 'rf', 180, 0.5, mouth='yell', arm_up=True); bubble(d, 300, 1050, 360, 100, "3 SECONDS!", 56); label(d, "", WHITE, 880, 80)
    elif k == 'rule':
        n = sum(t >= T(i) for i in (24, 25)); d = P(img, 'lg', 300, 0.56, mouth='flat')
        if n >= 1: d.rounded_rectangle((540, 1140, 1020, 1480), 20, fill=WHITE, outline=BK, width=8); text(d, (780, 1220), "THE JAY HUFF RULE", F(FA, 46), fill=NV, stroke=0)
        if n == 2: text(d, (780, 1330), "NO PLAYER WIDER", F(FA, 42), fill=BK, stroke=0); text(d, (780, 1400), "THAN THE PAINT", F(FA, 42), fill=BK, stroke=0)
        label(d, ["A NEW RULE", "THE JAY HUFF RULE", "NO WIDER THAN THE PAINT"][n], WHITE, 880, 84)
    elif k == 'outro': HUFF(d, 540, w=500); vote2(d, "MORE SQUARE GUYS?", "YES", "NO")
