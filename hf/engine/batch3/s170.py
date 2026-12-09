T = lambda i: SENT[i][0]
exec(open('/home/claude/batch3/lak.py').read())
CHARS['np'] = civ((240, 212, 195), hair=(150, 100, 60), style='short', outfit='suit')
CHARS['sen1'] = civ((235, 200, 175), hair=(200, 200, 205), style='balding', outfit='suit')
CHARS['sen2'] = civ((120, 80, 56), hair=(40, 30, 25), style='short', outfit='suit')
CHARS['sen3'] = civ((225, 185, 155), hair=(170, 130, 80), style='swoop', outfit='suit')
SCENES = [dict(k='intro', t=0.0, title='THE DM'), dict(k='lr', t=T(1), title='AFTER THE WIN'), dict(k='msg', t=T(7), title='THE MESSAGE'),
 dict(k='luka', t=T(8), title='ASKING LUKA'), dict(k='chart', t=T(11), title='THE CHART'), dict(k='wink', t=T(15), title='ONE QUESTION'),
 dict(k='screws', t=T(18), title='TINY SCREWS'), dict(k='phone', t=T(21), title='ALWAYS ON HIS PHONE'), dict(k='jj', t=T(24), title='COACH REDICK'),
 dict(k='gc', t=T(27), title='THE GROUP CHAT'), dict(k='rich', t=T(30), title='THE PORTFOLIO'), dict(k='xmas', t=T(34), title='BY CHRISTMAS'), dict(k='outro', t=T(35), title='YOU DECIDE')]
CT = court(LP, LG, name='LOS ANGELES'); LR = lockerroom(LP)
BG = {s['k']: (LR if s['k'] in ('lr', 'msg', 'luka', 'wink', 'jj') else CT) for s in SCENES}
def bob(img, x, sc=0.5, fb=1880):
    d = ImageDraw.Draw(img); hx, hy, S = sp(x, fb, sc, 450, 200); d.rounded_rectangle((hx - 235 * S, hy - 90 * S, hx + 235 * S, hy + 300 * S), int(120 * S), fill=(150, 100, 60))
def NP(img, x, sc=0.5, fb=1880, **kw):
    bob(img, x, sc, fb); d = P(img, 'np', x, sc, fb=fb, **kw); hx, hy, S = sp(x, fb, sc, 450, 150); d.chord((hx - 215 * S, hy - 90 * S, hx + 215 * S, hy + 150 * S), 180, 360, fill=(150, 100, 60)); cx, cy, S = sp(x, fb, sc, 450, 560)
    for i in range(7): a = math.pi * (0.15 + 0.7 * i / 6); d.ellipse((cx + math.cos(a) * 90 * S - 9 * S, cy + math.sin(a) * 50 * S - 9 * S, cx + math.cos(a) * 90 * S + 9 * S, cy + math.sin(a) * 50 * S + 9 * S), fill=WHITE)
    return d
def CS(img, x, sc=0.62, fb=None, **kw):
    fb = FB if fb is None else fb; d = P(img, 'cs', x, sc, fb=fb, **kw); hightop(d, x, fb, sc); return d
def phone(d, x, y, lines, w=230, h=360):
    d.rounded_rectangle((x - w // 2, y - h // 2, x + w // 2, y + h // 2), 28, fill=BK); d.rectangle((x - w // 2 + 14, y - h // 2 + 30, x + w // 2 - 14, y + h // 2 - 30), fill=(245, 245, 250))
    for i, (l, c) in enumerate(lines): text(d, (x, y - h // 2 + 80 + i * 60), l, F(FA, 30), fill=c, stroke=0)
def chart(d, x, y, t, t0, w=360, h=260):
    d.rectangle((x - w // 2, y - h // 2, x + w // 2, y + h // 2), fill=WHITE, outline=BK, width=6); q = min(1, max(0, (t - t0) / 1.8))
    pts = [(x - w // 2 + 20 + i * (w - 40) / 10, y + h // 2 - 20 - (i / 10) ** 2 * (h - 40)) for i in range(11)]; n = max(2, int(q * 11))
    d.line(pts[:n], fill=(30, 170, 70), width=10)
def frame(t):
    si = scene_at(t); S_ = SCENES[si]; k = S_['k']
    img = BG[k].copy(); d = ImageDraw.Draw(img)
    if k == 'intro':
        d = NP(img, 820, 0.5); d = CS(img, 320, 0.6, mouth='o', eyes='wide'); phone(d, 560, 1250, [("NEW MESSAGE", BK), ("NANCY PELOSI", (30, 60, 140))], 220, 300)
        label(d, "A DM FROM NANCY PELOSI", WHITE, 880, 76)
    elif k == 'lr':
        d = CS(img, 320, 0.6, mouth='smile' if t < T(3) else 'o', eyes='wide' if t >= T(4) else None) if t >= T(4) else CS(img, 320, 0.6, mouth='smile')
        phone(d, 780, 1300, [("MESSAGE", BK), ("REQUESTS (1)", (200, 30, 40))] if t < T(4) else [("NANCY PELOSI", (30, 60, 140)), ("FAN ACCOUNT?" if t < T(6) else "NOT A FAN", BK), ("" if t < T(6) else "ACCOUNT.", BK)])
        label(d, ["AFTER A LAKERS WIN", "NUMBER 10 CHECKS HIS PHONE", "ONE MESSAGE REQUEST", "NANCY PELOSI?!", "A FAN ACCOUNT?", "IT WAS NOT."][sum(t >= T(i) for i in (2, 3, 4, 5, 6))], WHITE, 880, 72)
    elif k == 'msg':
        d = CS(img, 300, 0.58, mouth='o', eyes='wide'); phone(d, 760, 1300, [("HEY COLLIN,", BK), ("BIG FAN.", BK), ("WANT SOME", BK), ("STOCK TIPS?", (30, 140, 60))], 300, 420)
    elif k == 'luka':
        d = P(img, 'luka', 780, 0.6, mouth='yell' if t < T(10) else 'smile'); d = CS(img, 300, 0.58, mouth='flat')
        if t < T(10): bubble(d, 780, 960, 380, 100, "BRO. JUST SAY NO.", 44)
        else: label(d, "SEXTON SAID NO", WHITE, 880, 90)
    elif k == 'chart':
        chart(d, 760, 1250, t, T(11) + 0.3); d = CS(img, 280, 0.58, mouth='o', eyes='wide')
        label(d, ["THEN SHE SENT A CHART", "IT ONLY WENT UP", "NEVER SEEN A LINE LIKE THAT", "NOT EVEN HIS SCORING"][sum(t >= T(i) for i in (12, 13, 14))], WHITE, 880, 70)
    elif k == 'wink':
        d = CS(img, 300, 0.58, mouth='smug'); phone(d, 760, 1300, [("WHAT DO YOU", BK), ("KNOW?", BK), ("" if t < T(17) else ";)", (200, 130, 0))], 300, 380)
        if t >= T(17): text(d, (760, 1420), ";)", F(FA, 110), fill=(230, 160, 20), stroke=4)
    elif k == 'screws':
        d = CS(img, 300, 0.58, mouth='laugh' if t >= T(19) else 'flat', arm_up=t >= T(20))
        if t < T(19): label(d, "$10,000 OF TINY SCREWS", WHITE, 880, 80); [d.polygon([(700 + i * 90, 1350), (740 + i * 90, 1350), (720 + i * 90, 1440)], fill=(170, 170, 180), outline=BK) for i in range(4)]
        elif t < T(20): board(d, [("BREAKING:", WHITE), ("GOVERNMENT BUYS TINY SCREWS", LG)], 1000)
        else: counter(d, "+$100,000 BEFORE SHOOTAROUND", (80, 230, 120), 900)
    elif k == 'phone':
        d = CS(img, 540, 0.62, mouth='flat'); d.rounded_rectangle((640, 1250, 740, 1420), 14, fill=BK)
        label(d, ["TIMEOUTS: PHONE", "FREE THROWS: PHONE", "NATIONAL ANTHEM: PHONE"][sum(t >= T(i) for i in (22, 23))], WHITE, 880, 76)
    elif k == 'jj':
        d = P(img, 'jj', 780, 0.56, mouth='yell' if t < T(25) else 'flat'); d = CS(img, 300, 0.58, mouth='smug'); d.rounded_rectangle((400, 1300, 480, 1430), 12, fill=BK)
        if t < T(25): bubble(d, 780, 990, 420, 100, "WHY ARE YOU ON\nYOUR PHONE?", 40)
        elif t < T(26): bubble(d, 300, 990, 380, 90, "WATCHING FILM.", 44)
        else: chart(d, 760, 1000, t, T(26)); label(d, "HE WAS WATCHING STOCKS", WHITE, 1200, 56) if False else None
    elif k == 'gc':
        for x, kk in ((200, 'sen1'), (540, 'sen2'), (880, 'sen3')): P(img, kk, x, 0.44, fb=1900, mouth='smile')
        d = ImageDraw.Draw(img); phone(d, 540, 1050, [("GROUP CHAT", BK), ("535+ MEMBERS", (30, 60, 140))], 300, 260)
        label(d, ["SENATORS FROM BOTH PARTIES", "EVERYBODY WANTS IN", "MORE CONGRESS THAN CONGRESS"][sum(t >= T(i) for i in (28, 29))], WHITE, 880, 68)
    elif k == 'rich':
        if t < T(31): d = CS(img, 540, 0.62, mouth='laugh', arm_up=True); counter(d, "PORTFOLIO > CONTRACT", (80, 230, 120), 900)
        elif t < T(32):
            d.polygon([(560, 1500), (1000, 1500), (930, 1620), (620, 1620)], fill=WHITE, outline=BK); d.line((780, 1500, 780, 1250), fill=BK, width=8); d.polygon([(785, 1260), (785, 1480), (920, 1480)], fill=(240, 240, 240), outline=BK)
            d = P(img, 'ar', 300, 0.58, mouth='laugh', arm_up=True); label(d, "A BOAT FOR AUSTIN REAVES", WHITE, 880, 76)
        elif t < T(33): board(d, [("NEW LAKERS", WHITE), ("PRACTICE FACILITY", LG)], 1000); d = CS(img, 540, 0.5, fb=1900, mouth='smug')
        else: d = CS(img, 540, 0.62, mouth='smug', arm_up=True); board(d, [("BOUGHT THE CLIPPERS", WHITE), ("JUST TO RENAME THEM", (120, 200, 255))], 1000)
    elif k == 'xmas':
        if t < T(34) + 3.5: d = CS(img, 540, 0.62, mouth='laugh', arm_up=True); counter(d, "RICHEST MAN IN L.A.", (80, 230, 120), 900)
        else: board(d, [("THREE POINTERS MADE", WHITE), ("LAST TWO WEEKS: 0", (255, 90, 90))], 1000); d = CS(img, 540, 0.5, fb=1900, mouth='o')
    elif k == 'outro':
        d = CS(img, 540, 0.6, mouth='smug'); vote2(d, "SHOULD SEXTON START?", "YES", "NO")
